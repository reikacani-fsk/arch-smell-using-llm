"""Puts the architectural smells found by Designite and by each LLM prompt variant (output/llm/<N>shot/, output/llm/history/) side by side.
Variants with the general definitions (llm_analyze.py --prompt general) are named <N>shot-general and history-general.
Only repos that every variant has a result for are compared, so all variants are scored on the same repos. The RQ2
testbed (testbed/ground_truth.json) is left out.
Usage:   python scripts/compare.py
Output:  output/comparison/counts.csv      per repo, project and smell: number of instances found by Designite, and for each
                                           variant (0shot, ..., history, 0shot-general, ...) the number found by the
                                           LLM, the difference (llm - designite) and the number of namespaces flagged
                                           by both
         output/comparison/instances.csv  every smell instance found by Designite or an LLM variant, one row each
         output/comparison/scores.csv     per variant and smell, for all smells together and as macro F1: how well the LLM
                                           agrees with Designite, summed over the repos (see below)

Designite also analyzes code generated during the build (e.g. Microsoft.AspNetCore.OpenApi.Generated in obj/), which
the LLM never sees. A Designite instance is therefore only kept if at least one of its participating classes is
declared in the .cs files the LLM got (Dense Structure, reported for the whole solution, is always kept). This needs
the repo in repos/; without it nothing is left out.

Scores. Designite is the reference. Each LLM instance is matched to at most one Designite instance of the same repo, and
each Designite instance to at most one LLM instance (so a smell the LLM reports twice counts once as found and once as
a false positive). An LLM instance matches a Designite instance when it is the same smell and
  Cyclic Dependency        the same project and the same components in the cycle: those Designite lists, and those
                           the LLM names in its description plus its namespace. The namespace an instance is reported
                           in does not matter, since the definitions let either tool report a cycle in any of its
                           components.
  Scattered Functionality  the same project and namespace (that of the calling methods), the same called components
                           (those Designite lists, and those the LLM names in its description except its namespace),
                           and at least one participating class in common
  Dense Structure          always: Designite reports at most one per solution
  any other smell          the same project and namespace
Then, per variant and smell:
  tp         Designite's instances the LLM found (true positives)
  fp         the LLM's instances Designite does not have (false positives)
  fn         Designite's instances the LLM missed (false negatives)
  precision  tp / (tp + fp): the share of the LLM's instances that Designite also found; empty if the LLM found none
  recall     tp / (tp + fn): the share of Designite's instances the LLM found; empty if Designite found none
  f1         2 * tp / (2 * tp + fp + fn), the harmonic mean of precision and recall; empty only if neither tool found
             an instance. The smell "Macro F1" is the mean F1 of the smells that have one.
"""
import csv
import json
import re
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent.parent
REPOS = ROOT / "repos"
DESIGNITE = ROOT / "output" / "designite"
LLM = ROOT / "output" / "llm"
OUT = ROOT / "output" / "comparison"
SMELLS = ["Cyclic Dependency", "Unstable Dependency", "Ambiguous Interface", "God Component",
          "Feature Concentration", "Scattered Functionality", "Dense Structure"]
ALL = "All smells"
MACRO = "Macro F1"
ALL_PROJECTS = "<All projects included>"   # Designite's project for Dense Structure
TESTBED = json.loads((ROOT / "testbed" / "ground_truth.json").read_text(encoding="utf-8"))["repo"]
DECLARATION = re.compile(r"\b(?:class|interface|record(?:\s+(?:class|struct))?|struct|enum|delegate\s+[\w<>\[\],.?]+)"
                         r"\s+(\w+)")


def variant_name(context, prompt):
    """The variant of a context (0shot, 1shot, ..., history) and prompt: "0shot", "0shot-general", ..."""
    return context if prompt == "exact" else f"{context}-{prompt}"


def variant_parts(variant):
    """(context, prompt) of a variant: "0shot-general" -> ("0shot", "general"), "0shot" -> ("0shot", "exact")."""
    context, _, prompt = variant.partition("-")
    return context, prompt or "exact"


def read(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def project_name(name):
    """The project name as in the .sln: Designite appends the framework of multi-target projects,
    e.g. "VietQR.Core(net6.0)" -> "VietQR.Core"."""
    return re.sub(r"\((net|netstandard|netcoreapp)[0-9][^()]*\)$", "", name)


def designite(name, base=DESIGNITE):
    """Designite rows (only the smells above) and the analyzed projects, which have a file even without smells."""
    rows, projects = [], []
    for f in sorted((base / name).glob("Designite_*_ArchSmells.csv")):
        projects.append(project_name(f.name[len("Designite_"):-len("_ArchSmells.csv")]))
        for r in read(f):
            if r["Smell"] in SMELLS:
                # Designite writes commas as "'": its list separator "' " becomes "; " as in the LLM results
                rows.append({**r, "Project": project_name(r["Project"]),
                             "Participating classes": r["Participating classes"].replace("' ", "; ")})
    return rows, projects


def simple_names(row):
    """The participating classes without namespace and type arguments: "Namespace.Class<T>" -> "Class"."""
    return {re.sub(r"<.*", "", c.strip()).split(".")[-1] for c in row["Participating classes"].split(";") if c.strip()}


def visible(name, rows):
    """The Designite rows the LLM could find: at least one participating class is declared in the .cs files it got
    (see the module docstring). None if the repo is not in repos/."""
    repo_dir = REPOS / name
    if not repo_dir.is_dir():
        return None
    from llm_analyze import projects   # here, not at the top: llm_analyze needs the anthropic package
    declared = {c for files in projects(repo_dir).values() for f in files
                for c in DECLARATION.findall(f.read_text(encoding="utf-8-sig", errors="replace"))}
    return [r for r in rows if r["Project"] == ALL_PROJECTS or simple_names(r) & declared]


# --- matching the LLM's instances to Designite's ---------------------------------------------------------------------

def namespaces(name, rows):
    """Every namespace of the repo: those in Designite's namespace metrics and those the instances are reported in."""
    known = {r["Namespace"] for f in (DESIGNITE / name).glob("Designite_*_NamespaceMetrics.csv") for r in read(f)}
    return known | {r["Namespace"] for r in rows}


def designite_components(row):
    """The components Designite lists in its description, after the last ':' and separated by "'"."""
    return {c.strip(" .") for c in row["Description"].split(":")[-1].split("'")} - {""}


def llm_components(row, known):
    """The namespaces the LLM names in its description, plus the namespace it reports the instance in. A namespace
    counts only as a whole name: OrionTV.App is not named by OrionTV.App.Views."""
    named = {n for n in known if re.search(rf"(?<![\w.]){re.escape(n)}(?![\w]|\.\w)", row["Description"])}
    return named | {row["Namespace"]}


def same_smell(d, l, known):
    """Whether the LLM instance `l` is the Designite instance `d` (see the module docstring)."""
    if d["Smell"] != l["Smell"]:
        return False
    if d["Smell"] == "Dense Structure":
        return True
    if d["Project"] != l["Project"]:
        return False
    if d["Smell"] == "Cyclic Dependency":
        return designite_components(d) == llm_components(l, known)
    if d["Smell"] == "Scattered Functionality":
        return (d["Namespace"] == l["Namespace"] and simple_names(d) & simple_names(l)
                and designite_components(d) == llm_components(l, known) - {l["Namespace"]})
    return d["Namespace"] == l["Namespace"]


def matches(designite_rows, llm_rows, known):
    """The Designite instances the LLM found: their indices, each matched to a different LLM instance."""
    used, found = set(), set()
    for i, d in enumerate(designite_rows):
        j = next((j for j, l in enumerate(llm_rows) if j not in used and same_smell(d, l, known)), None)
        if j is not None:
            used.add(j)
            found.add(i)
    return found


# --- scores -----------------------------------------------------------------------------------------------------------

def two(x):
    return "" if x is None else f"{x:.2f}"


def score(variant, smell, repos, designite_count, llm_count, tp):
    """One row of scores.csv."""
    fp, fn = llm_count - tp, designite_count - tp
    return {"variant": variant, "smell": smell, "repos": repos, "designite": designite_count, "llm": llm_count,
            "tp": tp, "fp": fp, "fn": fn,
            "precision": two(tp / llm_count if llm_count else None),
            "recall": two(tp / designite_count if designite_count else None),
            "f1": two(2 * tp / (2 * tp + fp + fn) if tp + fp + fn else None)}


def scores(found):
    """scores.csv from `found`: {variant: [(Designite rows, LLM rows, indices of the Designite rows found), per repo]}."""
    rows = []
    for variant, repos in found.items():
        for smell in SMELLS + [ALL]:
            is_smell = lambda r: smell == ALL or r["Smell"] == smell
            designite_count = sum(is_smell(r) for d_rows, _, _ in repos for r in d_rows)
            llm_count = sum(is_smell(r) for _, l_rows, _ in repos for r in l_rows)
            tp = sum(is_smell(d_rows[i]) for d_rows, _, hits in repos for i in hits)
            rows.append(score(variant, smell, len(repos), designite_count, llm_count, tp))
        f1s = [float(r["f1"]) for r in rows[-len(SMELLS) - 1:-1] if r["f1"]]
        rows.append({**dict.fromkeys(rows[-1], ""), "variant": variant, "smell": MACRO, "repos": len(repos),
                     "f1": two(mean(f1s) if f1s else None)})
    return rows


# --- main -------------------------------------------------------------------------------------------------------------

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    variants = sorted((p.name for p in LLM.iterdir() if p.is_dir()), key=lambda v: variant_parts(v)[::-1]) \
        if LLM.is_dir() else []
    if not variants:
        raise SystemExit("No LLM results in output/llm/ - run python scripts/llm_analyze.py first.")
    counts, instances, found = [], [], {}
    for repo_dir in sorted(p for p in DESIGNITE.iterdir()
                           if p.is_dir() and p.name not in ("logs", TESTBED.replace("/", "_"))):
        name = repo_dir.name
        missing = [v for v in variants if not (LLM / v / name / "ArchSmells.csv").is_file()]
        if missing:
            print(f"{name}: no LLM result for {', '.join(missing)}, skipped")
            continue
        designite_rows, projects = designite(name)
        kept = visible(name, designite_rows)
        if kept is None:
            print(f"{name}: not in repos/, generated code not left out")
        else:
            if len(kept) < len(designite_rows):
                print(f"{name}: {len(designite_rows) - len(kept)} Designite instances in code the LLM did not get, "
                      "left out")
            designite_rows = kept
        results = {"designite": designite_rows, **{v: read(LLM / v / name / "ArchSmells.csv") for v in variants}}
        projects += sorted({r["Project"] for rows in results.values() for r in rows} - set(projects))

        known = namespaces(name, [r for rows in results.values() for r in rows])
        for v in variants:
            found.setdefault(v, []).append((designite_rows, results[v], matches(designite_rows, results[v], known)))

        for tool, rows in results.items():
            instances += [{"repo": name, "tool": tool, "smell": r["Smell"], "project": r["Project"],
                           "namespace": r["Namespace"], "participating_classes": r["Participating classes"],
                           "description": r["Description"]} for r in rows]

        for project in projects:
            for smell in SMELLS:
                found_in = {tool: [r["Namespace"] for r in rows if r["Project"] == project and r["Smell"] == smell]
                            for tool, rows in results.items()}
                row = {"repo": name, "project": project, "smell": smell, "designite": len(found_in["designite"])}
                for v in variants:
                    row.update({v: len(found_in[v]), f"{v}_difference": len(found_in[v]) - len(found_in["designite"]),
                                f"{v}_common_namespaces": len(set(found_in[v]) & set(found_in["designite"]))})
                counts.append(row)

    instances.sort(key=lambda r: (r["repo"], r["project"], r["smell"], r["namespace"], r["tool"]))
    score_rows = scores(found)
    for file, rows in (("counts.csv", counts), ("instances.csv", instances), ("scores.csv", score_rows)):
        if rows:
            with open(OUT / file, "w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=list(rows[0]))
                w.writeheader()
                w.writerows(rows)
    print(f"{len(counts)} counts, {len(instances)} instances, {len(score_rows)} scores -> output/comparison/")
    for s in score_rows:
        if s["smell"] == ALL:
            macro = next(r["f1"] for r in score_rows if r["variant"] == s["variant"] and r["smell"] == MACRO)
            print(f"    {s['variant']:15} precision {s['precision']}, recall {s['recall']}, F1 {s['f1']}, "
                  f"macro F1 {macro} ({s['tp']} of Designite's {s['designite']} found, {s['fp']} false positives, {s['repos']} repos)")


if __name__ == "__main__":
    main()
