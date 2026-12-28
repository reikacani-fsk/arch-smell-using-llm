"""Draws the results of RQ1-RQ3, compared between the prompts: with Designite's exact smell definitions, general ones
(only RQ1) or none. Each figure sums the repos that have results for all bars shown, without the testbed. The figures
are 24.7 cm wide, the text width of an A4 page in landscape, where their text has 8-11 pt.
Output:  output/comparison/f1.png                 RQ1: F1 per smell type and prompt, 0-shot (n/a: neither tool found one)
         output/comparison/contexts.png           RQ1: F1 with 0, 1 or 2 examples or git history
         output/comparison/detection.png          RQ1: smells reported by both, only by Designite or only by the LLM
         output/verification/verdicts.png         RQ2: does Designite confirm the commits named by the LLM?
         output/refactoring/refactoring.png       RQ3: smells fixed or not (renamed: not fixed), and new ones it created
Needs:   the results of compare.py (RQ1), verify.py (RQ2) and refactor.py (RQ3), those that exist
Usage:   python scripts/plot.py
"""
import textwrap
from collections import Counter

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.patheffects import withStroke

from compare import ALL, MACRO, ROOT, SMELLS, TESTBED, read, variant_name

OUTPUT = ROOT / "output"
WIDTH, PLOT = 9.7, 2.7   # inches: the text width of an A4 page in landscape, and the height of the plots
plt.rcParams["font.size"] = 9
HALO = [withStroke(linewidth=1.5, foreground="white")]   # keeps numbers readable on grid lines and hatching
INK, SECONDARY, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"   # text and axes
PROMPTS = {"none": ("No definitions", "#84b9f3"), "general": ("General definitions", "#257de0"),
           "exact": ("Exact definitions", "#0e3d7e")}   # from the least to the most information, light to dark
CONTEXTS = {"0shot": "0-shot", "1shot": "1-shot", "2shot": "2-shot", "history": "0-shot + history"}
LETTERS = {"N": "no definitions", "G": "general definitions", "N+": "N with feedback",
           "E": "exact definitions", "E+": "E with feedback"}

# the parts of a bar: label and style
GOOD, BAD = {"facecolor": "#257de0", "edgecolor": "white"}, {"facecolor": "#f47230", "edgecolor": "white"}
OTHER = {"facecolor": AXIS, "edgecolor": "white"}
LATE = {"facecolor": "white", "edgecolor": "#f47230", "hatch": "///"}
EARLIER = {"facecolor": "#fbd0b9", "edgecolor": "white"}
EXTRA = {"facecolor": "white", "edgecolor": SECONDARY, "hatch": "///"}   # on top: not one of Designite's smells
DETECTION = {"tp": ("Reported by both", GOOD), "fn": ("Reported only by Designite", BAD),
             "fp": ("Reported only by the LLM", EXTRA)}
VERDICTS = {"confirmed": ("Confirmed", GOOD), "too_early": ("Too early", BAD), "too_late": ("Too late", LATE),
            "earlier_appearance": ("Earlier appearance of the smell", EARLIER),
            "other": ("No commit or not checkable", OTHER)}
OUTCOMES = {"fixed": ("Fixed", GOOD), "not_fixed": ("Not fixed", BAD), "other": ("Refactoring failed", OTHER),
            "new_smell": ("New smell, created by the refactoring", EXTRA)}


def label(smell):
    return "\n".join(textwrap.wrap(smell, 12, break_long_words=False))


def figure(title, key, handles, widths, names, gap=0.0, heading=0.0, note=""):
    """A figure with the title, the key to the letters and the legend on top, `note` at the bottom, and one row of plots
    with the relative `widths`, `gap` apart. `names` is the space below the plots for the names of the groups, `heading`
    the space above them for headings. All sizes are in inches."""
    legend_top = 0.42 if key else 0.24
    top, bottom = legend_top + 0.33 + heading, names + (0.2 if note else 0)
    left, right, height = 0.55, WIDTH - 0.05, top + PLOT + bottom
    fig, axes = plt.subplots(1, len(widths), figsize=(WIDTH, height), width_ratios=widths, squeeze=False)
    fig.subplots_adjust(left=left / WIDTH, right=right / WIDTH, top=1 - top / height, bottom=bottom / height,
                        wspace=gap * len(widths) / (right - left - gap * (len(widths) - 1)))
    fig.text(0.05 / WIDTH, 1 - 0.03 / height, title, color=INK, fontsize=11, va="top")
    fig.text(0.05 / WIDTH, 1 - 0.26 / height, key, color=INK, va="top")
    fig.text(0.05 / WIDTH, 0.06 / height, note, color=SECONDARY)
    fig.legend(handles=handles, frameon=False, ncol=len(handles), loc="upper left", borderaxespad=0, columnspacing=1.5,
               bbox_to_anchor=(0, 1 - legend_top / height))
    return fig, axes[0]


def style(ax, groups, ylabel, ymax):
    """Group names below the bars, a light horizontal grid behind them, no box, grey axis."""
    ax.set_xticks(range(len(groups)), groups)
    ax.set_xlim(-0.5, len(groups) - 0.5)
    ax.set_ylim(0, ymax)
    ax.set_axisbelow(True)
    ax.yaxis.grid(True, color=GRID, linewidth=0.8)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color(AXIS)
    ax.tick_params(colors=SECONDARY, length=0)
    ax.set_ylabel(ylabel, color=SECONDARY)


def save(fig, file):
    fig.savefig(OUTPUT / file, dpi=300)
    plt.close(fig)
    print(f"    -> output/{file}")


def f1_bars(ax, groups, prompts, f1):
    """Per group one bar per prompt, with its value; `f1(group, prompt)` is "" if undefined and None without results."""
    width = 0.87 / len(prompts)
    for i, group in enumerate(groups):
        for k, prompt in enumerate(prompts):
            x, value = i + (k - (len(prompts) - 1) / 2) * width, f1(group, prompt)
            if value:
                ax.bar(x, float(value), width, color=PROMPTS[prompt][1], edgecolor="white", linewidth=1)
            ax.annotate(value or ("not run" if value is None else "n/a"), (x, float(value or 0)), (0, 2),
                        textcoords="offset points", ha="center", fontsize=8, path_effects=HALO,
                        color=INK if value else SECONDARY)


def legend(prompts):
    return [Patch(facecolor=PROMPTS[p][1], label=PROMPTS[p][0]) for p in prompts]


def f1_chart(f1s, sizes, repos):
    """RQ1: all smells, macro F1 and each smell type, 0-shot."""
    groups, prompts = [ALL, MACRO, *SMELLS], [p for p in PROMPTS if (variant_name("0shot", p), ALL) in f1s]
    fig, [ax] = figure(f"RQ1: agreement with Designite, 0-shot (repos: {repos})", "", legend(prompts), [1], 0.6,
                       note="n/a: neither tool reported this smell.   0.00 with n = 0: only the LLM reported it.")
    f1_bars(ax, groups, prompts, lambda smell, p: f1s[variant_name("0shot", p), smell])
    ax.axvline(1.5, color=AXIS, linewidth=1)
    style(ax, [label(s) + ("\n(mean)" if s == MACRO else f"\nn = {sizes[s]}") for s in groups],
          "F1 (agreement with Designite)", 1.08)
    save(fig, "comparison/f1.png")


def contexts_chart(f1s, repos):
    """RQ1: all smells and macro F1 per context."""
    prompts = [p for p in PROMPTS if any((variant_name(c, p), ALL) in f1s for c in CONTEXTS)]
    fig, axes = figure(f"RQ1: agreement with Designite, with examples or git history (repos: {repos})", "",
                       legend(prompts), [1, 1], 0.3, gap=0.45, heading=0.2)
    for ax, smell, heading in zip(axes, (ALL, MACRO), (ALL, "Macro F1 (mean of the smell types)")):
        f1_bars(ax, CONTEXTS, prompts, lambda c, p: f1s.get((variant_name(c, p), smell)))
        style(ax, CONTEXTS.values(), "F1 (agreement with Designite)" if smell == ALL else "", 1.08)
        ax.set_title(heading, color=INK, fontsize=9, loc="left")
    save(fig, "comparison/contexts.png")


def read_verdicts(file, folders, parts):
    """({letter: {(smell type, part): number}}, number of repos) from output/<folder>/<repo>/<file>, for the repos that
    all `folders` ({letter: folder}) with results have."""
    results = {letter: {f.parent.name: read(f) for f in (OUTPUT / folder).glob(f"*/{file}")
                        if f.parent.name != TESTBED.replace("/", "_")} for letter, folder in folders.items()}
    results = {letter: repos for letter, repos in results.items() if repos}
    shared = set.intersection(*map(set, results.values())) if results else set()
    if left_out := set().union(*results.values()) - shared:
        print(f"{file}: left out, no result for every prompt: {', '.join(sorted(left_out))}")
    part = {"renamed": "not_fixed", **{p: p for p in parts}}
    return {letter: Counter((smell, part.get(r["verdict"], "other")) for repo in shared for r in repos[repo]
                            for smell in (r["smell"], ALL)) for letter, repos in results.items()}, len(shared)


def parts_chart(title, counts, repos, parts, file):
    """RQ1-RQ3: for all smells and per smell type one bar per prompt, split into `parts`. n is Designite's number of
    smells; the EXTRA part on top is not one of them."""
    if not repos:
        return
    fig, axes = figure(f"{title} (repos: {repos})", ", ".join(f"{letter} = {LETTERS[letter]}" for letter in counts),
                       [Patch(label=text, **bar) for part, (text, bar) in parts.items()
                        if part != "other" or any(c[ALL, part] for c in counts.values())],
                       [1.25, len(SMELLS)], 0.72, gap=0.4, heading=0.2)
    width = 0.84 / len(counts)
    for ax, smells, heading in zip(axes, ([ALL], SMELLS), ("", "Per smell type (axis with its own scale)")):
        ymax = 1.05 * max(sum(c[s, p] for p in parts) for c in counts.values() for s in smells) or 1
        for i, smell in enumerate(smells):
            for k, (letter, count) in enumerate(counts.items()):
                x, bottom = i + (k - (len(counts) - 1) / 2) * width, 0
                for part, (_, bar) in parts.items():
                    if n := count[smell, part]:
                        # narrower if hatched: its outline is visible, the white one of the others is not
                        ax.bar(x, n, width * (0.86 if "hatch" in bar else 0.94), bottom=bottom, linewidth=1, **bar)
                        if n > 0.045 * ymax:   # else too low for its number
                            ax.text(x, bottom + n / 2, n, ha="center", va="center_baseline", fontsize=8,
                                    color="white" if bar is GOOD else INK, path_effects=HALO if "hatch" in bar else None)
                        bottom += n
                ax.annotate(letter, (x, 0), (0, -3), textcoords="offset points", ha="center", va="top", fontsize=8,
                            color=SECONDARY)
        count = next(iter(counts.values()))
        style(ax, [f"{label(s)}\nn = {sum(count[s, p] for p in parts if parts[p][1] is not EXTRA)}" for s in smells],
              "Smell instances" if smells == [ALL] else "", ymax)
        ax.set_title(heading, color=INK, fontsize=9, loc="left")
        ax.yaxis.get_major_locator().set_params(integer=True)
        ax.tick_params(axis="x", pad=14)   # room for the letters
    save(fig, file)


def main():
    file = OUTPUT / "comparison" / "scores.csv"
    if file.is_file():
        rows = read(file)
        repos, f1s = int(rows[0]["repos"]), {(r["variant"], r["smell"]): r["f1"] for r in rows}
        f1_chart(f1s, {r["smell"]: r["designite"] for r in rows}, repos)
        contexts_chart(f1s, repos)
        variants = {"N": "0shot-none", "G": "0shot-general", "E": "0shot"}
        counts = {letter: Counter({(r["smell"], p): int(r[p]) for r in rows if r["variant"] == v and r["smell"] != MACRO
                                   for p in DETECTION}) for letter, v in variants.items() if (v, ALL) in f1s}
        parts_chart("RQ1: smells detected by the LLM, 0-shot", counts, repos, DETECTION, "comparison/detection.png")
    folders = {"N": "verification_none", "E": "verification"}
    parts_chart("RQ2: emergence commits named by the LLM, checked with Designite",
                *read_verdicts("verification.csv", folders, VERDICTS), VERDICTS, "verification/verdicts.png")
    folders = {"N": "refactoring_none", "N+": "refactoring_none_feedback", "E": "refactoring",
               "E+": "refactoring_feedback"}
    parts_chart("RQ3: outcome of the LLM's refactoring, checked with Designite",
                *read_verdicts("refactoring.csv", folders, OUTCOMES), OUTCOMES, "refactoring/refactoring.png")


if __name__ == "__main__":
    main()
