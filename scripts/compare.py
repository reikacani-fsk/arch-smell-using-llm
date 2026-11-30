"""Puts the architectural smells found by Designite and by each LLM prompt variant (output/llm/<N>shot/, output/llm/history/) side by side,
for every repo that has Designite results and at least one LLM result.
Usage:   python scripts/compare.py
Output:  output/comparison/counts.csv      per repo, project and smell: number of instances found by Designite, and for each
                                           variant (0shot, 1shot, ..., history) the number found by the LLM, the difference
                                           (llm - designite) and the number of namespaces flagged by both
                                           (empty when that variant has no result for the repo)
         output/comparison/instances.csv  every smell instance found by Designite or an LLM variant, one row each
         output/comparison/scores.csv     per variant and smell, and for all smells together: how well the LLM agrees
                                           with Designite, summed over the repos the variant has results for (see below)

Scores. Designite is the reference. Each LLM instance is matched to at most one Designite instance of the same repo, and
each Designite instance to at most one LLM instance (so a smell the LLM reports twice counts once as found and once as
a false positive). An LLM instance matches a Designite instance when it is the same smell and
  Cyclic Dependency        the same project and the same components in the cycle: those Designite lists, and those
                           the LLM names in its description plus its namespace. The namespace an instance is reported
                           in does not matter, since the definitions let either tool report a cycle in any of its
                           components.
  Scattered Functionality  the same project, and the LLM names (in its description or as namespace) every component
                           Designite lists. Designite reports the smell in the namespace of the scattered method, the
                           LLM in one of the components, so here too the namespace does not matter.
  Dense Structure          always: Designite reports at most one per solution
  any other smell          the same project and namespace
Then, per variant and smell:
  tp         Designite's instances the LLM found (true positives)
  fp         the LLM's instances Designite does not have (false positives)
  fn         Designite's instances the LLM missed (false negatives)
  precision  tp / (tp + fp): the share of the LLM's instances that Designite also found; empty if the LLM found none
  recall     tp / (tp + fn): the share of Designite's instances the LLM found; empty if Designite found none
  f1         2 * precision * recall / (precision + recall); 0 if tp is 0, empty if precision or recall is empty
"""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DESIGNITE = ROOT / "output" / "designite"
LLM = ROOT / "output" / "llm"
OUT = ROOT / "output" / "comparison"
SMELLS = ["Cyclic Dependency", "Unstable Dependency", "Ambiguous Interface", "God Component",
          "Feature Concentration", "Scattered Functionality", "Dense Structure"]
ALL = "All smells"


def read(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def designite(name, base=DESIGNITE):
    """Designite rows (only the smells above) and the analyzed projects, which have a file even without smells."""
    rows, projects = [], []
    for f in sorted((base / name).glob("Designite_*_ArchSmells.csv")):
        projects.append(f.name[len("Designite_"):-len("_ArchSmells.csv")])
        for r in read(f):
            if r["Smell"] in SMELLS:
                # Designite writes commas as "'": its list separator "' " becomes "; " as in the LLM results
                rows.append({**r, "Participating classes": r["Participating classes"].replace("' ", "; ")})
    return rows, projects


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
        return designite_components(d) <= llm_components(l, known)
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

def score(variant, smell, repos, designite_count, llm_count, tp):
    """One row of scores.csv."""
    precision = tp / llm_count if llm_count else None
    recall = tp / designite_count if designite_count else None
    f1 = None if precision is None or recall is None else \
        0.0 if tp == 0 else 2 * precision * recall / (precision + recall)
    two = lambda x: "" if x is None else f"{x:.2f}"
    return {"variant": variant, "smell": smell, "repos": repos, "designite": designite_count, "llm": llm_count,
            "tp": tp, "fp": llm_count - tp, "fn": designite_count - tp,
            "precision": two(precision), "recall": two(recall), "f1": two(f1)}


def scores(found):
    """scores.csv from `found`: {variant: [(Designite rows, LLM rows, indices of the Designite rows found), per repo]}."""
    rows = []
    for variant, repos in found.items():
        for smell in SMELLS + [ALL]:
            is_smell = lambda r: smell == ALL or r["Smell"] == smell
            designite_count = sum(is_smell(r) for d_rows, _, _ in repos for r in d_rows)
            llm_count = sum(is_smell(r) for _, l_rows, _ in repos for r in l_rows)
            tp = sum(is_smell(d_rows[i]) for d_rows, _, hits in repos for i in hits)
            if designite_count or llm_count:
                rows.append(score(variant, smell, len(repos), designite_count, llm_count, tp))
    return rows


# --- main -------------------------------------------------------------------------------------------------------------

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    variants = sorted(p.name for p in LLM.iterdir() if p.is_dir()) if LLM.is_dir() else []
    counts, instances, found = [], [], {}
    for repo_dir in sorted(p for p in DESIGNITE.iterdir() if p.is_dir() and p.name != "logs"):
        name = repo_dir.name
        llm = {v: read(LLM / v / name / "ArchSmells.csv") for v in variants if (LLM / v / name / "ArchSmells.csv").is_file()}
        if not llm:
            print(f"{name}: no LLM results, skipped")
            continue
        designite_rows, projects = designite(name)
        results = {"designite": designite_rows, **llm}
        projects += sorted({r["Project"] for rows in llm.values() for r in rows} - set(projects))

        known = namespaces(name, [r for rows in results.values() for r in rows])
        for v, rows in llm.items():
            found.setdefault(v, []).append((designite_rows, rows, matches(designite_rows, rows, known)))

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
                    columns = [v, f"{v}_difference", f"{v}_common_namespaces"]
                    if v in found_in:
                        row.update(zip(columns, [len(found_in[v]), len(found_in[v]) - len(found_in["designite"]),
                                                 len(set(found_in[v]) & set(found_in["designite"]))]))
                    else:
                        row.update(dict.fromkeys(columns, ""))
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
            print(f"    {s['variant']:8} precision {s['precision']}, recall {s['recall']}, F1 {s['f1']} "
                  f"({s['tp']} of Designite's {s['designite']} found, {s['fp']} false positives, {s['repos']} repos)")


if __name__ == "__main__":
    main()
