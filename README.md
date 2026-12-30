# Architectural smell study

Selects new open-source C# projects from GitHub, clones a fixed version of each, and
studies their architectural smells in three steps:

- **RQ1, detection:** detects the smells with Designite and with an LLM, and compares the two.
- **RQ2, emergence:** an LLM agent explains when (in which commit) and how each smell
  Designite found emerged, and Designite checks the commit.
- **RQ3, refactoring:** an LLM agent refactors the code to remove the smells, and the build,
  the tests and Designite check the result.

## Structure

| Script | Does | Output |
|---|---|---|
| `screen.sh` | searches GitHub and measures candidates | `data/screened.tsv` |
| `analyze.sh` | clones the repos and runs Designite on them | `repos/`, `data/subjects.csv`, `output/designite/` |
| `llm_analyze.py` | RQ1: asks the LLM for the smells | `output/llm/` |
| `compare.py` | RQ1: compares them with Designite's | `output/comparison/` |
| `explain.py` | RQ2: explains how each smell emerged | `output/explanations/` |
| `verify.py` | RQ2: checks the emergence commits with Designite | `output/verification/` |
| `refactor.py` | RQ3: refactors the smells and checks the result | `output/refactoring/`, `output/refactoring_feedback/` |
| `plot.py` | draws the results of RQ1-RQ3 | `.png` files next to the results |

The scripts are in `scripts/`; the text at the top of each describes its options,
output files and columns. The prompts are in `prompts/`. `testbed/` is for a repo
with known answers (see [RQ2](#rq2-emergence)). `repos/` and `tools/` are not committed.

## Requirements

- Git, Git LFS, GitHub CLI (`gh auth login` once), .NET SDK 9.0.200 or later
- Python 3 and `pip install -r requirements.txt`
- An Anthropic API key: copy `.env-example` to `.env` and fill in `ANTHROPIC_API_KEY`
- Designite in `tools/designite/DesigniteConsole.dll`. It runs only on Windows, so
  `analyze.sh`, `verify.py` and `refactor.py` do too. Run the `.sh` scripts in Git
  Bash, not in WSL, which does not see the Windows `dotnet`.

## Usage

```bash
bash scripts/screen.sh             # settings (date, size, limit) at the top of the script
bash scripts/analyze.sh
python scripts/llm_analyze.py      # RQ1
python scripts/compare.py
python scripts/explain.py          # RQ2; again with --prompt none
python scripts/verify.py
python scripts/refactor.py         # RQ3; again with --prompt none
python scripts/plot.py
python testbed/score.py
```

All except `screen.sh`, `compare.py`, `plot.py` and `score.py` run on all repos, or only
on those given, e.g. `python scripts/refactor.py youke1686/FlyDisk`. LLM results that
exist for the analyzed commit are skipped; to run one again, e.g. after a prompt change,
delete its folder.

## Prompts compared

Each question compares how much the smell definitions in the prompt help the LLM:

| Definitions | The LLM gets | RQ1 | RQ2 | RQ3 |
|---|---|---|---|---|
| `exact` | Designite's rules and thresholds (`arch_smells.md`) | ✓ | ✓ | ✓ |
| `general` | definitions from the literature (`arch_smells_general.md`) | ✓ | – | – |
| `none` | only the names of the smells (`arch_smells_none.md`) | ✓ | ✓ | ✓ |

RQ1 runs each of them 0-shot, 1-shot, 2-shot and with the git history (12 variants), RQ3
without and with feedback. Results with `general` or `none` go to folders with that suffix,
e.g. `output/llm/1shot-general/` or `output/explanations_none/`.

- The exact rules were read from DesigniteConsole 5.3, whose documentation has only
  one-line definitions.
- With examples, `none` does not show what the LLM knows by itself: their answers
  contain Designite's rules (e.g. "LCC = 3/6 = 0.5").
- In RQ2 and RQ3 the LLM starts from Designite's findings, which name and briefly
  explain each smell, also with `none`. Both prompts are in one file
  (`explain_smell.md`, `refactor_smell.md`, `refactor_feedback.md`): text in `<exact>` or
  `<none>` tags is only used for that prompt.

## Selecting the repos

`screen.sh` leaves out repos

- with more than 30,000 lines of C#, so that one LLM request stays under ~420k tokens
- with fewer than 3 namespaces, which have (almost) no architecture smells
- with fewer than 100 test methods, since RQ3 runs the tests to check a refactoring (the
  testbed is kept)
- with fewer than 10 commits that change C# files, since RQ2 looks for the commit in which
  each smell emerged
- that Designite cannot analyze: no `.sln` or `.slnx`, an old-style `.csproj`, or two
  projects of the same name

`analyze.sh` analyzes the latest tag of a repo (without tags, the latest commit) and
records the commit in `data/subjects.csv`, so a new clone always has the same version. To
analyze a newer one, delete the repo's row and its folder in `repos/`. For a `.slnx`, which
Designite cannot read, it generates a `.sln` with the same projects. If Designite fails or
skips projects, the repo gets no results and later steps skip it.

## RQ1: detection

The LLM gets the same code as Designite: the `.cs` files MSBuild compiles for the C#
projects of the solution. Every variant of every repo is an independent request without
tools, sent in a batch at half the price.

- **1-shot, 2-shot:** the LLM first sees worked examples from `prompts/examples/` with
  their correct answers, checked with a re-implementation of Designite's rules. Example 1
  covers every smell except Dense Structure; example 2 adds overlapping cycles, a test
  project and near misses.
- **history:** the prompt also has a summary of the git history: how often each component
  and file changed, and which components changed together.

`compare.py` takes Designite as the reference and scores each variant with precision,
recall and F1 per smell, for all smells and as macro F1, on the repos that all variants
have results for. An LLM instance matches a Designite instance if it is the same smell and

| Smell | Also needed |
|---|---|
| Cyclic Dependency | same project and same components in the cycle |
| Scattered Functionality | same project, namespace and called components, and a class in common |
| Dense Structure | nothing: there is at most one per solution |
| any other smell | same project and namespace |

Designite's smells in generated code, which the LLM does not get, are left out. This needs
the repos in `repos/`.

## RQ2: emergence

`explain.py` runs one agent session per C# project. The agent gets Designite's smells with
their classes and files, and explores the git history itself with read-only tools (`git_log`,
`git_show`, `read_file`, `list_files`, `grep`) up to the analyzed commit. For each smell it
names the commit in which the smell last emerged, how, and a timeline.

`verify.py` runs Designite on that commit and its parent:

| At the LLM's commit | At its parent | Verdict |
|---|---|---|
| found | not found | `confirmed` |
| not found | not checked | `too_early` |
| found | found | `too_late` |
| found, but gone at a later commit | any | `too_early` |

The last row is for smells that were removed and came back: the LLM is asked for the commit
in which the smell came back, so an earlier one is too early. This only uses the commits
checked for either prompt, so a gap that none of them shows is not noticed.

A smell is the same at two commits if smell, project and namespace match, for Scattered
Functionality also the components. For Cyclic Dependency the components replace the
namespace, because Designite reports the same cycle in different ones.

**Testbed.** [rkacani/bookstore](https://github.com/rkacani/bookstore) is a small repo in
which each smell emerges in a known commit, for a known reason, and has a known fix.
`testbed/score.py` compares the LLM's answers in RQ2 and RQ3 with them. It is left out of RQ1
and all figures. See [testbed/README.md](testbed/README.md).

## RQ3: refactoring

`refactor.py` runs one agent session per repo, for all its smells at once, in a temporary git
worktree:

1. **Baseline:** Designite, the build and the tests run on the unchanged code. If Designite or
   the build fails, the repo is skipped. If a repo needs extra options to build, they are in
   `BUILD_OPTIONS`: so far only for dlna-screen-cast, to skip its check for a C++ DLL, as its
   own CI does. `TEST_OPTIONS` skips two of tinyua's 307 tests everywhere in RQ3, because
   they passed and failed on identical code.
2. **Session:** the agent gets Designite's smells and dependency graph. It can read and
   change the code, build it and run the tests, but not Designite.
3. **Build and tests:** its submission only counts as a version once it builds and all tests
   pass that passed before. Until then, the agent only learns what fails and submits again.
   After 3 failed submissions in a row the session ends.
4. **Designite** checks the first version. This is the result **without feedback**.
5. **Feedback:** the agent learns which smells Designite finds and can improve its code in up
   to 3 more versions, each again with step 3. The version with the fewest smells is the result
   **with feedback**.

Each smell is `fixed`, `not_fixed` or `renamed` (Designite finds it under another name, with at
least half of its classes from the old one; it counts as not fixed). If no version builds
and passes the tests, all smells are `broken_build` or `tests_fail`. A smell found only
afterwards is a `new_smell`.

Both results come from the same session, so they differ only by Designite's feedback. The
agent is judged by the tool that gives the feedback: fewer smells do not have to mean a better
design.
