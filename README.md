# Architectural smell study

Selects new open-source C# projects from GitHub, clones a fixed version of each, and
studies their architectural smells in three steps:

- **RQ1, detection:** detects the smells with Designite and with an LLM, and compares the two.
- **RQ2, emergence:** an LLM agent explains when (in which commit) and how each smell
  Designite found emerged, and Designite checks the commit.
- **RQ3, refactoring:** an LLM agent refactors the code to remove the smells, and the build,
  the tests and Designite check the result.

## Structure

```
scripts/
  screen.sh          1. search GitHub and measure candidates    -> data/screened.tsv
  analyze.sh         2. clone the repos (.sln or .slnx) and      -> repos/, data/subjects.csv,
                        run Designite on them (all or chosen)       output/designite/
  llm_analyze.py     3. ask the LLM for the same smells          -> output/llm/
  compare.py         4. put both results side by side            -> output/comparison/
  explain.py         RQ2: explain how each smell emerged         -> output/explanations/
  verify.py          RQ2: check the emergence commits            -> output/verification/
  refactor.py        RQ3: refactor each smell and check it       -> output/refactoring/
prompts/             system prompts: smell definitions (arch_smells.md, arch_smells_general.md), RQ2 (explain_smell.md), RQ3 (refactor_smell.md, refactor_feedback.md)
data/                screening results and data/subjects.csv (repo, url, tag, commit)
repos/               cloned repos (not committed; re-create with step 2)
tools/               third-party tools, e.g. tools/designite/ (not committed)
output/              analysis results
```

## Requirements

- Git, Git LFS, GitHub CLI (`gh auth login` once), .NET SDK 9.0.200 or later
  (for `.slnx` files; steps 2 and 3)
- Designite runs only on Windows: run step 2 in Git Bash on Windows. Not in
  WSL: typing `bash` in a Windows command prompt may start WSL, which does not
  see the Windows `dotnet` (`dotnet: command not found`). Open the Git Bash
  window, or run `"C:\Program Files\Git\bin\bash.exe" scripts/analyze.sh`
- Steps 3-4: Python 3 and `pip install -r requirements.txt`
- Step 3: an Anthropic API key. Copy `.env-example` to `.env` and fill in
  `ANTHROPIC_API_KEY` (`.env` is not committed)

## Usage

Run from the project folder in Git Bash on Windows:

```bash
bash scripts/screen.sh    # settings (date, size, limit) at the top of the script
bash scripts/analyze.sh   # needs tools/designite/DesigniteConsole.dll
```

`screen.sh` leaves out repos with more than 30,000 lines of C# (`MAX_LOC`), so
that one LLM request stays under ~420k tokens (Designite's free edition allows
50,000 lines), and repos with two projects of the same name, whose Designite
results would overwrite each other. It also leaves out repos without a `.sln` or
`.slnx`, with an old-style (non-SDK) `.csproj`, which Designite cannot load, or
with fewer than 3 namespaces (`MIN_NAMESPACES`), which have (almost) no
architecture smells. Besides the search results it always screens
`EXTRA_REPOS`, the RQ2 testbed.

`analyze.sh` runs on every repo in `data/screened.tsv` (solution type `sln` or
`slnx-only`). Designite cannot read `.slnx` files, so for a `slnx-only` repo it
first generates a `.sln` with the same C# projects next to the `.slnx`.
To run only some, pass their names as in the `repo` column:

```bash
bash scripts/analyze.sh kangarooking/Ta chenjie2010/BlueSolution
```

`data/subjects.csv` records the tag and exact commit of every analyzed repo.
`analyze.sh` checks out that commit, so a new clone always has the same version.
A repo that is not in the file yet is analyzed at its latest tag (without tags:
its latest commit) and added to it. To analyze a newer version, delete the repo's
row and its folder in `repos/`. Repos already in `repos/` are not cloned again.

Before Designite, each solution is restored with `dotnet restore`. Some repos
make Designite crash once restored; for those the restore output is removed and
Designite runs again without it (shown as `done (without restore)`).
A run counts as failed unless Designite finished, was not stopped by the free
edition's size limit and found classes; a failed repo gets no results folder,
so later steps skip it. A run also fails if Designite analyzed fewer projects
than the `.sln` lists (`.sln` entries missing from the repo only give a
warning). `verify.py` and `refactor.py` use the same check, and generate the
`.sln` of a `slnx-only` repo in their worktrees too (it is never committed).

## LLM analysis and comparison

```bash
python scripts/llm_analyze.py --all                        # all variants below, all repos with Designite results
python scripts/llm_analyze.py                              # 0-shot, all repos with Designite results
python scripts/llm_analyze.py --shots 1 zo1223/OpaiTV      # 1-shot, only the given repos
python scripts/llm_analyze.py --shots 2 zo1223/OpaiTV      # 2-shot: examples 1 and 2
python scripts/llm_analyze.py --history                    # 0-shot + git history, all repos with Designite results
python scripts/llm_analyze.py --history kangarooking/Ta    # 0-shot + git history, only the given repos
python scripts/llm_analyze.py --prompt general --shots 1   # any of the above with the general definitions
python scripts/compare.py
```

`llm_analyze.py` uses the repos already cloned in `repos/` by step 2. It gives
the LLM the same input as Designite: the `.cs` files MSBuild compiles (`dotnet
msbuild -getItem:Compile`, so `<Compile Remove>` and linked files count; for
multi-target projects those of the first framework) of the C# projects in the
`.sln` closest to the repo root. The system prompt (`prompts/arch_smells.md`)
defines the seven architecture smells Designite detects: Cyclic Dependency,
Unstable Dependency, Ambiguous Interface, God Component, Feature Concentration,
Scattered Functionality and Dense Structure. Its definitions are Designite's
own rules and default thresholds, read from DesigniteConsole 5.3 (its
documentation only gives one-line definitions): the whole solution is one
dependency graph, test projects included; a component is a namespace of one
project; a dependency is a type that names another type or calls its
constructor; instability is counted in types; records are ignored. The RQ2
testbed is skipped. The model and effort are set at the top of the script. For each request the
prompt's tokens are counted first; a repo whose prompt plus the longest answer
(`MAX_TOKENS`) does not fit in the context window (`CONTEXT`) is skipped.

Every variant of every repo is an independent request, so the variants cannot
influence each other. All requests of a run are sent as one batch (Message Batches
API), which costs half the price and is usually done within an hour, at most 24:

- Variants that already have a result for the commit in `data/subjects.csv` are
  skipped. To run one again, e.g. after a prompt change, delete its folder.
- Dropped connections are retried. If the script stops while it waits, run it again:
  it continues with the same batch (`output/llm/batch.json`) and pays nothing twice.
- A failed request is reported and does not affect the others. The next run sends it
  again.

`--shots N` (default 0) shows the LLM N worked examples before the repo. Each
example is one earlier exchange: its code as the user turn and its correct
answer as the reply. Examples are in `prompts/examples/<n>/`: one folder per
C# project with its `.cs` files, plus `answer.json` with the expected smells.
The answers follow Designite's rules; they were checked with a re-implementation
of those rules on Roslyn. Example 1 has four short projects:

| Project      | Smells                                                                                       |
|--------------|----------------------------------------------------------------------------------------------|
| `Shop.Core`  | Cyclic Dependency, Unstable Dependency, Feature Concentration (6 types in 3 groups)          |
| `Clinic.App` | Ambiguous Interface (5 types, 1 public method), Scattered Functionality (2 methods calling the same 2 components); the audit logging repeated in 3 namespaces is no smell for Designite |
| `Geometry`   | God Component (32 types)                                                                     |
| `Warehouse`  | none: every namespace depends on all below it, but the average degree of the solution is 3.3, not > 5 |

Example 2 is a small library system with three projects. It covers cases that
example 1 does not show:

| Project           | Smells                                                                                       |
|-------------------|----------------------------------------------------------------------------------------------|
| `Library.Desktop` | two overlapping Cyclic Dependencies (a 2-cycle and a 3-cycle), Unstable Dependency whose instabilities depend on the test project; no Feature Concentration in the 4 pages that do not use each other (not > 5 types) |
| `Library.Core`    | none: a cache implemented twice is no smell for Designite, and `Library.Core.Loans` has several concerns but its classes are connected; its records `Book`, `Member` and `Loan` are no types for Designite |
| `Library.Tests`   | God Component and Feature Concentration in a test project (32 types in 10 groups)            |

To allow more shots, add `prompts/examples/3/` with the same layout.

`--prompt general` replaces the exact rules with general definitions
(`prompts/arch_smells_general.md`), as found in the literature and Designite's
documentation: no thresholds, no counting rules and no exact meaning of a
dependency. Everything else is the same: the unit of analysis (a component is a
namespace of one project), what to report for each smell, the examples, the
history and the answer format. It can be combined with `--shots` and
`--history`, and shows how much the exact rules matter, and whether examples
that follow them make up for general definitions.

`--history` adds a summary of the repo's git history to the prompt, after the
code (built by `scripts/history.py`). It is a separate context variant that is
compared with the 0-shot code-only baseline, so it cannot be combined with
`--shots`. Without repos it runs for all repos with Designite results, like the
other variants. The summary only uses commits up to the
analyzed commit in `data/subjects.csv`, and counts only commits (without merges)
that change the `.cs` files the LLM sees. Changes are grouped by component
(`project/namespace`, the unit Designite reports smells for):

- how many commits changed each component and each file (churn)
- which components changed in the same commits (co-change). Commits with more
  than 30 files, such as an initial import, are left out of this list.

Repos with only a few commits, or a single one, are included too. Results go to
`output/llm/history/<owner>_<repo>/`, with the summary the LLM got saved as
`history.md`.

The LLM answers in a fixed JSON format, which is saved as
`output/llm/<variant>/<owner>_<repo>/ArchSmells.csv`, where the variant is
`<N>shot` or `history`, with `-general` added for `--prompt general`. That file has the same
columns as Designite's `*_ArchSmells.csv`: smell, project, namespace,
description and participating classes. The model, prompt, number of shots,
token usage and raw answer are saved in `response.json` next to it.

`compare.py` reads Designite and every prompt variant (`0shot`, `1shot`, ...,
`history`, then `0shot-general`, ..., `history-general`). It compares only the repos that every variant has a result for, so
all variants are scored on the same repos, and leaves out the RQ2 testbed. It
writes:

- `output/comparison/counts.csv`: for each repo, project and smell, the number
  of instances found by Designite. For each variant it adds the number found by
  the LLM, the difference (llm - designite), and how many namespaces both
  flagged for that smell.
- `output/comparison/instances.csv`: every instance found by Designite or a
  variant, one row each, with a `tool` column (`designite`, `0shot`, `1shot`, ...)
- `output/comparison/scores.csv`: how well each variant agrees with Designite,
  per smell, for all smells together and as macro F1 (the mean F1 of the smells
  that have one), summed over the repos. Designite is the reference: `tp` are
  Designite's instances the LLM found, `fp` the LLM's instances Designite does
  not have, `fn` Designite's instances the LLM missed; `precision` =
  tp / (tp + fp), `recall` = tp / (tp + fn), and `f1` = 2 tp / (2 tp + fp + fn),
  their harmonic mean (0 if the LLM found none of Designite's instances, empty
  only if neither tool found one).

Designite instances in code the LLM did not get, such as code generated during
the build (`*.OpenApi.Generated` in `obj/`), are left out: an instance is kept
only if one of its participating classes is declared in the LLM's `.cs` files.
This needs the repos in `repos/`. Designite's project names lose the framework
it appends to multi-target projects (`VietQR.Core(net6.0)` -> `VietQR.Core`),
so they match the `.sln` names the LLM uses.

An LLM instance and a Designite instance count as the same smell (each matched
at most once, so a smell reported twice counts once as found and once as a
false positive) when they are the same smell and:

| Smell | Also needed |
|---|---|
| Cyclic Dependency | same project and the same components in the cycle (the LLM's: those named in its description, plus its namespace); the namespace it is reported in does not matter, as either tool may report a cycle in any of its components |
| Scattered Functionality | same project and namespace (that of the calling methods), the same called components (those named in the LLM's description, except its namespace), and at least one participating class in common |
| Dense Structure | nothing: Designite reports at most one per solution |
| any other smell | same project and namespace |

```bash
python scripts/plot.py                   # after compare.py: counts charts for every variant
python scripts/plot.py --variant 1shot   # the counts chart only for the given variant
```

`plot.py` draws these figures from `scores.csv`, each summed over all repos, as
`.png` in `output/comparison/`:

- `f1` (exact definitions) and `f1_general` (general definitions): F1 per smell
  type, for all smells and as macro F1, one bar per variant.
  Designite is the reference, so a bar at the dashed line (F1 = 1) means the
  LLM found exactly Designite's smells; under each smell type, `n` is the
  number Designite found.
  `0` marks an F1 of 0, `n/a` an undefined one (neither tool found the smell).
- `counts_<variant>`: one per variant in `scores.csv` (`0shot`, `1shot`,
  `2shot`, `history` and the same with `-general`, whichever have results), per smell type a Designite bar
  (D) and an LLM bar (L), with the same y-axis for all variants.
  Solid is the same smells (found by both), hatched the different smells, found
  only by that bar's tool (on D what the LLM missed, on L what only the LLM
  reported). An LLM close to Designite has two equal bars, almost all solid.
- `prompts`: F1 of all smells and macro F1, per variant one bar for the exact
  and one for the general definitions (only if both have results).

## Explaining how smells emerged (RQ2)

```bash
python scripts/explain.py                  # all repos with Designite results
python scripts/explain.py zo1223/OpaiTV    # only the given repos
```

Finished repos are skipped, those with a failed session run again. To run a finished repo
again, e.g. after a prompt change, delete its folder in `output/explanations/`.

For every smell Designite found, `explain.py` lets an LLM agent find out how
and when it emerged. It runs one session per C# project, covering all of that
project's smells. Designite reports Dense Structure for `<All projects
included>`, so that smell gets its own session. For each session:

1. Each smell's participating classes (from Designite) are matched by class
   name to the `.cs` files that declare them, in the smell's project or, if
   they are not there, in the other projects.
2. The LLM gets Designite's smells (finding, participating classes and files)
   and the definitions of those smells from `prompts/arch_smells.md`, but no
   history. The system prompt is `prompts/explain_smell.md`.
3. The LLM explores the history itself with read-only tools: `git_log`,
   `git_show`, `read_file`, `list_files` and `grep`. They only reach the
   analyzed commit in `data/subjects.csv` and its ancestors. A tool result is
   cut off after 20,000 characters; files and diffs come in pages of 500
   lines. A session ends when the LLM calls `submit_explanations`, and fails
   after 200 steps; in the last 10 the LLM is asked to submit right away.

   Three layers keep a session within the 1M-token context window (constants
   at the top of `explain.py`; `refactor.py` uses the same loop):

   | Layer | What happens |
   |---|---|
   | 1. `MAX_RESULT_CHARS` | each tool result is cut off after 20,000 characters, with a hint to narrow the call |
   | 2. `CLEAR_TOOL_RESULTS` | above 400k input tokens the API removes the oldest tool results (server-side context editing, beta `context-management-2025-06-27`); the latest 10 stay, and the LLM keeps its own text and tool calls. The system prompt tells it to note what it needs |
   | 3. `SUBMIT_AT` | above 800k input tokens the LLM is asked to submit right away |

   What layers 2 and 3 did is recorded per session under `context`
   (`cleared_from_step`, the most `cleared_tool_uses` and
   `cleared_input_tokens` in one request, `submit_requested_from_step`) and
   printed after the session.
4. For each smell the LLM answers with the commit the smell last emerged in
   (the oldest commit of the unbroken run back from the analyzed commit in which
   the smell is present: if it was removed and came back, the commit it came
   back in), how it emerged (the change that caused it,
   in one or two sentences) and a timeline of the commits that built it up.
5. Cited commits that are not in the analyzed history (invented ones) are
   listed in `unknown_commits`. A smell the LLM did not answer is recorded as
   an error.

Results go to `output/explanations/<owner>_<repo>/`: `explanations.json` (per
smell: finding, files, answer and `unknown_commits`; per session: every step
with its text and tool calls, token usage, and `context`),
`explanations.md` (readable, e.g. for developers to rate) and
`prompts/<project>.md` (the first message of each session).

### Testbed with known answers

[rkacani/bookstore](https://github.com/rkacani/bookstore) is a small C# repo in
which each smell emerges in a known commit for a known reason. It includes a
smell that is removed and comes back, and smells that emerge through files
Designite does not list. It goes through the pipeline like any other repo (it
is in `data/screened.tsv`). `testbed/ground_truth.json` records the answers, and
`testbed/score.py` compares the LLM's explanations with them. See
[testbed/README.md](testbed/README.md).

### Checking the emergence commits with Designite

```bash
python scripts/verify.py                  # all repos with explanations (on Windows, like analyze.sh)
python scripts/verify.py zo1223/OpaiTV    # only the given repos
```

`verify.py` checks the commit in which the LLM says each smell emerged:
Designite must find the smell at that commit and not at its parent. So it runs
at most twice per smell:

| At the LLM's commit | At its parent | verdict     |
|---------------------|---------------|-------------|
| found               | not found     | `confirmed` |
| not found           | not checked   | `too_early` |
| found               | found         | `too_late`  |

If a smell was removed and came back, the commit of its earlier appearance is
confirmed as well, although the LLM is asked for the last one. Only the testbed
tells them apart (`first_emergence`).

A smell counts as the same if smell, project and namespace match. For Scattered
Functionality the components Designite lists must match too. For Cyclic
Dependency they replace the namespace, because Designite reports the same cycle
in different components at different commits. Classes and descriptions are not
compared, since they change as the code grows.

Designite runs in a temporary git worktree, so `repos/` stays at the analyzed
commit. Its results are cached per commit, in
`output/verification/<owner>_<repo>/designite/<commit>/`, and shared by all
smells. The result is `output/verification/<owner>_<repo>/verification.csv`, one
row per smell:

| column           | meaning                                                                      |
|------------------|------------------------------------------------------------------------------|
| `description`    | Designite's description at the analyzed commit (for Cyclic Dependency and Scattered Functionality its components tell apart the smells of one namespace) |
| `llm_commit`     | commit the LLM says the smell emerged in                                     |
| `present_at`     | smell found at `llm_commit`: `yes`, `no`, or empty if not checked            |
| `present_before` | smell found at its parent: `yes`, `no`, `no parent`, or empty if not checked |
| `verdict`        | as above, or `unverifiable` (Designite failed on one of the two) or `no_commit` (no answer, or a commit outside the analyzed history) |

`python scripts/plot.py` then also draws `output/verification/verdicts.png`: per
smell type one bar, split into `confirmed`, `too_early`, `too_late` and all
other verdicts (no commit or not checkable), summed over all repos except the
testbed.

## Refactoring the smells (RQ3)

```bash
python scripts/refactor.py                      # all repos with Designite results (on Windows, like analyze.sh)
python scripts/refactor.py youke1686/FlyDisk    # only the given repos
```

`refactor.py` lets an LLM agent remove all smells of a repo in one session and
checks the result, in a temporary git worktree at the analyzed commit. 4 repos run at the
same time (`PARALLEL`), but Designite only one at a time. Finished repos are skipped (both
output folders have a `done` file for the analyzed commit); delete the two folders to run
a repo again. For each repo:

1. **Baseline.** Designite, `dotnet build` and `dotnet test` run on the unchanged
   code. A repo on which Designite or the build fails is skipped. Only the C#
   projects are built: `dotnet` cannot build others, such as the C++ project in
   CPURacer's solution.
2. **Session.** The agent gets every smell (Designite's finding, participating
   classes and their files) and Designite's namespace dependency graph (per
   namespace Ca, Ce and I, per dependency the types behind it). The system
   prompt, `prompts/refactor_smell.md`, has goals, method, a catalog of
   refactorings and rules; Designite's detection rules are inserted from
   `prompts/arch_smells.md`. The agent can list, read, search, edit, create,
   move and delete files, `build`, and `run_tests` if there is a test project. It cannot
   run Designite. It submits a summary and, per smell, the refactorings applied,
   the steps and a rationale. The limits of RQ2 apply (200 steps, three context
   layers, retries).
3. **Checks.** The changes are committed in the worktree, saved as a patch and
   checked with `dotnet build`, `dotnet test` and Designite. The tests pass if no test
   fails that did not fail in step 1 (compared by class and method name, since tests can
   move to another namespace) and no fewer tests pass. This is the result **without
   feedback**.
4. **Feedback.** Only now does the agent learn what the checks found: all smells
   Designite finds in its code, each with the id of the smell it was before, or
   `new` (or why the build or the tests fail). It is asked to improve its code
   (`prompts/refactor_feedback.md`) and submits again, which is checked as in step 3.
   This ends when no smell is left, when the agent changes nothing more, or after 5
   rounds (`ROUNDS`). Its best version, the one with the fewest smells that builds and
   passes the tests, is the result **with feedback**.

Both results come from the same session, so they differ only by the feedback. The
agent does not know about it in step 2. The result with feedback cannot have more
smells, since the best version counts, and the agent is judged by the tool that gives
the feedback: fewer smells do not have to mean a better design.

| column          | values                                                                                   |
|-----------------|------------------------------------------------------------------------------------------|
| `builds`        | `yes`, `no`                                                                              |
| `tests_pass`    | `yes`, `no`, `no_tests` (no test project), `failing_before` (no test passes in step 1, so they check nothing) |
| `smell_removed` | `yes`, `no`, `renamed`, or empty if Designite failed                                     |
| `verdict`       | the first that applies: `broken_build`, `tests_fail`, `unverifiable` (Designite failed), `not_fixed`, `renamed`, `fixed`; `no_answer` if the session failed; `new_smell` for a smell found only after the refactoring (not listed if the build or the tests fail) |

All smells are refactored together, so a broken build or failing tests count for
every smell of the repo, and a new smell cannot be traced to one refactoring.

**Renamed smells.** Moving or renaming classes does not remove a smell, but
Designite then reports it under another name. So a removed smell counts as
`renamed`, not as `fixed`, if Designite now finds the same type of smell in the
same project and at least half of that smell's classes (by simple name) are the
removed one's. Each smell is paired at most once, the best matches first, so the
numbers add up to Designite's: before = `fixed` + `renamed` + `not_fixed`, after =
`not_fixed` + `renamed` + `new_smell`. `found_as` is the namespace it is in now.

Results go to `output/refactoring/<owner>_<repo>/` (without feedback) and
`output/refactoring_feedback/<owner>_<repo>/` (with): `refactoring.csv` (one row per
smell and per new smell), `refactorings.json` (the LLM's answers, the verdicts and
the session with every step and token usage), `refactorings.md` (readable),
`refactoring.patch`, and only without feedback `prompt.md` (the first message) and
`designite/<commit>/` (Designite's results before and for each version). In
`refactorings.json`, `versions` has the number of smells, the number of passed tests and
the names of the failed ones for each version, and `tests_before` the same test results
before the refactoring.

`python scripts/plot.py` then also draws `refactoring.png` in both folders: per
smell type the smells before (B) and after (A) the refactoring, summed over all
repos except the testbed. Both bars start with the smells that are not fixed; on
top are the fixed ones (B) and the new ones (A). `renamed` smells count as not
fixed here (`refactoring.csv` tells them apart). "Refactoring failed" (any other
verdict) is only shown if it occurs.

For the testbed, `testbed/ground_truth.json` records for each smell the
refactorings that remove it and the intended fix. `testbed/score.py` compares
them with the LLM's refactorings in `output/testbed/refactoring_score.csv`
(with feedback `refactoring_feedback_score.csv`).
