"""Asks an LLM to detect the architectural smells of each repo in repos/ (same code version and projects as Designite).
The LLM gets the .cs files MSBuild compiles for the C# projects in the .sln closest to the repo root (the code Designite
analyzes), and the smell definitions as system prompt: Designite's exact rules (prompts/arch_smells.md, default) or,
with --prompt general, general definitions without its rules (prompts/arch_smells_general.md).
With --shots N it first sees the N worked examples in prompts/examples/1..N (code as a user turn, answer.json as reply).
With --history it also gets a summary of the repo's git history up to the analyzed commit (see history.py), 0-shot only.
The RQ2 testbed is skipped.
Needs:   repos cloned by scripts/analyze.sh, the .NET SDK (8 or later), pip install -r requirements.txt, and ANTHROPIC_API_KEY in .env (see .env-example)
Usage:   python scripts/llm_analyze.py [--shots N]                      all repos with Designite results (default N = 0)
         python scripts/llm_analyze.py [--shots N] owner/repo [...]     only the given repos
         python scripts/llm_analyze.py --history [owner/repo ...]       code + git history (default: all repos with Designite results)
         python scripts/llm_analyze.py --prompt general [...]           any of the above with the general definitions
Output:  output/llm/<N>shot/<owner>_<repo>/ArchSmells.csv   one row per smell instance, like Designite's *_ArchSmells.csv
         output/llm/<N>shot/<owner>_<repo>/response.json    model, prompt, shots, token usage and the raw answer
         output/llm/history/<owner>_<repo>/                 the same for --history, plus history.md (the summary given)
         output/llm/<N>shot-general/, history-general/      the same with --prompt general
"""
import argparse
import csv
import json
import re
import subprocess
from pathlib import Path

import anthropic
from dotenv import load_dotenv

import history
from compare import ALL_PROJECTS, SMELLS, TESTBED, variant_name

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")
OUT = ROOT / "output" / "llm"
MODEL = "claude-opus-5-5"
EFFORT = "high"
MIN_COMMITS = 10  # --history skips repos with fewer commits changing the analyzed files
CONTEXT = 1_000_000  # the model's context window: repos whose prompt and answer do not fit are skipped
MAX_TOKENS = 64000   # the longest answer, thinking included
PROMPTS = {"exact": "arch_smells.md", "general": "arch_smells_general.md"}   # --prompt: the smell definitions
EXAMPLES = sorted((p for p in (ROOT / "prompts" / "examples").iterdir() if p.is_dir()), key=lambda p: int(p.name))


def msbuild(csproj, *args):
    """Evaluates csproj (no build): its Compile items and TargetFrameworks, as JSON."""
    run = subprocess.run(["dotnet", "msbuild", str(csproj), "-getItem:Compile", "-getProperty:TargetFrameworks",
                          "-nologo", *args],
                         cwd=csproj.parent, capture_output=True, text=True, encoding="utf-8", errors="replace")
    try:
        return json.loads(run.stdout)
    except json.JSONDecodeError:
        lines = (run.stdout + run.stderr).strip().splitlines() or ["no output"]
        error = next((l for l in lines if "error" in l.lower()), lines[-1])
        raise RuntimeError(f"MSBuild could not list the files of {csproj.name}: {error.strip()[:300]}")


def compiled_files(csproj, repo_dir):
    """The .cs files MSBuild compiles for csproj (as Designite sees them): <Compile Remove/Include> applied.
    Multi-target projects list no files until a framework is chosen: the first one, as Designite does."""
    result = msbuild(csproj)
    frameworks = result["Properties"]["TargetFrameworks"]
    if frameworks:
        result = msbuild(csproj, f"-p:TargetFramework={frameworks.split(';')[0].strip()}")
    files = {Path(i["FullPath"]).resolve() for i in result["Items"].get("Compile", [])}
    return sorted(f for f in files if f.suffix == ".cs" and f.is_file() and f.is_relative_to(repo_dir)
                  and not {"bin", "obj"} & set(f.relative_to(repo_dir).parts))


def projects(repo_dir):
    """{project name: [.cs files]} of the .sln closest to the repo root, the one analyze.sh gives Designite."""
    repo_dir = repo_dir.resolve()
    slns = sorted(repo_dir.rglob("*.sln"), key=lambda p: (len(p.parts), str(p)))
    if not slns:
        return {}
    text = slns[0].read_text(encoding="utf-8-sig", errors="replace")
    result = {}
    for name, csproj in re.findall(r'^Project\("[^"]*"\)\s*=\s*"([^"]+)",\s*"([^"]+\.csproj)"', text, re.M):
        csproj = slns[0].parent / csproj.replace("\\", "/")
        if not csproj.is_file():   # listed in the .sln but missing from the repo
            continue
        files = compiled_files(csproj, repo_dir)
        if files:
            result[name] = files
    return result


def prompt(repo_dir, project_files, history_text=""):
    parts = []
    for name, files in project_files.items():
        parts.append(f'<project name="{name}">')
        for f in files:
            code = f.read_text(encoding="utf-8-sig", errors="replace")
            parts.append(f'<file path="{f.relative_to(repo_dir).as_posix()}">\n{code}\n</file>')
        parts.append("</project>")
    if history_text:
        parts.append(history_text)
    parts.append(f"Detect the architectural smells in the C# projects above: {', '.join(project_files)}.")
    return "\n".join(parts)


def messages(repo_dir, project_files, shots, history_text=""):
    """The first `shots` examples as user/assistant turns (each project is a folder of the example), then the repo."""
    turns = []
    for example in EXAMPLES[:shots]:
        example_files = {p.name: sorted(p.rglob("*.cs")) for p in sorted(example.iterdir()) if p.is_dir()}
        turns += [{"role": "user", "content": prompt(example, example_files)},
                  {"role": "assistant", "content": (example / "answer.json").read_text(encoding="utf-8")}]
    return turns + [{"role": "user", "content": prompt(repo_dir, project_files, history_text)}]


def schema(project_names):
    instance = {
        "type": "object",
        "additionalProperties": False,
        "required": ["smell", "project", "namespace", "description", "participating_classes"],
        "properties": {
            "smell": {"type": "string", "enum": SMELLS},
            "project": {"type": "string", "enum": project_names + [ALL_PROJECTS]},   # Dense Structure
            "namespace": {"type": "string"},
            "description": {"type": "string"},
            "participating_classes": {"type": "array", "items": {"type": "string"}},
        },
    }
    return {"type": "object", "additionalProperties": False, "required": ["smells"],
            "properties": {"smells": {"type": "array", "items": instance}}}


def analyze(client, system, msgs, project_files):
    with client.messages.stream(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        system=system,
        messages=msgs,
        thinking={"type": "adaptive"},
        output_config={"effort": EFFORT,
                       "format": {"type": "json_schema", "schema": schema(list(project_files))}},
    ) as stream:
        message = stream.get_final_message()
    if message.stop_reason != "end_turn":
        raise RuntimeError(f"model stopped with '{message.stop_reason}'")
    return message, json.loads(next(b.text for b in message.content if b.type == "text"))["smells"]


def main(selected, shots, with_history, definitions):
    system = (ROOT / "prompts" / PROMPTS[definitions]).read_text(encoding="utf-8")
    variant = variant_name("history" if with_history else f"{shots}shot", definitions)
    with open(ROOT / "data" / "subjects.csv", newline="") as f:
        subjects = list(csv.DictReader(f))
    for r in selected:
        if r not in {s["repo"] for s in subjects}:
            print(f"{r}: not in data/subjects.csv, skipped")
    client = anthropic.Anthropic()

    for s in subjects:
        name = s["repo"].replace("/", "_")
        if selected and s["repo"] not in selected:
            continue
        if not selected and not (ROOT / "output" / "designite" / name).is_dir():
            continue
        print(s["repo"])
        if s["repo"] == TESTBED:
            print("    the RQ2 testbed, skipped")
            continue
        repo_dir = ROOT / "repos" / name
        if not repo_dir.is_dir():
            print("    not in repos/ - run scripts/analyze.sh first, skipped")
            continue
        try:
            project_files = projects(repo_dir)
        except (RuntimeError, FileNotFoundError) as e:
            print(f"    {e}, skipped")
            continue
        if not project_files:
            print("    no C# projects found, skipped")
            continue
        print(f"    {len(project_files)} projects, {sum(map(len, project_files.values()))} .cs files")

        history_text = ""
        if with_history:
            history_text, n_commits = history.summary(repo_dir, s["commit"], project_files)
            if n_commits < MIN_COMMITS:
                print(f"    only {n_commits} commits change the analyzed files (< {MIN_COMMITS}), skipped")
                continue
            print(f"    history: {n_commits} commits")

        msgs = messages(repo_dir, project_files, shots, history_text)
        try:
            n_tokens = client.messages.count_tokens(model=MODEL, system=system, messages=msgs).input_tokens
            if n_tokens + MAX_TOKENS > CONTEXT:
                print(f"    too large: {n_tokens} input tokens + {MAX_TOKENS} for the answer > {CONTEXT}, skipped")
                continue
            print(f"    {n_tokens} input tokens")
            message, smells = analyze(client, system, msgs, project_files)
        except (anthropic.APIError, RuntimeError) as e:
            print(f"    LLM failed: {e}")
            continue

        out = OUT / variant / name
        out.mkdir(parents=True, exist_ok=True)
        if with_history:
            (out / "history.md").write_text(history_text + "\n", encoding="utf-8")
        with open(out / "ArchSmells.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["Smell", "Project", "Namespace", "Description", "Participating classes"])
            for i in smells:
                w.writerow([i["smell"], i["project"], i["namespace"], i["description"],
                            "; ".join(i["participating_classes"])])
        (out / "response.json").write_text(json.dumps(
            {"repo": s["repo"], "commit": s["commit"], "model": message.model, "effort": EFFORT, "prompt": definitions,
             "shots": shots, "history": with_history, "usage": message.usage.model_dump(), "smells": smells},
            indent=2), encoding="utf-8")
        print(f"    {len(smells)} smells -> {out.relative_to(ROOT).as_posix()}/")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("repos", nargs="*", help="owner/repo as in data/subjects.csv (default: all with Designite results)")
    parser.add_argument("--shots", type=int, default=0, choices=range(len(EXAMPLES) + 1),
                        help="number of worked examples from prompts/examples/ shown before the repo")
    parser.add_argument("--history", action="store_true",
                        help="also give the LLM a summary of the git history (0-shot only)")
    parser.add_argument("--prompt", choices=PROMPTS, default="exact",
                        help="smell definitions: Designite's exact rules or general ones (default: exact)")
    args = parser.parse_args()
    if args.history and args.shots:
        parser.error("--history is compared with the 0-shot baseline and cannot be combined with --shots")
    main(args.repos, args.shots, args.history, args.prompt)
