"""Asks an LLM agent to explain how and when each architectural smell found by Designite emerged (RQ2).
One agent session per project: the LLM gets all Designite smells of the project (with their participating classes and
the files declaring them) and, unless --prompt none, the exact definitions of those smells from prompts/arch_smells.md,
but no history. It explores the git history itself with read-only tools (git_log, git_show, read_file, list_files,
grep), limited to the analyzed commit and its ancestors, and ends by calling submit_explanations.
prompts/explain_smell.md is the system prompt.
Designite reports Dense Structure for "<All projects included>", so it gets its own session.
Commits the LLM cites that are not in the analyzed history (invented ones) are recorded as unknown_commits.
Finished repos are skipped, those with a failed session run again; delete a repo's output folder to run it again.
Needs:   repos cloned by scripts/analyze.sh, Designite results in output/designite/, and ANTHROPIC_API_KEY in .env
Usage:   python scripts/explain.py                     all repos with Designite results
         python scripts/explain.py owner/repo [...]    only the given repos
         python scripts/explain.py --prompt none [...] without the smell definitions -> output/explanations_none/
Output:  output/explanations/<owner>_<repo>/explanations.json   per smell: Designite's finding, its files,
                                                                the LLM's answer and unknown_commits; per session:
                                                                every step (text and tool calls), token usage, and
                                                                what the context safeguards did (see explore)
         output/explanations/<owner>_<repo>/explanations.md     the same, readable, e.g. for developers to rate
         output/explanations/<owner>_<repo>/prompts/<project>.md  the first message of each session
"""
import argparse
import csv
import json
import re
import subprocess
import time
from collections import Counter

import anthropic

try:   # the HTTP library of the anthropic SDK: httpx2 in newer versions, httpx before
    import httpx2 as httpx
except ImportError:
    import httpx

from compare import DESIGNITE, designite
from llm_analyze import EFFORT, MODEL, ROOT, projects

OUT = {"exact": ROOT / "output" / "explanations", "none": ROOT / "output" / "explanations_none"}   # --prompt
DEFINITIONS = (ROOT / "prompts" / "arch_smells.md").read_text(encoding="utf-8")
UNIT = DEFINITIONS[DEFINITIONS.index("# Unit of analysis"):DEFINITIONS.index("# Architectural smells")].strip()
ALL_PROJECTS = "<All projects included>"   # Designite's project for Dense Structure
MAX_STEPS = 200             # model turns per session; a session that has not submitted by then fails
SUBMIT_STEPS = 10           # in the last steps of a session the model is asked to submit right away
# Long sessions must stay within the context window (1,000,000 tokens), in three layers:
MAX_RESULT_CHARS = 20_000   # 1. characters per tool result; longer results are cut off with a hint to narrow them
CONTEXT_BETA = "context-management-2025-06-27"
CLEAR_TOOL_RESULTS = {      # 2. above `trigger` input tokens the API removes the oldest tool results; the model keeps
    "type": "clear_tool_uses_20250919",        # its own text and tool calls and can call a tool again
    "trigger": {"type": "input_tokens", "value": 400_000},
    "keep": {"type": "tool_uses", "value": 10},                     # the latest tool results stay
    "clear_at_least": {"type": "input_tokens", "value": 100_000},   # each clearing rewrites the prompt cache: clear
}                                                                   # rarely, and much at once
SUBMIT_AT = 800_000         # 3. input tokens of a turn from which the model is asked to submit right away
PAGE_LINES = 500            # lines per call of read_file and of git_show with a path; more via start_line
RETRIES = 5                 # retries of a model turn after a dropped connection or an overloaded API (15 s, 30 s, ...)
USAGE = ["input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"]
EXPLANATION = {
    "type": "object",
    "additionalProperties": False,
    "required": ["smell_id", "emerged_in", "how", "timeline"],
    "properties": {
        "smell_id": {"type": "integer"},
        "emerged_in": {"type": "string", "description": "short hash of the commit the smell last emerged in, or empty"},
        "how": {"type": "string"},
        "timeline": {"type": "array", "items": {
            "type": "object", "additionalProperties": False, "required": ["commit", "change"],
            "properties": {"commit": {"type": "string"}, "change": {"type": "string"}}}},
    },
}


def tool(name, description, **properties):
    """A strict tool definition whose parameters are all required."""
    return {"name": name, "description": description, "strict": True,
            "input_schema": {"type": "object", "properties": properties, "required": list(properties),
                             "additionalProperties": False}}


COMMIT = {"type": "string", "description": "short hash of the analyzed commit or one of its ancestors (e.g. abc1234~1)"}
PATH = {"type": "string", "description": "repo-relative path of a file or directory, or empty for the whole repo"}
START = {"type": "integer", "description": "first line to show, 1 for the start"}
TOOLS = [
    tool("git_log", "List the commits up to the analyzed version, oldest first (merge commits excluded): short hash, "
                    "date and message header. With a path, only the commits that changed it.", path=PATH),
    tool("git_show", "Show one commit. Without a path: its full message and the files it changed with line counts. "
                     f"With a file path: its diff of that file, {PAGE_LINES} lines at a time from start_line.",
         commit=COMMIT, path=PATH, start_line=START),
    tool("read_file", f"Show a file as it was at a commit, with line numbers, {PAGE_LINES} lines at a time from "
                      "start_line.", commit=COMMIT, path={"type": "string", "description": "repo-relative file path"},
         start_line=START),
    tool("list_files", "List the files that existed at a commit, optionally only below a directory.",
         commit=COMMIT, path=PATH),
    tool("grep", "Search the files as they were at a commit for a regular expression (git grep -E); shows "
                 "path:line:text for each match.", commit=COMMIT,
         pattern={"type": "string", "description": "extended regular expression"}, path=PATH),
    tool("submit_explanations", "Submit the explanations of all smells. Call this once, at the end.",
         explanations={"type": "array", "items": EXPLANATION}),
]


def git(repo_dir, *args):
    return subprocess.run(["git", "-c", "core.quotepath=off", "-C", str(repo_dir), *args],
                          capture_output=True, text=True, encoding="utf-8", errors="replace", check=True).stdout


def prompt_text(file, prompt):
    """prompts/`file` for --prompt `prompt`: text in <exact> tags is only for `exact`, text in <none> tags for `none`."""
    text, other = (ROOT / "prompts" / file).read_text(encoding="utf-8"), {"exact": "none", "none": "exact"}[prompt]
    return re.sub(rf"</?{prompt}>", "", re.sub(rf"<{other}>.*?</{other}>", "", text, flags=re.S))


def definition(smell):
    m = re.search(rf"^## {re.escape(smell)}\n(.*?)(?=^#)", DEFINITIONS, re.M | re.S)
    return m.group(1).strip()


def class_files(repo_dir, project_files):
    """{project: {simple class name: {repo-relative paths of the .cs files declaring it}}}, plus ALL_PROJECTS for
    smells Designite reports for the whole solution."""
    result = {ALL_PROJECTS: {}}
    for project, files in project_files.items():
        for f in files:
            code = f.read_text(encoding="utf-8-sig", errors="replace")
            for name in re.findall(r"\b(?:class|interface|record|struct|enum)\s+(\w+)", code):
                for key in (project, ALL_PROJECTS):
                    result.setdefault(key, {}).setdefault(name, set()).add(f.relative_to(repo_dir).as_posix())
    return result


def smell_files(declared, d):
    """The repo-relative paths of the .cs files declaring the participating classes of Designite row `d`. Classes that
    are not in its project are looked up in all projects (Scattered Functionality lists classes of other projects)."""
    classes = [c.strip().split(".")[-1] for c in d["Participating classes"].split(";") if c.strip()]
    in_project = declared.get(d["Project"], {})
    return sorted(set().union(*(in_project.get(c) or declared[ALL_PROJECTS].get(c, set()) for c in classes)))


def revision(repo_dir, commit, rev):
    """The full hash of `rev` if it is the analyzed `commit` or one of its ancestors; ValueError otherwise."""
    if not rev or rev.startswith("-"):
        raise ValueError(f"invalid commit '{rev}'")
    try:
        sha = git(repo_dir, "rev-parse", "--verify", "--quiet", f"{rev}^{{commit}}").strip()
    except subprocess.CalledProcessError:
        raise ValueError(f"unknown commit '{rev}'")
    try:
        git(repo_dir, "merge-base", "--is-ancestor", sha, commit)
    except subprocess.CalledProcessError:
        raise ValueError(f"commit '{rev}' is after the analyzed version {commit[:10]}; only it and its ancestors "
                         "can be used")
    return sha


def page(lines, start_line):
    """`PAGE_LINES` of `lines` from `start_line` (1-based), with a note if there are more."""
    start = max(start_line, 1)
    shown = lines[start - 1:start - 1 + PAGE_LINES]
    text = "\n".join(shown)
    end = start - 1 + len(shown)
    if end < len(lines):
        text += f"\n... (lines {start}-{end} of {len(lines)}; call again with start_line={end + 1} for more)"
    return text


def run_tool(repo_dir, commit, name, args):
    """The result of tool `name` on the repo at the analyzed `commit`; ValueError or CalledProcessError on failure."""
    path = args.get("path", "").strip().lstrip("/").removeprefix("./")
    paths = ["--", path] if path else []
    if name == "git_log":
        return git(repo_dir, "log", "--reverse", "--no-merges", "--format=%h %ad %s", "--date=short", "--abbrev=10",
                   commit, *paths) or "no commits"
    sha = revision(repo_dir, commit, args["commit"])
    if name == "git_show" and not path:
        return git(repo_dir, "show", "--stat=1000", "--format=commit %h, %ad%n%n%B", "--date=short", "--abbrev=10", sha)
    if name == "git_show":
        diff = git(repo_dir, "show", "--format=", "--no-color", sha, "--", path)
        return page(diff.splitlines(), args["start_line"]) if diff else f"commit did not change {path}"
    if name == "read_file":
        lines = git(repo_dir, "show", f"{sha}:{path}").splitlines()
        return page([f"{i:5}  {line}" for i, line in enumerate(lines, 1)], args["start_line"])
    if name == "list_files":
        return git(repo_dir, "ls-tree", "-r", "--name-only", sha, *paths) or "no files"
    if name == "grep":
        try:
            return git(repo_dir, "grep", "-n", "-I", "-E", "-e", args["pattern"], sha, *paths).replace(f"{sha}:", "")
        except subprocess.CalledProcessError as e:
            if e.returncode == 1:
                return "no matches"
            raise
    raise ValueError(f"unknown tool '{name}'")


def first_message(project, smells, commit, prompt):
    parts = [f'<smells project="{project}">']
    for i, s in enumerate(smells, 1):
        d = s["designite"]
        parts += [f'<smell id="{i}">',
                  f"Smell: {d['Smell']}",
                  f"Component: {d['Namespace']}",
                  f"Designite's finding: {d['Description']}",
                  f"Participating classes: {d['Participating classes']}",
                  "Files: " + ", ".join(s["files"]),
                  "</smell>"]
    parts.append("</smells>")
    if prompt == "exact":
        names = dict.fromkeys(s["designite"]["Smell"] for s in smells)
        parts += ["<definitions>", UNIT, "# Architectural smells",
                  *(f"## {name}\n{definition(name)}" for name in names), "</definitions>"]
    parts.append(f"The analyzed version is commit {commit[:10]}. Explain for each smell above how and when it emerged.")
    return "\n".join(parts)


def transient(e):
    """Whether an API error is worth retrying: a dropped connection, rate limiting, or an overloaded or failing API."""
    if isinstance(e, anthropic.APIStatusError):
        return e.status_code == 429 or e.status_code >= 500
    return isinstance(e, (anthropic.APIConnectionError, httpx.TransportError))


def next_message(client, system, tools, messages):
    """The model's next turn. The SDK does not retry a response that breaks off while streaming, so this retries
    transient errors itself, `RETRIES` times with growing waits; RuntimeError if they all fail.
    The API clears old tool results as `CLEAR_TOOL_RESULTS` says (beta, hence client.beta)."""
    for attempt in range(RETRIES + 1):
        try:
            with client.beta.messages.stream(
                model=MODEL,
                max_tokens=64000,
                betas=[CONTEXT_BETA],
                context_management={"edits": [CLEAR_TOOL_RESULTS]},
                system=[{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}],
                tools=tools,
                messages=messages,
                thinking={"type": "adaptive"},
                output_config={"effort": EFFORT},
                cache_control={"type": "ephemeral"},   # caches the growing conversation between steps
            ) as stream:
                return stream.get_final_message()
        except Exception as e:
            if not transient(e):
                raise
            if attempt == RETRIES:
                raise RuntimeError(f"API failed {RETRIES + 1} times, last: {type(e).__name__}: {e}") from e
            wait = 15 * 2 ** attempt
            print(f"    API error ({type(e).__name__}: {e}), retrying in {wait} s")
            time.sleep(wait)


def explore(client, text, system, tools, run, submit, nudge, max_steps=MAX_STEPS, on_step=None, on_submit=None):
    """Runs one agent session: `run(name, input)` executes a tool call and returns its result. It ends when the model
    calls the tool `submit`; `nudge` asks for that if the model stops without it. `on_step(number, step)` is called
    after each step, e.g. to show progress. `on_submit(input, steps, usage, context)` can continue the session after a
    `submit` call: it returns the answer to the call, or None to end the session.
    Returns (the input of the `submit` call, the steps taken, the summed token usage, the context record: from which
    step the API cleared tool results and the most it cleared in one request, and from which step the model was asked
    to submit because the context or the steps were nearly used up; None/0 if that never happened)."""
    messages, steps, usage = [{"role": "user", "content": text}], [], Counter()
    context = {"cleared_from_step": None, "cleared_tool_uses": 0, "cleared_input_tokens": 0,
               "submit_requested_from_step": None}
    for _ in range(max_steps):
        message = next_message(client, system, tools, messages)
        usage.update({k: getattr(message.usage, k) or 0 for k in USAGE})
        # every request carries the whole conversation, so the API reports its clearing again in each response
        for edit in (message.context_management.applied_edits if message.context_management else []):
            context["cleared_from_step"] = context["cleared_from_step"] or len(steps) + 1
            context["cleared_tool_uses"] = max(context["cleared_tool_uses"], edit.cleared_tool_uses)
            context["cleared_input_tokens"] = max(context["cleared_input_tokens"], edit.cleared_input_tokens)
        ending = (len(steps) >= max_steps - SUBMIT_STEPS
                  or sum(getattr(message.usage, k) or 0 for k in USAGE if k != "output_tokens") > SUBMIT_AT)
        messages.append({"role": "assistant", "content": message.content})
        step = {"text": "\n".join(b.text for b in message.content if b.type == "text"), "calls": []}
        steps.append(step)
        calls = [b for b in message.content if b.type == "tool_use"]
        if ending:
            context["submit_requested_from_step"] = context["submit_requested_from_step"] or len(steps)
        if not calls:
            if message.stop_reason != "end_turn":
                raise RuntimeError(f"model stopped with '{message.stop_reason}'")
            messages.append({"role": "user", "content": nudge})
            continue
        results = []
        for call in calls:
            if call.name == submit:
                step["calls"].append({"tool": call.name})
                reply = on_submit(call.input, steps, dict(usage), context) if on_submit else None
                if reply is None or ending:
                    return call.input, steps, dict(usage), context
                results.append({"type": "tool_result", "tool_use_id": call.id, "content": reply})
                continue
            try:
                result, error = run(call.name, call.input), False
            except (ValueError, OSError) as e:
                result, error = f"Error: {e}", True
            except subprocess.CalledProcessError as e:
                result, error = f"Error: {e.stderr.strip() or 'git failed'}", True
            if len(result) > MAX_RESULT_CHARS:
                result = (result[:MAX_RESULT_CHARS] + f"\n... (output cut off after {MAX_RESULT_CHARS} characters; "
                          "narrow it down with a path or a more specific pattern)")
            step["calls"].append({"tool": call.name, "input": call.input, "result_chars": len(result), "error": error})
            results.append({"type": "tool_result", "tool_use_id": call.id, "content": result, "is_error": error})
        if ending:   # after the tool results, as the API requires
            results.append({"type": "text", "text": f"This session is close to its limit. Stop exploring and call "
                                                    f"{submit} now with what you have found."})
        messages.append({"role": "user", "content": results})
        if on_step:
            on_step(len(steps), step)
    raise RuntimeError(f"nothing submitted after {max_steps} steps")


def context_note(context):
    """What the context safeguards did in a session, for the progress output; empty if nothing."""
    notes = []
    if context["cleared_from_step"]:
        notes.append(f"tool results cleared from step {context['cleared_from_step']}")
    if context["submit_requested_from_step"]:
        notes.append(f"asked to submit at step {context['submit_requested_from_step']} (close to the limit)")
    return "".join(f", {n}" for n in notes)


def unknown_commits(answer, repo_dir, commit):
    """The commits the LLM cites for a smell that are not in the analyzed history."""
    unknown = []
    for cited in sorted({answer["emerged_in"], *(t["commit"] for t in answer["timeline"])} - {""}):
        try:
            revision(repo_dir, commit, cited)
        except ValueError:
            unknown.append(cited)
    return unknown


def markdown(repo, smells):
    lines = [f"# How the architectural smells of {repo} emerged", ""]
    for n, s in enumerate(smells, 1):
        d, a = s["designite"], s.get("answer")
        lines += [f"## {n}. {d['Smell']} in {d['Namespace']} ({d['Project']})", "",
                  f"**Designite:** {d['Description']}", "",
                  f"**Classes:** {d['Participating classes']}", ""]
        if not a:
            lines += [f"_No explanation: {s['error']}_", ""]
            continue
        lines += [f"**Emerged in:** {a['emerged_in'] or 'unknown'}", "",
                  f"**How:** {a['how']}", "", "**Timeline:**", ""]
        lines += [f"- `{t['commit']}`: {t['change']}" for t in a["timeline"]] or ["- none"]
        lines.append("")
        if s["unknown_commits"]:
            lines += [f"_Cites commits that are not in the analyzed history: {', '.join(s['unknown_commits'])}_", ""]
    return "\n".join(lines)


def finished(out, commit):
    """Whether `out` has the explanations of all smells at the analyzed commit."""
    file = out / "explanations.json"
    result = json.loads(file.read_text(encoding="utf-8")) if file.is_file() else {"commit": None}
    return result["commit"] == commit and not any("error" in s for s in result["smells"])


def main(selected, prompt):
    with open(ROOT / "data" / "subjects.csv", newline="") as f:
        subjects = {s["repo"]: s for s in csv.DictReader(f)}
    client, system = anthropic.Anthropic(), prompt_text("explain_smell.md", prompt)

    for repo in dict.fromkeys(selected) or [r for r in subjects if (DESIGNITE / r.replace("/", "_")).is_dir()]:
        print(repo)
        subject, name = subjects.get(repo), repo.replace("/", "_")
        repo_dir, out = ROOT / "repos" / name, OUT[prompt] / name
        if not subject:
            print("    not in data/subjects.csv, skipped")
            continue
        if finished(out, subject["commit"]):
            print("    finished, skipped")
            continue
        if not repo_dir.is_dir() or not (DESIGNITE / name).is_dir():
            print("    not in repos/ or no Designite results - run scripts/analyze.sh first, skipped")
            continue
        commit = git(repo_dir, "rev-parse", subject["commit"]).strip()
        declared = class_files(repo_dir, projects(repo_dir))
        (out / "prompts").mkdir(parents=True, exist_ok=True)

        # the smells of each project, with the files declaring their participating classes
        groups = {}
        for d in sorted(designite(name), key=lambda d: (d["Project"], d["Namespace"], d["Smell"])):
            files = smell_files(declared, d)
            if not files:
                print(f"    {d['Smell']} in {d['Namespace']}: no files found for its classes, skipped")
                continue
            groups.setdefault(d["Project"], []).append({"designite": d, "files": files})

        all_smells, sessions = [], []
        for project, smells in groups.items():
            all_smells += smells
            text = first_message(project, smells, commit, prompt)
            prompt_file = out / "prompts" / (re.sub(r"[^\w.-]", "_", project) + ".md")
            prompt_file.write_text(text + "\n", encoding="utf-8")
            label = f"    {project}: {len(smells)} smells"
            try:
                submitted, steps, usage, context = explore(
                    client, text, system, TOOLS, lambda tool_name, args: run_tool(repo_dir, commit, tool_name, args),
                    "submit_explanations", "Submit your explanations of all smells with submit_explanations.")
            except (anthropic.APIError, RuntimeError) as e:
                print(f"{label}: LLM failed: {e}")
                for s in smells:
                    s["error"] = str(e)
                continue
            by_id = {a["smell_id"]: a for a in submitted["explanations"]}
            for i, s in enumerate(smells, 1):
                if i in by_id:
                    s.update(answer=by_id[i], unknown_commits=unknown_commits(by_id[i], repo_dir, commit))
                else:
                    s["error"] = "the LLM gave no explanation for this smell"
            sessions.append({"project": project, "prompt": prompt_file.relative_to(out).as_posix(),
                             "steps": steps, "usage": usage, "context": context})
            answered = [s for s in smells if "answer" in s]
            print(f"{label}: {len(answered)}/{len(smells)} explained, "
                  f"{sum(bool(s['unknown_commits']) for s in answered)} citing unknown commits, {len(steps)} steps, "
                  f"{sum(len(st['calls']) for st in steps)} tool calls{context_note(context)}")

        (out / "explanations.json").write_text(json.dumps(
            {"repo": repo, "commit": subject["commit"], "model": MODEL, "effort": EFFORT, "prompt": prompt,
             "smells": all_smells, "sessions": sessions}, indent=2), encoding="utf-8")
        (out / "explanations.md").write_text(markdown(repo, all_smells), encoding="utf-8")
        print(f"    -> {out.relative_to(ROOT).as_posix()}/")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("repos", nargs="*",
                        help="owner/repo as in data/subjects.csv (default: all with Designite results)")
    parser.add_argument("--prompt", choices=OUT, default="exact",
                        help="give the agent Designite's exact smell definitions or none (default: exact)")
    args = parser.parse_args()
    main(args.repos, args.prompt)
