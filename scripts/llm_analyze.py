"""Asks an LLM to detect the architectural smells of each repo in repos/ (same code version and projects as Designite).
The LLM gets the .cs files MSBuild compiles for the C# projects in the .sln closest to the repo root (the code Designite
analyzes), and the smell definitions as system prompt: Designite's exact rules (prompts/arch_smells.md, default) or,
with --prompt general, general definitions without its rules (prompts/arch_smells_general.md).
With --shots N it first sees the N worked examples in prompts/examples/1..N (code as a user turn, answer.json as reply).
With --history it also gets a summary of the repo's git history up to the analyzed commit (see history.py), 0-shot only.
Each combination is a variant: 0shot, 1shot, 2shot, history, and the same with -general. The RQ2 testbed is skipped.
Every variant of every repo is an independent request; all are sent as one batch (Message Batches API: half the price,
done within an hour in most cases, 24 at most). Finished variants are skipped; delete a result's folder to run it again.
If the script stops before the answers are saved, the next run collects them. It also sends failed requests again.
Needs:   repos cloned by scripts/analyze.sh, the .NET SDK (8 or later), pip install -r requirements.txt, and ANTHROPIC_API_KEY in .env (see .env-example)
Usage:   python scripts/llm_analyze.py [--shots N]                      all repos with Designite results (default N = 0)
         python scripts/llm_analyze.py [--shots N] owner/repo [...]     only the given repos
         python scripts/llm_analyze.py --history [owner/repo ...]       code + git history (default: all repos with Designite results)
         python scripts/llm_analyze.py --prompt general [...]           any of the above with the general definitions
         python scripts/llm_analyze.py --all [owner/repo ...]           all variants
Output:  output/llm/<N>shot/<owner>_<repo>/ArchSmells.csv   one row per smell instance, like Designite's *_ArchSmells.csv
         output/llm/<N>shot/<owner>_<repo>/response.json    model, prompt, shots, token usage and the raw answer
         output/llm/history/<owner>_<repo>/                 the same for --history, plus history.md (the summary given)
         output/llm/<N>shot-general/, history-general/      the same with --prompt general
         output/llm/batch.json                              the batch that was sent, until its answers are saved
"""
import argparse
import csv
import json
import re
import subprocess
import time
from pathlib import Path

import anthropic
from dotenv import load_dotenv

import history
from compare import ALL_PROJECTS, DESIGNITE, SMELLS, TESTBED, read as read_csv, variant_name, variant_parts

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")
OUT = ROOT / "output" / "llm"
MODEL = "claude-opus-5-5"
EFFORT = "high"
CONTEXT = 1_000_000   # the model's context window: repos whose prompt and answer do not fit are skipped
MAX_TOKENS = 100_000  # the longest answer, thinking included
MAX_RETRIES = 10      # of an API call after a dropped connection or an overloaded API
POLL = 60             # seconds between two checks whether the batch has ended
PROMPTS = {"exact": "arch_smells.md", "general": "arch_smells_general.md"}   # --prompt: the smell definitions
EXAMPLES = sorted((p for p in (ROOT / "prompts" / "examples").iterdir() if p.is_dir()), key=lambda p: int(p.name))
VARIANTS = [variant_name(context, definitions) for definitions in PROMPTS
            for context in [*(f"{n}shot" for n in range(len(EXAMPLES) + 1)), "history"]]   # --all
BATCH = OUT / "batch.json"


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


def settings(variant):
    """(shots, with history, definitions) of a variant: "2shot-general" -> (2, False, "general")."""
    context, definitions = variant_parts(variant)
    with_history = context == "history"
    return 0 if with_history else int(context.removesuffix("shot")), with_history, definitions


def finished(variant, name, commit):
    """Whether there is a result of this variant for the analyzed commit of the repo."""
    file = OUT / variant / name / "response.json"
    return file.is_file() and json.loads(file.read_text(encoding="utf-8"))["commit"] == commit


# --- the batch -------------------------------------------------------------------------------------------------------

def request(variant, repo_dir, commit, project_files):
    """The API parameters of one request. Saves the history summary it contains, if any."""
    shots, with_history, definitions = settings(variant)
    history_text = history.summary(repo_dir, commit, project_files) if with_history else ""
    if with_history:
        out = OUT / variant / repo_dir.name
        out.mkdir(parents=True, exist_ok=True)
        (out / "history.md").write_text(history_text + "\n", encoding="utf-8")
    return {"model": MODEL,
            "max_tokens": MAX_TOKENS,
            "system": (ROOT / "prompts" / PROMPTS[definitions]).read_text(encoding="utf-8"),
            "messages": messages(repo_dir, project_files, shots, history_text),
            "thinking": {"type": "adaptive"},
            "output_config": {"effort": EFFORT,
                              "format": {"type": "json_schema", "schema": schema(list(project_files))}}}


def prepare(client, selected, variants):
    """The requests of all variants that are not finished, and what each is for: {custom_id: {variant, repo, commit}}."""
    requests, sent = [], {}
    commits = {s["repo"]: s["commit"] for s in read_csv(ROOT / "data" / "subjects.csv")}
    for repo in dict.fromkeys(selected) or [r for r in commits if (DESIGNITE / r.replace("/", "_")).is_dir()]:
        print(repo)
        if repo not in commits or repo == TESTBED:
            print("    the RQ2 testbed, skipped" if repo == TESTBED else "    not in data/subjects.csv, skipped")
            continue
        commit, name = commits[repo], repo.replace("/", "_")
        missing = [v for v in variants if not finished(v, name, commit)]
        if not missing:
            print("    finished, skipped")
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

        for variant in missing:
            params = request(variant, repo_dir, commit, project_files)
            n_tokens = client.messages.count_tokens(
                model=MODEL, system=params["system"], messages=params["messages"]).input_tokens
            if n_tokens + MAX_TOKENS > CONTEXT:
                print(f"    {variant}: too large: {n_tokens} input tokens + {MAX_TOKENS} for the answer > {CONTEXT}, "
                      "skipped")
                continue
            print(f"    {variant}: {n_tokens} input tokens")
            custom_id = str(len(requests))
            requests.append({"custom_id": custom_id, "params": params})
            sent[custom_id] = {"variant": variant, "repo": repo, "commit": commit}
    return requests, sent


def save(result, variant, repo, commit):
    """Writes the answer to a request to output/llm/ and returns its number of smells; RuntimeError or
    ValueError if it failed."""
    if result.type != "succeeded":   # errored, expired or canceled
        raise RuntimeError(result.error.error.message if result.type == "errored" else result.type)
    message = result.message
    if message.stop_reason != "end_turn":
        raise RuntimeError(f"model stopped with '{message.stop_reason}'")
    smells = json.loads(next((b.text for b in message.content if b.type == "text"), ""))["smells"]

    shots, with_history, definitions = settings(variant)
    out = OUT / variant / repo.replace("/", "_")
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "ArchSmells.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Smell", "Project", "Namespace", "Description", "Participating classes"])
        for i in smells:
            w.writerow([i["smell"], i["project"], i["namespace"], i["description"],
                        "; ".join(i["participating_classes"])])
    (out / "response.json").write_text(json.dumps(   # last: it marks the variant as finished
        {"repo": repo, "commit": commit, "model": message.model, "effort": EFFORT, "prompt": definitions,
         "shots": shots, "history": with_history, "usage": message.usage.model_dump(), "smells": smells},
        indent=2), encoding="utf-8")
    return len(smells)


def collect(client):
    """Waits until the batch in batch.json has ended and saves its answers."""
    batch = json.loads(BATCH.read_text(encoding="utf-8"))
    print(f"Waiting for batch {batch['id']} ({len(batch['requests'])} requests). If you stop, the next run continues here.")
    while client.messages.batches.retrieve(batch["id"]).processing_status != "ended":
        time.sleep(POLL)
    for r in client.messages.batches.results(batch["id"]):
        sent = batch["requests"][r.custom_id]
        try:
            outcome = f"{save(r.result, **sent)} smells"
        except (RuntimeError, ValueError) as e:
            outcome = f"failed: {e}"
        print(f"    {sent['repo']} {sent['variant']}: {outcome}")
    BATCH.unlink()


def main(selected, variants):
    client = anthropic.Anthropic(max_retries=MAX_RETRIES)
    OUT.mkdir(parents=True, exist_ok=True)
    if BATCH.is_file():   # sent by an earlier run that stopped before its answers were saved
        collect(client)
    requests, sent = prepare(client, selected, variants)
    if not requests:
        print("Nothing to send.")
        return
    batch = client.messages.batches.create(requests=requests)
    BATCH.write_text(json.dumps({"id": batch.id, "requests": sent}, indent=2), encoding="utf-8")
    collect(client)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("repos", nargs="*", help="owner/repo as in data/subjects.csv (default: all with Designite results)")
    context = parser.add_mutually_exclusive_group()
    context.add_argument("--shots", type=int, default=0, choices=range(len(EXAMPLES) + 1),
                         help="number of worked examples from prompts/examples/ shown before the repo")
    context.add_argument("--history", action="store_true",
                         help="also give the LLM a summary of the git history (0-shot only)")
    context.add_argument("--all", action="store_true", help=f"all variants: {', '.join(VARIANTS)}")
    parser.add_argument("--prompt", choices=PROMPTS,
                        help="smell definitions: Designite's exact rules or general ones (default: exact)")
    args = parser.parse_args()
    if args.all and args.prompt:
        parser.error("--all already includes both prompts")
    main(args.repos, VARIANTS if args.all else
         [variant_name("history" if args.history else f"{args.shots}shot", args.prompt or "exact")])
