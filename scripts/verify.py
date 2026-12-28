"""Checks with Designite the commit in which the LLM says each smell emerged (output/explanations/, RQ2): Designite must
find the smell at that commit and not at its parent. So it runs at most twice per smell.
The LLM is asked for the commit in which a smell last emerged. If a smell was removed and came back, the commit of its
earlier appearance passes this check too. It gets its own verdict if one of the commits checked for either prompt shows
that the smell was gone in between; without such a commit it is not noticed (only on the testbed, by testbed/score.py).
A smell found at another commit is the same smell if smell, project and namespace match. For Scattered Functionality the
components Designite lists must match too, and for Cyclic Dependency they replace the namespace (see key).
Designite runs as in analyze.sh (restore first; if Designite then crashes, again without restore) in a temporary git
worktree, so repos/ stays at the analyzed commit. Results are cached per commit and shared by all smells and prompts.
Needs:   Windows (Designite), tools/designite/DesigniteConsole.dll, and explanations from scripts/explain.py
Usage:   python scripts/verify.py                     all repos with explanations, of both prompts (exact and none)
         python scripts/verify.py owner/repo [...]    only the given repos
Output:  output/verification/<owner>_<repo>/verification.csv     one row per smell, see COLUMNS
         output/verification/<owner>_<repo>/designite/<commit>/  Designite's ArchSmells files and logs per commit
         output/verification_none/<owner>_<repo>/verification.csv     the same for output/explanations_none/
"""
import argparse
import csv
import json
import re
import shutil
import subprocess

from compare import designite
from explain import OUT as EXPLANATIONS, git, revision
from llm_analyze import ROOT

OUT = {"exact": ROOT / "output" / "verification", "none": ROOT / "output" / "verification_none"}
DESIGNITE_DIR = ROOT / "tools" / "designite"
RESTORE = True                         # as in analyze.sh
COLUMNS = {
    "smell": "", "project": "", "namespace": "",
    "description": "Designite's description at the analyzed commit (for Cyclic Dependency and Scattered Functionality "
                   "its components tell apart the smells of one namespace)",
    "llm_commit": "commit the LLM says the smell emerged in",
    "present_at": "smell found at llm_commit: yes, no, or empty if not checked",
    "present_before": "smell found at the parent of llm_commit: yes, no, no parent, or empty if not checked",
    "gone_at": "a later commit at which the smell was gone before it came back, if one of the checked commits shows it",
    "verdict": "confirmed (found at llm_commit, not at its parent), too_early (not yet found at llm_commit), "
               "too_late (already found at its parent), earlier_appearance (found at llm_commit, but gone at gone_at), "
               "unverifiable (Designite failed on one of the two) or no_commit (no answer, or a commit outside the "
               "analyzed history)",
}


def key(row):
    """What identifies a smell across commits. A namespace can have several cycles and several scattered concerns:
    they differ in the components Designite lists ("... in the cycle are: A' B'" or "... the same concern: A' B'").
    A cycle has no namespace here: Designite reports the same cycle in different components at different commits."""
    components = frozenset()
    if row["Smell"] in ("Cyclic Dependency", "Scattered Functionality"):
        components = frozenset(c.strip(" .") for c in row["Description"].split(":")[-1].split("'"))
    namespace = "" if row["Smell"] == "Cyclic Dependency" else row["Namespace"]
    return row["Smell"], row["Project"], namespace, components


def designite_ok(log):
    """Whether a Designite log shows a finished analysis, as in analyze.sh: no exception, not stopped by the free
    edition's size limit, and classes found. Otherwise Designite can end with no or empty results and still exit 0,
    which would read as a commit without smells."""
    return ("Processing complete" in log and "Exception occurred" not in log
            and "trial version allows" not in log and not re.search(r"Total classes: 0(?!\d)", log))


def csproj_files(sln):
    """The .csproj files the .sln lists. Some can be missing from the repo."""
    listed = re.findall(r'"([^"]+\.csproj)"', sln.read_text(encoding="utf-8-sig", errors="replace"))
    return [sln.parent / p.replace("\\", "/") for p in listed]


def all_analyzed(sln, out):
    """Whether Designite analyzed every .csproj of the .sln that exists, as in analyze.sh."""
    expected = sum(p.is_file() for p in csproj_files(sln))
    summary = out / "Designite_AnalysisSummary.csv"
    lines = summary.read_text(encoding="utf-8-sig", errors="replace").splitlines() if summary.is_file() else []
    analyzed = lines[1].split(",")[0].strip() if len(lines) > 1 else ""
    return analyzed.isdigit() and int(analyzed) >= expected


def solution(root):
    """The .sln closest to root. Without one, a .sln with the C# projects of the closest .slnx is generated next to
    it, as in analyze.sh (Designite can't read .slnx); if that fails, the returned .sln doesn't exist.
    None if there is neither."""
    def closest(pattern):
        return min(root.rglob(pattern), key=lambda p: (len(p.parts), str(p)), default=None)

    sln = closest("*.sln")
    slnx = None if sln else closest("*.slnx")
    if slnx:
        sln = slnx.with_suffix(".sln")
        dotnet = lambda *args: subprocess.run(["dotnet", *args], cwd=slnx.parent, capture_output=True, text=True,
                                              stdin=subprocess.DEVNULL)
        listed = dotnet("sln", slnx.name, "list")
        projects = [p for p in (line.strip().replace("\\", "/") for line in listed.stdout.splitlines())
                    if p.endswith(".csproj") and (slnx.parent / p).is_file()]
        ok = listed.returncode == 0 and dotnet("new", "sln", "-n", slnx.stem, "--format", "sln", "--force").returncode == 0
        ok = ok and all(dotnet("sln", sln.name, "add", "--in-root", p).returncode == 0 for p in projects)
        if not ok:
            sln.unlink(missing_ok=True)
    return sln


def run_designite(worktree, sha, out):
    """Runs Designite on commit `sha` into `out`. Returns False if it failed; no .sln or .slnx counts as no smells."""
    git(worktree, "checkout", "-q", "--force", "--detach", sha)
    git(worktree, "clean", "-fdxq")
    sln = solution(worktree)
    if sln is None:
        return True
    if not sln.is_file():   # could not be generated from the .slnx
        return False

    def attempt():
        log = out / "designite.log"
        with open(log, "w") as f:
            done = subprocess.run(["dotnet", "./DesigniteConsole.dll", "-i", str(sln), "-o", str(out)],
                                  cwd=DESIGNITE_DIR, stdout=f, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
        return done.returncode == 0 and designite_ok(log.read_text(errors="replace")) and all_analyzed(sln, out)

    if RESTORE:   # as in analyze.sh: if the .sln lists missing projects, the existing ones are restored one by one
        listed = csproj_files(sln)
        existing = [p for p in listed if p.is_file()]
        with open(out / "restore.log", "w") as f:
            for target in [sln] if existing == listed else existing:
                subprocess.run(["dotnet", "restore", str(target)], stdout=f, stderr=subprocess.STDOUT,
                               stdin=subprocess.DEVNULL)
    if attempt():
        return True
    if RESTORE:   # some repos make Designite crash once restored: retry without the restore output
        git(worktree, "clean", "-fdxq", "-e", "*.sln")   # keep a generated .sln
        return attempt()
    return False


def remove_worktree(repo_dir, worktree):
    """Removes a temporary worktree. On Windows, dotnet's build servers keep files in it open, so they are stopped
    first. If it still cannot be removed, it is only reported: the next run deletes it before adding it again."""
    subprocess.run(["dotnet", "build-server", "shutdown"], capture_output=True, stdin=subprocess.DEVNULL)
    try:
        git(repo_dir, "worktree", "remove", "--force", str(worktree))
    except subprocess.CalledProcessError as e:
        shutil.rmtree(worktree, ignore_errors=True)
        git(repo_dir, "worktree", "prune")
        if worktree.exists():
            print(f"    could not remove {worktree}: {e.stderr.strip()}")


def smells_at(worktree, sha, cache):
    """The keys of the smells Designite finds at commit `sha`, or None if Designite failed. Cached in `cache`/<sha>/."""
    out = cache / sha
    if not (out / "done").exists() and not (out / "failed").exists():
        print(f"    Designite on {sha[:10]}")
        shutil.rmtree(out, ignore_errors=True)
        out.mkdir(parents=True)
        ok = run_designite(worktree, sha, out)
        for f in out.iterdir():   # keep only what is needed
            if not f.name.endswith(("_ArchSmells.csv", ".log")):
                f.unlink()
        (out / ("done" if ok else "failed")).touch()
    if (out / "failed").exists():
        return None
    return {key(r) for r in designite(sha, base=cache)}


def verify(smell, repo_dir, commit, at):
    """One row of verification.csv for `smell`; `at(sha)` returns the smells Designite finds at a commit."""
    d, answer = smell["designite"], smell.get("answer") or {}
    row = dict.fromkeys(COLUMNS, "")
    row.update(smell=d["Smell"], project=d["Project"], namespace=d["Namespace"], description=d["Description"],
               llm_commit=answer.get("emerged_in", ""))
    try:
        sha = revision(repo_dir, commit, row["llm_commit"])
    except ValueError:
        return {**row, "verdict": "no_commit"}

    found = at(sha)
    if found is None:
        return {**row, "verdict": "unverifiable"}
    if key(d) not in found:
        return {**row, "present_at": "no", "verdict": "too_early"}
    row["present_at"] = "yes"

    parent = git(repo_dir, "rev-list", "--parents", "-n", "1", sha).split()[1:2]   # the first parent for a merge
    if not parent:
        return {**row, "present_before": "no parent", "verdict": "confirmed"}
    found = at(parent[0])
    if found is None:
        return {**row, "verdict": "unverifiable"}
    if key(d) in found:
        return {**row, "present_before": "yes", "verdict": "too_late"}
    return {**row, "present_before": "no", "verdict": "confirmed"}


def gone_at(repo_dir, sha, commit, gone):
    """If the smell found at `sha` was removed and came back by the analyzed `commit`: the latest commit known to be
    without it, else "". `gone(sha)` tells whether a commit is known to be without it. Such commits must block every
    path between the two: a smell that is only missing on a side branch never left the main line."""
    log = git(repo_dir, "log", "--topo-order", "--ancestry-path", "--format=%H %P", f"{sha}..{commit}")
    missing, reached = "", {commit}   # reached: the commits that lead to `commit` without a known gap
    for c, *parents in map(str.split, log.splitlines()):   # the commits between the two, newest first
        if c in reached and gone(c):
            missing = missing or c
        elif c in reached:
            reached.update(parents)
    return "" if sha in reached else missing


def main(selected):
    if not (DESIGNITE_DIR / "DesigniteConsole.dll").is_file():
        raise SystemExit("Missing tools/designite/DesigniteConsole.dll - put Designite there.")
    names = [r.replace("/", "_") for r in selected] or sorted(
        {p.parent.name for folder in EXPLANATIONS.values() for p in folder.glob("*/explanations.json")})

    for name in dict.fromkeys(names):
        print(name)
        repo_dir, cache = ROOT / "repos" / name, OUT["exact"] / name / "designite"
        files = {prompt: folder / name / "explanations.json" for prompt, folder in EXPLANATIONS.items()}
        data = {prompt: json.loads(f.read_text(encoding="utf-8")) for prompt, f in files.items() if f.is_file()}
        if not data or not repo_dir.is_dir():
            print("    no explanations or not in repos/ - run scripts/explain.py first, skipped")
            continue
        commits = {prompt: git(repo_dir, "rev-parse", d["commit"]).strip() for prompt, d in data.items()}

        # 1. Designite on the commits named with either prompt, and on their parents
        worktree = ROOT / "repos" / f"{name}.verify"
        shutil.rmtree(worktree, ignore_errors=True)
        git(repo_dir, "worktree", "prune")
        git(repo_dir, "worktree", "add", "-q", "--detach", str(worktree), next(iter(commits.values())))
        try:
            at = lambda sha: smells_at(worktree, sha, cache)
            rows = {prompt: [verify(s, repo_dir, commits[prompt], at) for s in d["smells"]]
                    for prompt, d in data.items()}
        finally:
            remove_worktree(repo_dir, worktree)

        # 2. with all results in the cache: was a smell gone after the commit the LLM names?
        known = {p.parent.name: {key(r) for r in designite(p.parent.name, base=cache)} for p in cache.glob("*/done")}
        for prompt, d in data.items():
            for s, row in zip(d["smells"], rows[prompt]):
                if row["present_at"] == "yes":
                    smell, sha = key(s["designite"]), revision(repo_dir, commits[prompt], row["llm_commit"])
                    gap = gone_at(repo_dir, sha, commits[prompt], lambda c: c in known and smell not in known[c])
                    if gap:
                        row.update(gone_at=gap[:10], verdict="earlier_appearance")

            out = OUT[prompt] / name
            out.mkdir(parents=True, exist_ok=True)
            with open(out / "verification.csv", "w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=list(COLUMNS), lineterminator="\n")
                w.writeheader()
                w.writerows(rows[prompt])
            confirmed = sum(r["verdict"] == "confirmed" for r in rows[prompt])
            print(f"    {prompt}: {confirmed}/{len(rows[prompt])} confirmed "
                  f"-> {out.relative_to(ROOT).as_posix()}/verification.csv")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("repos", nargs="*", help="owner/repo as in data/subjects.csv (default: all with explanations)")
    main(parser.parse_args().repos)
