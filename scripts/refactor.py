"""Asks an LLM agent to refactor all architectural smells Designite found in a repo, and checks the result (RQ3).
One session per repo, for all its smells at once, in a git worktree at the analyzed commit. PARALLEL repos run at the
same time, but Designite only one at a time. Finished repos are skipped; delete a repo's output folders to run it again.
  1. Designite, dotnet build and dotnet test run on the unchanged code (the baseline).
  2. The agent gets every smell and Designite's namespace dependency graph; the system prompt
     (prompts/refactor_smell.md) has Designite's rules from prompts/arch_smells.md, unless --prompt none. It reads and
     edits the code, can build and test it, but cannot run Designite, and ends with submit_refactoring.
  3. The submitted code is committed and checked with dotnet build and dotnet test. If they fail, it is not a version
     yet: the agent only learns what fails (prompts/refactor_failed.md) and submits again. After ATTEMPTS failed
     submissions in a row, the last one is the version and ends the session.
  4. Designite checks the version. The first version is the result without feedback. Only then does the agent learn
     which smells Designite finds (prompts/refactor_feedback.md): it improves its code and submits again, up to ROUNDS
     versions more, until no smell is left or it changes nothing more. Its best version (the fewest smells, builds,
     passes the tests) is the result with feedback.
The verdict of a smell is fixed, not_fixed, renamed (Designite finds it only under other names: not fixed) or, for all
smells of the repo, broken_build, tests_fail (but passed before), unverifiable (Designite failed) or no_answer (the
session failed). A smell found only after the refactoring, and not an old one renamed, is a new_smell.
Needs:   Windows (Designite), the .NET SDK, tools/designite/DesigniteConsole.dll, repos and Designite results from
         scripts/analyze.sh, and ANTHROPIC_API_KEY in .env
Usage:   python scripts/refactor.py                     all repos with Designite results
         python scripts/refactor.py owner/repo [...]    only the given repos
         python scripts/refactor.py --prompt none [...] without the smell definitions
Output:  output/refactoring/<owner>_<repo>/             the first version, without feedback
         output/refactoring_feedback/<owner>_<repo>/    the best version, with feedback
         output/refactoring_none[_feedback]/            the same for --prompt none
           refactoring.csv      one row per smell, and one per new smell (without id), see COLUMNS
           refactorings.json    the smells with the LLM's answers and verdicts, and the session (the smells, test
                                results and earlier failed submissions of each version, the tests before, steps,
                                token usage)
           refactorings.md      the same, readable
           refactoring.patch    the code changes
           done                 the analyzed commit, written when the session has ended without an error
         not in output/refactoring_feedback/
           prompt.md            the first message of the session
           designite/<commit>/  Designite's results before the refactoring and for each version
"""
import argparse
import csv
import json
import os
import re
import shutil
import subprocess
import threading
import time
from collections import Counter, namedtuple

import anthropic

from compare import DESIGNITE, designite, read as read_csv, simple_names
from explain import (DEFINITIONS, PAGE_LINES, START, class_files, context_note, explore, git, page, smell_files,
                     prompt_text, tool)
from llm_analyze import EFFORT, MODEL, ROOT, projects
from verify import DESIGNITE_DIR, key, remove_worktree, smells_at, solution

# --prompt: the output folders without and with feedback
OUT = {"exact": [ROOT / "output" / "refactoring", ROOT / "output" / "refactoring_feedback"],
       "none": [ROOT / "output" / "refactoring_none", ROOT / "output" / "refactoring_none_feedback"]}
RULES = DEFINITIONS[DEFINITIONS.index("# Unit of analysis"):DEFINITIONS.index("# Reporting rules")].strip()
ROUNDS = 3                  # how often the agent can improve its refactoring after the first version
ATTEMPTS = 3                # how many submissions in a row can fail the build or the tests until the session ends
PARALLEL = 4                # how many repos run at the same time
SLOTS = threading.Semaphore(PARALLEL)
LOCK = threading.Lock()     # the repos run in parallel, but Designite and the generation of a .sln one at a time
DOTNET_TIMEOUT = 20 * 60    # seconds per dotnet build or test
# Options a repo needs for dotnet build and test, by its folder in repos/
BUILD_OPTIONS = {
    # its build checks for a C++ DLL that only the running app needs, not the compiler or tests; its CI skips this too
    "liyafe1997_dlna-screen-cast": ["-p:ValidateDesktopDlnaCastNativeRuntime=false"],
}
# Options a repo needs only for dotnet test
TEST_OPTIONS = {
    # skips two flaky tests, which passed and failed on identical code: the first depends on timing, the second on
    # counters that tests running at the same time change
    "renrouputao_tinyua": [
        "--filter", "FullyQualifiedName!~PublishWindowShrinksOnOverloadAndContinuesAfterNormalReply"
                    "&FullyQualifiedName!~EncodeFailureReturnsPoolLeaseAndCredentialsNeverEnterLogs"],
}
TEST_PROJECT = re.compile(r"Microsoft\.NET\.Test\.Sdk|<IsTestProject>\s*true|xunit|nunit|mstest", re.I)
# "  Failed A.B.Test [4 ms]" (VSTest) or "failed A.B.Test (4ms)" (Microsoft.Testing.Platform)
FAILED_TEST = re.compile(r"^(?:  Failed (.+?)(?: \[[^]]*\])?(?=\n  Error Message:)|failed (.+) \([\w ]+\)$)", re.M)
PASSED_TESTS = re.compile(r"(?:, Passed|^  succeeded): +(\d+)", re.M)
Tests = namedtuple("Tests", "ok failed passed output")   # a test run: failed is a Counter of names, passed a number
SAME_CLASSES = 0.5          # share of a new smell's classes that must come from a removed smell to be that smell renamed
REFACTORINGS = ["Move Class", "Move Method", "Extract Class", "Extract Component", "Split Component",
                "Merge Components", "Invert Dependency", "Replace Type with Data", "Consolidate Duplicate Logic",
                "Make Interface Explicit", "Other"]   # the catalog in prompts/refactor_smell.md
COLUMNS = ["id", "smell", "project", "namespace", "description",   # Designite's finding; id is its number in the prompt
           "refactoring_type",   # the refactorings the LLM applied for the smell
           "builds",             # yes or no
           "tests_pass",         # yes, no, no_tests (no test project) or failing_before (no test passes before)
           "smell_removed",      # yes, no, renamed, or empty if Designite failed
           "found_as",           # renamed: the namespace Designite finds the smell in now
           "verdict"]

FILE = {"type": "string", "description": "repo-relative file path"}
DIR = {"type": "string", "description": "repo-relative directory, or empty for the whole repo"}
TEXT = {"type": "string"}
ANSWER = {
    "type": "object",
    "additionalProperties": False,
    "required": ["smell_id", "refactorings", "steps", "rationale"],
    "properties": {
        "smell_id": {"type": "integer"},
        "refactorings": {"type": "array", "items": {"type": "string", "enum": REFACTORINGS}},
        "steps": {"type": "array", "items": TEXT},
        "rationale": TEXT,
    },
}
TOOLS = [
    tool("list_files", "List the files of the working copy (without .git, bin and obj), optionally only below a "
                       "directory.", path=DIR),
    tool("read_file", f"Show a file of the working copy with line numbers, {PAGE_LINES} lines at a time from "
                      "start_line.", path=FILE, start_line=START),
    tool("grep", "Search the files of the working copy for a regular expression (git grep -E); shows path:line:text "
                 "for each match.", pattern={"type": "string", "description": "extended regular expression"}, path=DIR),
    tool("edit_file", "Replace old_text with new_text in a file. old_text must occur exactly once in the file, with "
                      "the same whitespace and indentation; include enough surrounding lines to make it unique.",
         path=FILE, old_text=TEXT, new_text=TEXT),
    tool("write_file", "Create a file, or replace a file's whole content. Directories are created as needed.",
         path=FILE, content=TEXT),
    tool("move_file", "Move or rename a file without changing its content. Directories are created as needed; new_path "
                      "must not exist yet.", path=FILE, new_path=FILE),
    tool("delete_file", "Delete a file, e.g. after its type moved to another file.", path=FILE),
    tool("build", "Build the solution with dotnet build. Shows the compiler errors, or that the build succeeded."),
    tool("run_tests", "Run the solution's tests with dotnet test. Shows the output if a test fails that passed "
                      "before the refactoring, or says that there is none."),
    tool("submit_refactoring", "Submit the refactoring of all smells. Call this once, at the end, after your last "
                               "change.", summary=TEXT, smells={"type": "array", "items": ANSWER}),
]


# --- the working copy --------------------------------------------------------------------------------------------

def resolve(worktree, path):
    """The absolute path of repo-relative `path` in the worktree; ValueError if it leaves the worktree or is in .git."""
    p = (worktree / path.strip().lstrip("/").removeprefix("./")).resolve()
    if not p.is_relative_to(worktree) or ".git" in p.relative_to(worktree).parts:
        raise ValueError(f"'{path}' is outside the working copy")
    return p


def read(p):
    """(text with \\n line ends, the file's line end, whether it starts with a UTF-8 BOM)."""
    raw = p.read_bytes()
    text = raw.decode("utf-8-sig", errors="replace")
    return text.replace("\r\n", "\n"), "\r\n" if "\r\n" in text else "\n", raw.startswith(b"\xef\xbb\xbf")


def write(p, text, newline="\n", bom=False):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes((b"\xef\xbb\xbf" if bom else b"") + text.replace("\r\n", "\n").replace("\n", newline).encode("utf-8"))


def csprojs(sln):
    """The C# projects the .sln lists, as written there, that exist in the repo."""
    listed = re.findall(r'"([^"]+\.csproj)"', sln.read_text(encoding="utf-8-sig", errors="replace"))
    return [p for p in listed if (sln.parent / p.replace("\\", "/")).is_file()]


def dotnet(worktree, command, sln):
    """Runs `dotnet build` or `dotnet test` on the C# projects of the solution. Returns (succeeded, output). They are
    given as a solution filter, since dotnet cannot build the others (e.g. C++). Options are environment variables,
    since the Microsoft.Testing.Platform test runner rejects MSBuild options; without node reuse no MSBuild process
    stays behind and keeps files of the worktree open. The output is in English for run_tests(). Only BUILD_OPTIONS and
    TEST_OPTIONS are on the command line, since a .csproj overrides environment variables."""
    slnf = sln.with_name("refactor.slnf")
    slnf.write_text(json.dumps({"solution": {"path": sln.name, "projects": csprojs(sln)}}), encoding="utf-8")
    try:
        name = worktree.name.removesuffix(".refactor")
        options = BUILD_OPTIONS.get(name, []) + (TEST_OPTIONS.get(name, []) if command == "test" else [])
        done = subprocess.run(["dotnet", command, str(slnf), *options], cwd=worktree, capture_output=True, text=True,
                              encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=DOTNET_TIMEOUT,
                              env={**os.environ, "MSBUILDDISABLENODEREUSE": "1", "DOTNET_NOLOGO": "1",
                                   "DOTNET_CLI_UI_LANGUAGE": "en"})
    except subprocess.TimeoutExpired:
        return False, f"dotnet {command} timed out after {DOTNET_TIMEOUT // 60} minutes"
    finally:
        slnf.unlink()
    return done.returncode == 0, (done.stdout + done.stderr).replace(str(worktree) + os.sep, "")


def errors(output):
    """The error lines of a dotnet build, each once."""
    return "\n".join(dict.fromkeys(l.strip() for l in output.splitlines() if re.search(r"\berror\b", l))) or output


def run_tests(worktree, sln):
    """Runs `dotnet test`. A failed test is named Class.Method(arguments), without its namespace, since the refactoring
    can move it to another one."""
    ok, output = dotnet(worktree, "test", sln)
    failed = Counter()
    for vstest, platform in FAILED_TEST.findall(output):
        method, bracket, arguments = (vstest or platform).partition("(")
        failed[".".join(method.split(".")[-2:]) + bracket + arguments] += 1
    return Tests(ok, failed, sum(map(int, PASSED_TESTS.findall(output))), output)


def regressions(before, now):
    """What is worse in the test run `now` than in `before`, or "" if nothing: other tests fail, or fewer pass, e.g.
    because the run crashed."""
    new = now.failed - before.failed
    if not new and now.passed >= before.passed and (now.ok or not before.ok):
        return ""
    return "\n".join([f"{before.passed} tests passed before, {now.passed} pass now.",
                      f"Tests that fail only now: {', '.join(sorted(new)) or 'none'}", *now.output.splitlines()[-200:]])


def test_result(tests):
    """A test run for refactorings.json, or None if the tests did not run."""
    return tests and {"passed": tests.passed, "failed": sorted(tests.failed.elements())}


def track(worktree, p):
    """Adds a new file to Git, so that it is committed even if .gitignore matches its folder, e.g. build/."""
    git(worktree, "add", "--force", "--", p.relative_to(worktree).as_posix())


def run_tool(worktree, sln, tests_before, name, args):
    """The result of tool `name` on the working copy; ValueError, OSError or CalledProcessError on failure."""
    if name == "list_files":
        files = (p.relative_to(worktree) for p in resolve(worktree, args["path"]).rglob("*") if p.is_file())
        return "\n".join(sorted(f.as_posix() for f in files if not {".git", "bin", "obj"} & set(f.parts))) or "no files"
    if name == "grep":
        path = args["path"].strip()
        try:
            return git(worktree, "grep", "-n", "-I", "-E", "--untracked", "-e", args["pattern"],
                       *(["--", path] if path else []))
        except subprocess.CalledProcessError as e:
            if e.returncode == 1:
                return "no matches"
            raise
    if name == "build":
        ok, output = dotnet(worktree, "build", sln)
        return "Build succeeded." if ok else errors(output)
    if name == "run_tests":
        return regressions(tests_before, run_tests(worktree, sln)) or "No test fails that passed before."
    p, path = resolve(worktree, args["path"]), args["path"]
    if name == "read_file":
        lines = read(p)[0].splitlines()
        return page([f"{i:5}  {line}" for i, line in enumerate(lines, 1)], args["start_line"])
    if name == "edit_file":
        text, newline, bom = read(p)
        old = args["old_text"].replace("\r\n", "\n")
        if text.count(old) != 1:
            raise ValueError(f"old_text occurs {text.count(old)} times in {path}; it must occur exactly once")
        write(p, text.replace(old, args["new_text"]), newline, bom)
        return f"edited {path}"
    if name == "write_file":
        write(p, args["content"], *(read(p)[1:] if p.is_file() else ()))
        track(worktree, p)
        return f"wrote {path}"
    if name == "move_file":
        new = resolve(worktree, args["new_path"])
        if not p.is_file():
            raise ValueError(f"{path} is not a file")
        if new.exists():
            raise ValueError(f"{args['new_path']} already exists")
        new.parent.mkdir(parents=True, exist_ok=True)
        p.rename(new)
        track(worktree, new)
        return f"moved {path} to {args['new_path']}"
    if name == "delete_file":
        p.unlink()
        return f"deleted {path}"
    raise ValueError(f"unknown tool '{name}'")


def checkout(worktree, sha):
    git(worktree, "checkout", "-q", "--force", "--detach", sha)
    git(worktree, "clean", "-fdxq")
    with LOCK:
        solution(worktree)   # git clean removes a .sln generated from a .slnx: generate it again


def commit_changes(worktree, message):
    """Commits everything the agent changed (without build output and a generated .sln), if anything. Returns the
    full hash of the current commit."""
    generated = [f":(exclude){p}" for p in git(worktree, "ls-files", "--others", "--", "*.sln").splitlines()]
    git(worktree, "add", "-A", "--", ".", ":(exclude,glob)**/bin/**", ":(exclude,glob)**/obj/**", *generated)
    if git(worktree, "diff", "--cached", "--name-only"):
        git(worktree, "-c", "user.name=refactor.py", "-c", "user.email=refactor.py@localhost",
            "commit", "-q", "--no-verify", "-m", message)
    return git(worktree, "rev-parse", "HEAD").strip()


# --- the prompt --------------------------------------------------------------------------------------------------

def dependency_graph(name):
    """Designite's namespace dependency graph at the analyzed commit, from the NamespaceMetrics files of analyze.sh: per
    namespace Ca, Ce and I in types, per dependency the types on both sides, and the average degree."""
    rows = [r for f in sorted((DESIGNITE / name).glob("Designite_*_NamespaceMetrics.csv")) for r in read_csv(f)]
    namespaces = sorted({r["Namespace"] for r in rows}, key=len, reverse=True)   # longest first

    def types(cell):
        """{namespace: its types} in a "Ca types" or "Ce types" cell."""
        result = {}
        for t in filter(None, map(str.strip, cell.split("'"))):
            ns = next((n for n in namespaces if t.startswith(n + ".")), t.rpartition(".")[0])
            result.setdefault(ns, set()).add(t.removeprefix(ns + "."))
        return result

    users = {}   # (X, Y): the types of namespace X that use Y; Y can be in several projects
    for r in rows:
        for x, names in types(r["Ca types"]).items():
            users.setdefault((x, r["Namespace"]), set()).update(names)

    lines, edges = [], set()
    for r in rows:
        x, used = r["Namespace"], types(r["Ce types"])
        ca, ce = (sum(map(len, t.values())) for t in (types(r["Ca types"]), used))
        lines.append(f"{x} (project {r['Project']}): Ca {ca}, Ce {ce}, I {ce / (ca + ce or 1):.2f}")
        for y in sorted(used):
            edges.add((x, y))
            lines.append(f"  -> {y}: {', '.join(sorted(users.get((x, y), [])))} use {', '.join(sorted(used[y]))}")
    lines.append(f"{len(rows)} namespaces, {len(edges)} dependencies: average degree {2 * len(edges) / len(rows):.2f}")
    return "\n".join(lines)


def smell_lines(number, d, files=()):
    return [f'<smell id="{number}">',
            f"Smell: {d['Smell']}",
            f"Project: {d['Project']}",
            f"Component: {d['Namespace']}",
            f"Designite's finding: {d['Description']}",
            f"Participating classes: {d['Participating classes']}",
            *(["Files: " + ", ".join(files)] if files else []),
            "</smell>"]


def first_message(smells, sln, tests_before, graph):
    parts = ["<smells>"]
    for s in smells:
        parts += smell_lines(s["id"], s["designite"], s["files"])
    tests = ("It has no test projects." if not tests_before else
             "It has test projects, and all tests pass." if tests_before.ok else
             "It has test projects, but some tests already fail, do not try to fix those: "
             + (", ".join(sorted(tests_before.failed)) or "the test run itself fails"))
    parts += ["</smells>", "<dependency_graph>", graph, "</dependency_graph>",
              f"The solution is {sln}. {tests}",
              "Refactor the code so that the smells above are removed."]
    return "\n".join(parts)


# --- the checks --------------------------------------------------------------------------------------------------

def smells_of(worktree, sha, cache):
    """{key: Designite row} of the smells at commit `sha`, or None if Designite failed."""
    with LOCK:
        if smells_at(worktree, sha, cache) is None:
            return None
    return {key(d): d for d in designite(sha, base=cache)}


def renamed_smells(before, after):
    """{key of a removed smell: key of the new smell it is now}. Moving or renaming classes gives an unchanged smell a
    new key. A new smell is therefore a removed one renamed if it is the same smell in the same project and at least
    SAME_CLASSES of its classes (by simple name) are the removed smell's. Each is paired once, best matches first."""
    pairs = []
    for new in (k for k in after if k not in before):
        names = simple_names(after[new])
        for old in (k for k in before if k not in after and k[:2] == new[:2]):
            shared = len(names & simple_names(before[old])) / (len(names) or 1)
            if shared >= SAME_CLASSES:
                pairs.append((shared, old, new))
    renamed = {}
    for _, old, new in sorted(pairs, key=lambda p: -p[0]):
        if old not in renamed and new not in renamed.values():
            renamed[old] = new
    return renamed


def verdict(builds, tests_pass, smell_removed):
    if builds == "no":
        return "broken_build"
    if tests_pass == "no":
        return "tests_fail"
    return {"yes": "fixed", "no": "not_fixed", "renamed": "renamed", "": "unverifiable"}[smell_removed]


def row_of(d, **values):
    return {**dict.fromkeys(COLUMNS, ""), "smell": d["Smell"], "project": d["Project"], "namespace": d["Namespace"],
            "description": d["Description"], **values}


def check(smells, before, after, builds, tests_pass):
    """The rows of refactoring.csv: one per smell, with its verdict, and one per new smell. New smells are left out if
    the build or the tests fail: the refactoring is then unusable, and all old smells count as still there."""
    renamed = renamed_smells(before, after or {})
    rows = []
    for s in smells:
        k = key(s["designite"])
        removed = "" if after is None else "no" if k in after else "renamed" if k in renamed else "yes"
        rows.append(row_of(s["designite"], id=s["id"], builds=builds, tests_pass=tests_pass, smell_removed=removed,
                           refactoring_type="; ".join(s.get("answer", {}).get("refactorings", [])),
                           found_as=after[renamed[k]]["Namespace"] if removed == "renamed" else "",
                           verdict=verdict(builds, tests_pass, removed)))
    if builds == "no" or tests_pass == "no":
        return rows
    return rows + [row_of(d, builds=builds, tests_pass=tests_pass, verdict="new_smell")
                   for k, d in (after or {}).items() if k not in before and k not in renamed.values()]


def smells_now(smells, before, after):
    """The smells in `after` for the agent, each with the id of the smell it was before, or "new"."""
    ids = dict.fromkeys(before, "old") | {key(s["designite"]): s["id"] for s in smells}
    was = {new: old for old, new in renamed_smells(before, after).items()}
    return "\n".join([f"Designite finds {len(after)} smells; before the refactoring it was {len(before)}."]
                     + [line for k, d in after.items() for line in smell_lines(ids.get(was.get(k, k), "new"), d)])


def test_submission(worktree, sln, tests_before):
    """Commits, builds and tests the submitted code. Its "problem" is what fails, or "" if nothing."""
    sha = commit_changes(worktree, "Refactor the architectural smells")
    checkout(worktree, sha)
    builds, build_output = dotnet(worktree, "build", sln)
    comparable = tests_before and (tests_before.ok or tests_before.passed)
    tests = run_tests(worktree, sln) if comparable else None
    worse = regressions(tests_before, tests) if comparable else ""
    tests_pass = ("no_tests" if not tests_before else "failing_before" if not comparable else "no" if worse else "yes")
    checkout(worktree, sha)   # without build output, for the agent's next changes or Designite
    return {"commit": sha, "builds": "yes" if builds else "no", "tests_pass": tests_pass, "tests": test_result(tests),
            "problem": "The build fails:\n" + errors(build_output) if not builds else
                       "The tests fail:\n" + worse if worse else ""}


def check_version(answer, tested, worktree, commit, smells, before, cache):
    """Checks the code submitted with `answer` with Designite; `tested` is its test_submission(). Its "result" is what
    the agent can improve, or None if there is nothing or the version is not usable."""
    sha = tested["commit"]
    after = smells_of(worktree, sha, cache)
    checkout(worktree, sha)   # for the agent's next changes

    answers = {a["smell_id"]: {"answer": a} for a in answer["smells"]}
    smells = [{**s, **answers.get(s["id"], {})} for s in smells]
    rows = check(smells, before, after, tested["builds"], tested["tests_pass"])
    usable = not tested["problem"] and after is not None
    verdicts = Counter(r["verdict"] for r in rows)
    return {"summary": answer["summary"], "smells": smells, "rows": rows,
            "result": smells_now(smells, before, after) if usable and after else None,
            "patch": git(worktree, "diff", commit, sha),
            "counts": {"commit": sha, "usable": usable, "fixed": verdicts["fixed"], "new": verdicts["new_smell"],
                       "smells": len(rows) - verdicts["fixed"], "tests": tested["tests"]}}


def best(versions):
    """The usable version with the fewest smells, the latest of them if there are several."""
    return min(reversed(versions), key=lambda v: (not v["counts"]["usable"], v["counts"]["smells"]))


def markdown(repo, summary, smells, rows):
    lines = [f"# Refactoring of the architectural smells of {repo}", "", summary, ""]
    for s, r in zip(smells, rows):
        lines += [f"## {r['id']}. {r['smell']} in {r['namespace']} ({r['project']}): {r['verdict']}", "",
                  f"**Designite:** {r['description']}", ""]
        if a := s.get("answer"):
            lines += [f"**Refactorings:** {r['refactoring_type'] or 'none'}", "",
                      *(f"- {step}" for step in a["steps"]), "", f"**Rationale:** {a['rationale']}", ""]
    lines += ["## New smells", "", *(f"- {r['smell']} in {r['namespace']} ({r['project']}): {r['description']}"
                                     for r in rows[len(smells):])]
    return "\n".join(lines + [""])


def save(out, repo, commit, prompt, version, session):
    """Writes the results of a version to `out`."""
    smells, rows = version["smells"], version["rows"]
    with open(out / "refactoring.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    (out / "refactorings.json").write_text(json.dumps(
        {"repo": repo, "commit": commit, "model": MODEL, "effort": EFFORT, "prompt": prompt,
         "smells": [{**s, "verdict": r["verdict"]} for s, r in zip(smells, rows)],
         "session": {"summary": version["summary"], "commit_after": version["counts"]["commit"], **session}},
        indent=2), encoding="utf-8")
    (out / "refactorings.md").write_text(markdown(repo, version["summary"], smells, rows), encoding="utf-8")
    write(out / "refactoring.patch", version["patch"])


# --- main --------------------------------------------------------------------------------------------------------

def say(text):
    """Prints a line of a session, with its repo (the name of its thread)."""
    print(f"{threading.current_thread().name}: {text}\n", end="", flush=True)


def refactor(client, repo, commit, repo_dir, worktree, sln, prompt, out, out_feedback):
    """Runs the baseline and the agent session with its checks for one repo. Writes the first version to `out` and the
    best one to `out_feedback`."""
    before = smells_of(worktree, commit, out / "designite")
    checkout(worktree, commit)
    builds, output = dotnet(worktree, "build", sln)
    if before is None or not builds:
        say("skipped, fails at the analyzed commit: " + ("Designite" if before is None else errors(output)[:500]))
        return
    if before.keys() != {key(d) for d in designite(out.name)}:
        say("warning: Designite's smells differ from those of scripts/analyze.sh (RQ1 and RQ2)")
    project_texts = [read(sln.parent / p.replace("\\", "/"))[0] for p in csprojs(sln)]
    has_tests = any(map(TEST_PROJECT.search, project_texts))
    tests_before = run_tests(worktree, sln) if has_tests else None

    smells, declared = [], class_files(repo_dir, projects(repo_dir))
    for d in sorted(before.values(), key=lambda d: (d["Project"], d["Namespace"], d["Smell"])):
        if files := smell_files(declared, d):
            smells.append({"id": len(smells) + 1, "designite": d, "files": files})
        else:
            say(f"{d['Smell']} in {d['Namespace']}: no files found for its classes, skipped")
    say(f"{len(smells)} smells, " + (f"tests before: {tests_before.passed} passed, {len(tests_before.failed)} failed"
                                     if tests_before else "no tests"))
    text = first_message(smells, sln.relative_to(worktree).as_posix(), tests_before, dependency_graph(out.name))
    (out / "prompt.md").write_text(text + "\n", encoding="utf-8")

    versions, failed = [], []   # failed: the submissions since the last version that fail the build or the tests

    def submitted(answer, steps, usage, context):
        """Checks a submission and saves it if it is a version. Returns the feedback for the agent, or None to end the
        session."""
        tested = test_submission(worktree, sln, tests_before)
        attempts = 0 if context["submit_requested_from_step"] else ATTEMPTS - 1 - len(failed)   # 0 near the limits
        if tested["problem"] and attempts:
            failed.append({k: tested[k] for k in ("commit", "builds", "tests")})
            say("not a version yet: " + " ".join(tested["problem"].splitlines()[:3])[:500])
            return (prompt_text("refactor_failed.md", prompt).replace("{attempts}", str(attempts))
                    .replace("{result}", tested["problem"]))

        versions.append(check_version(answer, tested, worktree, commit, smells, before, out / "designite"))
        versions[-1]["counts"]["failed_submissions"] = failed.copy()
        failed.clear()
        counts = [v["counts"] for v in versions]
        session = {"tests_before": test_result(tests_before), "versions": counts, "steps": steps, "usage": usage,
                   "context": context}
        if len(versions) == 1:
            save(out, repo, commit, prompt, versions[0], session)
        save(out_feedback, repo, commit, prompt, best(versions), session)
        c = counts[-1]
        say(f"version {len(versions)}: " + (f"{c['fixed']} fixed, {c['smells']} smells left, {c['new']} of them new"
                                            if c["usable"] else "the build, the tests or Designite fail"))
        unchanged = len(versions) > 1 and versions[-1]["patch"] == versions[-2]["patch"]
        if unchanged or len(versions) > ROUNDS or not versions[-1]["result"]:
            return None
        return (prompt_text("refactor_feedback.md", prompt).replace("{rounds}", str(ROUNDS + 1 - len(versions)))
                .replace("{result}", versions[-1]["result"]))

    checkout(worktree, commit)
    try:
        *_, context = explore(
            client, text, prompt_text("refactor_smell.md", prompt).replace("{rules}", RULES),
            [t for t in TOOLS if has_tests or t["name"] != "run_tests"],
            lambda tool_name, args: run_tool(worktree, sln, tests_before, tool_name, args),
            "submit_refactoring", "Finish the refactoring and submit it with submit_refactoring.",
            on_step=lambda n, step: say(f"step {n}: {', '.join(c['tool'] for c in step['calls'])}"),
            on_submit=submitted)
        for folder in (out, out_feedback):
            (folder / "done").write_text(commit, encoding="utf-8")
        say(f"finished{context_note(context)}")
    except (anthropic.APIError, RuntimeError) as e:   # the versions submitted before it count
        say(f"LLM failed: {e}")
        if not versions:
            rows = [row_of(s["designite"], id=s["id"], verdict="no_answer") for s in smells]
            nothing = {"summary": f"_No refactoring: {e}_", "smells": smells, "rows": rows, "patch": "",
                       "counts": {"commit": None}}
            for folder in (out, out_feedback):
                save(folder, repo, commit, prompt, nothing, {"error": str(e)})
    for folder in (out, out_feedback):
        verdicts = Counter(r["verdict"] for r in read_csv(folder / "refactoring.csv"))
        say(f"{verdicts['fixed']}/{len(smells)} fixed, {verdicts['new_smell']} new smells "
            f"-> {folder.relative_to(ROOT).as_posix()}/")


def finished(out, commit):
    """Whether `out` has the result of a complete session at the analyzed commit."""
    return (out / "done").is_file() and (out / "done").read_text(encoding="utf-8") == commit


def run(*args):
    """refactor(), once one of the PARALLEL slots is free."""
    with SLOTS:
        refactor(*args)


def main(selected, prompt):
    if not (DESIGNITE_DIR / "DesigniteConsole.dll").is_file():
        raise SystemExit("Missing tools/designite/DesigniteConsole.dll - put Designite there.")
    subjects = {s["repo"]: s for s in read_csv(ROOT / "data" / "subjects.csv")}
    client = anthropic.Anthropic()

    jobs = []
    for repo in dict.fromkeys(selected) or [r for r in subjects if (DESIGNITE / r.replace("/", "_")).is_dir()]:
        name = repo.replace("/", "_")
        repo_dir, outs = ROOT / "repos" / name, [folder / name for folder in OUT[prompt]]
        sln = solution(repo_dir) if repo in subjects and (DESIGNITE / name).is_dir() and repo_dir.is_dir() else None
        if not sln or not sln.is_file():
            print(f"{repo}: no Designite results or no solution in repos/ - run scripts/analyze.sh first, skipped")
            continue
        commit = git(repo_dir, "rev-parse", subjects[repo]["commit"]).strip()
        if all(finished(out, commit) for out in outs):
            print(f"{repo}: finished, skipped")
            continue
        for out in outs:
            out.mkdir(parents=True, exist_ok=True)
        worktree = (ROOT / "repos" / f"{name}.refactor").resolve()
        shutil.rmtree(worktree, ignore_errors=True)
        git(repo_dir, "worktree", "prune")
        git(repo_dir, "worktree", "add", "-q", "--detach", str(worktree), commit)
        args = client, repo, commit, repo_dir, worktree, worktree / sln.relative_to(repo_dir), prompt, *outs
        jobs.append((repo_dir, worktree, threading.Thread(target=run, args=args, name=repo, daemon=True)))

    for *_, thread in jobs:
        thread.start()
    while any(thread.is_alive() for *_, thread in jobs):   # not join(), which ignores Ctrl+C on Windows
        time.sleep(1)
    for repo_dir, worktree, _ in jobs:   # only now, since it stops the build servers, which all repos share
        remove_worktree(repo_dir, worktree)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("repos", nargs="*",
                        help="owner/repo as in data/subjects.csv (default: all with Designite results)")
    parser.add_argument("--prompt", choices=OUT, default="exact",
                        help="give the agent Designite's exact smell definitions or none (default: exact)")
    args = parser.parse_args()
    main(args.repos, args.prompt)
