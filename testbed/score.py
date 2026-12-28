"""Compares the LLM's answers for the testbed with testbed/ground_truth.json: the commits in which it says the smells
emerged (RQ2, scripts/explain.py) and its refactorings (RQ3, scripts/refactor.py), whichever results exist. Each smell
Designite found is matched to the ground-truth smell with the same smell type and namespace (for Cyclic Dependency and
Scattered Functionality also the same components).
Needs:   output/explanations/<owner>_<repo>/explanations.json (python scripts/explain.py <owner>/<repo>) and/or
         output/refactoring[_feedback]/<owner>_<repo>/refactorings.json (python scripts/refactor.py <owner>/<repo>)
         and the same for --prompt none in output/explanations_none/ and output/refactoring_none[_feedback]/
Usage:   python testbed/score.py
Output:  output/testbed/score.csv   one row per smell: smell, expected_commit, llm_commit, verdict, llm_explanation
                                    (how and timeline), ground_truth_explanation
         verdict: correct, too_early, too_late, first_emergence (the LLM names the earlier episode of a smell that was
         removed and came back), no_answer, not_in_ground_truth, or not_found_by_designite
         output/testbed/score_none.csv   the same for --prompt none
         output/testbed/refactoring[_none][_feedback]_score.csv   one row per smell: smell, expected_types, llm_types,
                                    type_match (yes if the LLM applied one of the expected refactorings), verdict
                                    (refactor.py's checks, or not_in_ground_truth / not_found_by_designite),
                                    llm_refactoring, ground_truth_refactoring
"""
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
TRUTH = json.loads((HERE / "ground_truth.json").read_text(encoding="utf-8"))
NAME = TRUTH["repo"].replace("/", "_")
EXPLANATIONS = {f"score{prompt}.csv": ROOT / "output" / f"explanations{prompt}" / NAME / "explanations.json"
                for prompt in ("", "_none")}   # with the exact definitions and without
REFACTORINGS = {f"{folder}_score.csv": ROOT / "output" / folder / NAME / "refactorings.json"
                for folder in ("refactoring", "refactoring_feedback", "refactoring_none", "refactoring_none_feedback")}
OUT = ROOT / "output" / "testbed"
COMMITS = {c["step"]: c["commit"] for c in TRUTH["commits"]}


def step(commit):
    """The step (1 = oldest commit) of a short or full commit hash, or None."""
    commit = commit.strip().lower()
    if len(commit) < 7:
        return None
    return next((n for n, c in COMMITS.items() if c.startswith(commit) or commit.startswith(c)), None)


def matches(expected, d):
    if d["Smell"] != expected["smell"]:
        return False
    components = {c.strip(" .") for c in d["Description"].split(":")[-1].split("'")}
    if d["Smell"] == "Cyclic Dependency":   # Designite reports a cycle under one of its components
        return set(expected["components"]) == components
    if d["Smell"] == "Scattered Functionality" and set(expected["components"]) != components:
        return False
    return expected["namespace"] == d["Namespace"]


def verdict(expected, llm_commit):
    llm = step(llm_commit)
    if llm is None:
        return "no_answer"
    if llm == expected["emerged_in"]:
        return "correct"
    if llm == expected.get("first_emerged_in"):
        return "first_emergence"
    return "too_early" if llm < expected["emerged_in"] else "too_late"


def explanation(answer):
    """The LLM's explanation of one smell in one cell: how it emerged and the timeline."""
    if not answer:
        return ""
    return "\n".join([answer["how"]] + [f"- {t['commit']}: {t['change']}" for t in answer["timeline"]])


def write(file, rows):
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / file, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def score_explanations(file, score):
    rows, seen = [], set()
    for s in json.loads(file.read_text(encoding="utf-8"))["smells"]:
        d, answer = s["designite"], s.get("answer") or {}
        llm_commit = answer.get("emerged_in", "")
        expected = next((e for e in TRUTH["smells"] if matches(e, d)), None)
        if expected is None:
            rows.append({"smell": f"{d['Smell']} in {d['Namespace']}", "expected_commit": "",
                         "llm_commit": llm_commit, "verdict": "not_in_ground_truth",
                         "llm_explanation": explanation(answer), "ground_truth_explanation": ""})
        else:
            seen.add(expected["id"])
            rows.append({"smell": expected["id"], "expected_commit": COMMITS[expected["emerged_in"]],
                         "llm_commit": llm_commit, "verdict": verdict(expected, llm_commit),
                         "llm_explanation": explanation(answer),
                         "ground_truth_explanation": expected["how"]})
    for e in TRUTH["smells"]:
        if e["id"] not in seen:
            rows.append({"smell": e["id"], "expected_commit": COMMITS[e["emerged_in"]], "llm_commit": "",
                         "verdict": "not_found_by_designite", "llm_explanation": "",
                         "ground_truth_explanation": e["how"]})

    write(score, rows)
    width = max(len(r["smell"]) for r in rows)
    print(f"{'smell':{width}}  expected    llm         verdict")
    for r in rows:
        print(f"{r['smell']:{width}}  {r['expected_commit']:10}  {r['llm_commit'][:10]:10}  {r['verdict']}")
    correct = sum(r["verdict"] == "correct" for r in rows)
    print(f"{correct}/{len(rows)} correct -> output/testbed/{score}")



def refactoring(answer):
    """The LLM's refactoring of one smell in one cell: its steps and rationale."""
    if not answer:
        return ""
    return "Steps:\n" + "\n".join(f"- {step}" for step in answer["steps"]) + f"\nRationale: {answer['rationale']}"


def score_refactorings(file, score):
    rows, seen = [], set()
    for s in json.loads(file.read_text(encoding="utf-8"))["smells"]:
        d, answer = s["designite"], s.get("answer") or {}
        llm_types = answer.get("refactorings", [])
        expected = next((e for e in TRUTH["smells"] if matches(e, d)), None)
        row = {"smell": f"{d['Smell']} in {d['Namespace']}", "expected_types": "", "llm_types": "; ".join(llm_types),
               "type_match": "", "verdict": s["verdict"], "llm_refactoring": refactoring(answer),
               "ground_truth_refactoring": ""}
        if expected:
            seen.add(expected["id"])
            types = expected["refactoring"]["types"]
            row.update(smell=expected["id"], expected_types="; ".join(types),
                       type_match=("yes" if set(types) & set(llm_types) else "no") if llm_types else "",
                       ground_truth_refactoring=expected["refactoring"]["fix"])
        else:
            row["verdict"] = f"not_in_ground_truth ({s['verdict']})"
        rows.append(row)
    rows += [{"smell": e["id"], "expected_types": "; ".join(e["refactoring"]["types"]), "llm_types": "",
              "type_match": "", "verdict": "not_found_by_designite", "llm_refactoring": "",
              "ground_truth_refactoring": e["refactoring"]["fix"]}
             for e in TRUTH["smells"] if e["id"] not in seen]

    write(score, rows)
    width = max(len(r["smell"]) for r in rows)
    print(f"{'smell':{width}}  type match  verdict")
    for r in rows:
        print(f"{r['smell']:{width}}  {r['type_match']:10}  {r['verdict']}")
    print(f"{sum(r['verdict'] == 'fixed' for r in rows)}/{len(rows)} fixed, "
          f"{sum(r['type_match'] == 'yes' for r in rows)}/{len(rows)} expected refactoring "
          f"-> output/testbed/{score}")


def main():
    if not any(file.is_file() for file in [*EXPLANATIONS.values(), *REFACTORINGS.values()]):
        raise SystemExit(f"No results for {TRUTH['repo']} - run python scripts/explain.py {TRUTH['repo']} "
                         f"and/or python scripts/refactor.py {TRUTH['repo']}")
    for scorer, files in ((score_explanations, EXPLANATIONS), (score_refactorings, REFACTORINGS)):
        for score, file in files.items():
            if file.is_file():
                scorer(file, score)


if __name__ == "__main__":
    main()
