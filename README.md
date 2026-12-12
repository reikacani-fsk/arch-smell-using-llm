# Architectural smell study

Selects new open-source C# projects from GitHub, clones a fixed version of each,
detects their architectural smells with Designite and with an LLM, and compares the two.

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
prompts/             system prompts: smell definitions (arch_smells.md, arch_smells_general.md), RQ2 (explain_smell.md), RQ3 (refactor_smell.md)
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

`analyze.sh` checks out each repo's latest tag; repos without tags stay on
their latest commit. Repos already in `repos/` are not cloned again.
`data/subjects.csv` records the tag and exact commit of every analyzed repo, so
the same versions can be re-created later. Without arguments it is rewritten
from scratch; with arguments only the rows of the given repos are replaced.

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
testbed is skipped. The model and effort are set at the top of the script. Before each request the
prompt's tokens are counted; a repo whose prompt plus the longest answer
(`MAX_TOKENS`) does not fit in the context window (`CONTEXT`) is skipped.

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

Repos with fewer than 10 such commits are skipped (`MIN_COMMITS` in
`llm_analyze.py`), since they have too little history. Results go to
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
python scripts/explain.py --dry-run zo1223/OpaiTV   # only write the first message of each session, no LLM calls
python scripts/explain.py zo1223/OpaiTV             # one agent session per project
```

For every smell Designite found, `explain.py` lets an LLM agent find out how
and when it emerged. It runs one session per C# project, covering all of that
project's smells. Designite reports Dense Structure for `<All projects
included>`, so that smell gets its own session. For each session:

1. Each smell's participating classes (from Designite) are matched by class
   name to the `.cs` files of that project that declare them.
2. The LLM gets Designite's smells (finding, participating classes and files)
   and the definitions of those smells from `prompts/arch_smells.md`, but no
   history. The system prompt is `prompts/explain_smell.md`.
3. The LLM explores the history itself with read-only tools: `git_log`,
   `git_show`, `read_file`, `list_files` and `grep`. They only reach the
   analyzed commit in `data/subjects.csv` and its ancestors. A tool result is
   cut off after 20,000 characters; files and diffs come in pages of 500
   lines. A session ends when the LLM calls `submit_explanations`, and fails
   after 60 steps.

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
   back in, as `verify.py` checks), how it built up (a timeline of commits) and
   why it is a problem.
5. Every commit the LLM cites is checked: `grounded` is false if it cites a
   commit that is not in the analyzed history. Commits that did not change the
   smell's files are allowed (a smell can emerge through other files) and are
   listed in `other_commits`. A smell the LLM did not answer is recorded as an
   error.

Results go to `output/explanations/<owner>_<repo>/`: `explanations.json` (per
smell: finding, files, commits that changed them, answer and grounding check;
per session: every step with its text and tool calls, token usage, and
`context`),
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

`verify.py` checks the commit in which the LLM says each smell last emerged:
the oldest commit of the unbroken run, back from the analyzed commit, in which
Designite finds the smell (an earlier appearance that was fixed does not count).
For each smell it runs Designite on the analyzed commit and goes back through the
commits that change C# code, down to the LLM's commit and then its parent. It
stops at the first commit without the smell, so older commits are never analyzed.
Example with commits c1 ... c8 (c8 analyzed):

| LLM says | Designite finds the smell at | verdict     | analyzed           |
|----------|------------------------------|-------------|--------------------|
| c5       | c5 ... c8, not at c4         | `confirmed` | c8, c7, c6, c5, c4 |
| c3       | c7, c8, not at c6            | `too_early` | c8, c7, c6         |
| c6       | c3 ... c8                    | `too_late`  | c8, c7, c6, c5     |

A smell counts as the same if smell, project and namespace match (for Cyclic
Dependency and Scattered Functionality also the components Designite lists);
classes and descriptions are not compared, since they change as the code grows.

Designite runs in a temporary git worktree, so `repos/` stays at the analyzed
commit. Its results are cached per commit, in
`output/verification/<owner>_<repo>/designite/<commit>/`, and shared by all
smells. Commits Designite fails on are skipped, except the LLM's commit and its
parent. The result is `output/verification/<owner>_<repo>/verification.csv`, one
row per smell:

| column           | meaning                                                                                                   |
|------------------|-----------------------------------------------------------------------------------------------------------|
| `description`    | Designite's description at the analyzed commit (for Cyclic Dependency and Scattered Functionality its components tell apart the smells of one namespace) |
| `llm_commit`     | commit the LLM says the smell emerged in                                                                  |
| `present_at`     | smell found at `llm_commit`: `yes`, `no`, or empty if not analyzed (the walk stopped at a later commit)   |
| `present_before` | smell found at its parent: `yes`, `no`, `no parent`, or empty if not analyzed                             |
| `verdict`        | `confirmed`, `too_early`, `too_late`, `not_reproduced` (Designite does not find the smell at the analyzed commit in this run), `unverifiable` (Designite failed on `llm_commit` or its parent) or `no_commit` (no answer, or a commit outside the analyzed history) |
| `actual_commit`  | commit the smell last emerged in, if known: `llm_commit` when `confirmed`, the oldest commit of the unbroken run when `too_early`; empty otherwise |

## Refactoring the smells (RQ3)

```bash
python scripts/refactor.py --dry-run zo1223/OpaiTV          # only write the first message of the session, no LLM calls
python scripts/refactor.py zo1223/OpaiTV                    # Windows, like verify.py: one agent session for all smells
python scripts/refactor.py --with-explanation zo1223/OpaiTV # the same, with how each smell emerged (RQ2)
```

`refactor.py` lets an LLM agent refactor the code to remove all smells
Designite found in a repo, in one session, and then checks the result once:

1. The agent works in a temporary git worktree at the analyzed commit. It gets
   every smell (Designite's finding, participating classes and their files),
   the smells' definitions (from `prompts/arch_smells.md`), and Designite's
   namespace dependency graph at the analyzed commit (from the
   `Designite_*_NamespaceMetrics.csv` of `analyze.sh`: per namespace its
   afferent and efferent coupling counted in types and its instability, per
   dependency the types behind it, and the average degree). With
   `--with-explanation` it also gets the RQ2 explanation of how each smell
   emerged (`output/explanations/`), so the two variants show whether that
   context helps. The system prompt is `prompts/refactor_smell.md`: goals, what
   Designite counts as a component, a dependency and a class and how it detects
   each smell, method (find the causes, plan across the smells since they often
   share a cause, apply and build step by step, check), a catalog of
   refactorings and rules (keep behaviour and tests, remove dependencies
   instead of hiding them).
2. The agent reads and edits the code with `list_files`, `read_file`, `grep`,
   `edit_file`, `write_file` and `delete_file`, and can call `build` and, if the
   solution has a test project, `run_tests`. It cannot run Designite. It ends
   with `submit_refactoring`: a summary, and for every smell the refactorings
   applied (from the catalog), the steps and a rationale. Each step is printed
   while it runs. A session fails after 200 steps, and stays within the
   context window as in RQ2 (the three layers above). A model turn that fails
   because the connection drops or the API is overloaded is retried 5 times
   (after 15 s, 30 s, ... 240 s).
3. Its changes are committed in the worktree, saved as a patch, and checked:

| # | column          | check                                                                                     |
|---|-----------------|-------------------------------------------------------------------------------------------|
| 1 | `builds`        | `dotnet build` of the solution succeeds (one value for the whole refactoring)              |
| 2 | `tests_pass`    | `dotnet test` succeeds; `no_tests` if the solution has no test project, `failing_before` if the tests already fail at the analyzed commit |
| 3 | `smell_removed` | per smell: Designite no longer finds it (the same smell as in `verify.py`), and does not find it again under other names either (`renamed`, see below) |
| 4 | new smells      | each smell Designite finds after the refactoring, neither at the analyzed commit nor as an old smell under other names, gets its own row, with verdict `new_smell` |

Renaming or moving a component changes how `verify.py` identifies its smells
(by namespace, and for Cyclic Dependency and Scattered Functionality by the
components Designite names), so an unchanged smell would count as fixed plus a
new smell. A smell Designite finds after the refactoring but not at the
analyzed commit is therefore an old smell found again if it is the same smell
in the same project and at least half of its participating classes, compared by
simple name, are the old smell's. A smell between components (Cyclic
Dependency, Unstable Dependency, Scattered Functionality) must also be in the
same namespace; a component's own smell (God Component, Feature Concentration,
Ambiguous Interface) may move with its classes, e.g. to the namespaces the
component was split into. Each such smell belongs to the old smell it shares
most classes with, and is listed in that smell's `found_as` column instead of
as a new smell. An old smell found only under other names gets
`smell_removed` = `renamed` and the verdict `renamed`, which counts as not
fixed. `verify.py` (RQ2) keeps its own matching.

Repos that do not build or that Designite fails on at the analyzed commit are
skipped. Smells Designite does not find at the analyzed commit in this run are
not given to the LLM (`not_reproduced`). For the other smells the `verdict` is
the first failed check: `broken_build`, `tests_fail`, `unverifiable` (Designite
failed on the refactored code), `not_fixed`, `renamed`, otherwise `fixed`; `no_answer` if
the session failed or the LLM did not answer the smell. Since all smells are
refactored together, a broken build or failing tests count for every smell,
and a new smell cannot be traced to the refactoring of one smell.

Results go to `output/refactoring/<variant>/<owner>_<repo>/` (variant `code`, or
`explanation`): `refactoring.csv` (one row per smell and per new smell: `id`,
smell, project, namespace, description, `refactoring_type`, the checks,
`found_as` and `verdict`), `refactorings.json` (the summary; the refactored
commit, which names its folder in `designite/`; per smell its finding, answer,
checks and the smells it was found again as; the new smells; every step of the
session and token usage),
`refactorings.md` (readable), `refactoring.patch` (the code changes),
`prompt.md` (the first message) and `designite/` (Designite's results per
commit, cached).

For the testbed, `testbed/ground_truth.json` records for each smell the
refactorings that remove it and the intended fix. `testbed/score.py` compares
them with the LLM's refactorings in `output/testbed/refactoring_score.csv`.
