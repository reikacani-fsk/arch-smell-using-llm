"""Draws how well the LLM detects architectural smells compared with Designite (RQ1), from the scores of compare.py,
and how often Designite confirms the commits in which the LLM says they emerged (RQ2), from the results of verify.py.
All figures sum all repos except the testbed.
  f1, f1_general F1 per smell type, for all smells together and as macro F1, one bar per variant (0shot, 1shot, ...,
                 history), with the exact definitions (f1) or the general ones (f1_general). Designite is the reference,
                 so a bar at the dashed line (F1 = 1) means the LLM found exactly Designite's smells. Under each smell
                 type, n is the number of instances Designite found; 0 marks an F1 of 0, n/a an undefined one (neither
                 tool found an instance).
  prompts        F1 of all smells together and macro F1, per variant one bar for the exact and one for the general
                 definitions (only if there are results for both)
  counts_<v>     one per variant: per smell type a Designite bar (D) and an LLM bar (L). The solid part of both is the
                 same smells (found by both); the hatched part is the different smells, found only by that bar's tool
                 (on D what the LLM missed, on L what only the LLM reported). An LLM close to Designite has two bars
                 of the same height, almost all solid. All variants share the y-axis.
  verdicts       RQ2, only if there are results: per smell type one bar, split by the verdict of verify.py
Needs:   output/comparison/scores.csv (python scripts/compare.py) and pip install -r requirements.txt;
         for verdicts output/verification/<owner>_<repo>/verification.csv (python scripts/verify.py)
Usage:   python scripts/plot.py                  counts for every variant in scores.csv
         python scripts/plot.py --variant 1shot  counts only for the given variant
Output:  output/comparison/f1.png, f1_general.png, prompts.png and counts_<variant>.png (one per variant)
         output/verification/verdicts.png
"""
import argparse
import textwrap
from collections import Counter

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

from compare import ALL, MACRO, OUT, ROOT, SMELLS, TESTBED, read, variant_name, variant_parts

VERIFICATION = ROOT / "output" / "verification"

# colours: the first categorical slots of a colour-blind-safe palette, and recessive greys for text and axes
VARIANT_COLOURS = ["#257de0", "#f47230", "#00b894", "#f2a600", "#6a4ce2"]
SAME, DIFFERENT = "#257de0", "#f47230"
INK, SECONDARY, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
VERDICTS = {   # verdict of verify.py: label and bar style; all other verdicts count as "other"
    "confirmed": ("Confirmed", {"facecolor": SAME, "edgecolor": "white"}),
    "too_early": ("Too early", {"facecolor": DIFFERENT, "edgecolor": "white"}),
    "too_late": ("Too late", {"facecolor": "white", "edgecolor": DIFFERENT, "hatch": "///"}),
    "other": ("No commit or not checkable", {"facecolor": AXIS, "edgecolor": "white"}),
}


def style(ax, ylabel):
    """Light horizontal grid behind the bars, no box, grey axis and labels."""
    ax.set_axisbelow(True)
    ax.yaxis.grid(True, color=GRID, linewidth=0.8)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(AXIS)
    ax.tick_params(colors=SECONDARY, length=0)
    ax.set_ylabel(ylabel, color=SECONDARY)


def label(smell):
    return "\n".join(textwrap.wrap(smell, 12, break_long_words=False))


def save(fig, name, out=OUT):
    file = out / f"{name}.png"
    fig.savefig(file, dpi=200, bbox_inches="tight")
    plt.close(fig)
    print(f"    -> {file.relative_to(ROOT).as_posix()}")


def f1_chart(rows, variants, contexts, prompt):
    """Grouped bars: per smell type one bar per variant of `prompt`, F1 from 0 to 1. A context (0shot, ..., history)
    has the same colour in the charts of all prompts."""
    smells = SMELLS + [ALL, MACRO]
    colours = {variant_name(c, prompt): VARIANT_COLOURS[i % len(VARIANT_COLOURS)] for i, c in enumerate(contexts)}
    designite = {r["smell"]: r["designite"] for r in rows}   # the same for every variant: all have the same repos
    width = 0.8 / len(variants)
    fig, ax = plt.subplots(figsize=(1.3 * len(smells) + 1.5, 4.2))
    for k, v in enumerate(variants):
        by_smell = {r["smell"]: r for r in rows if r["variant"] == v}
        colour = colours[v]
        for i, s in enumerate(smells):
            x = i + (k - (len(variants) - 1) / 2) * width
            f1 = by_smell[s]["f1"]
            if not f1 or float(f1) == 0:   # no bar to see: n/a (undefined) or 0
                ax.text(x, 0.01, "0" if f1 else "n/a", rotation=0 if f1 else 90, ha="center", va="bottom",
                        fontsize=7, color=SECONDARY)
                continue
            f1 = float(f1)
            ax.bar(x, f1, width, color=colour, edgecolor="white", linewidth=1.5)
            if s in (ALL, MACRO):   # their values are written on the bars
                ax.text(x, f1 + 0.02, f"{f1:.2f}", ha="center", va="bottom", fontsize=7, color=INK)
    ax.axhline(1, color=SECONDARY, linestyle="--", linewidth=1)
    ax.text(len(smells) - 0.5, 1.01, "Designite", ha="right", va="bottom", fontsize=8, color=SECONDARY)
    ax.set_xticks(range(len(smells)), [label(s) + (f"\nn = {designite[s]}" if s != MACRO else "") for s in smells],
                  fontsize=8)
    ax.set_ylim(0, 1.12)
    style(ax, "F1 (agreement with Designite)")
    ax.legend(handles=[Patch(color=colours[v], label=variant_parts(v)[0]) for v in variants],
              frameon=False, fontsize=8, ncol=len(variants), loc="lower left", bbox_to_anchor=(0, 1.0))
    ax.set_title(f"How well each LLM variant finds Designite's smells, {prompt} definitions", color=INK, fontsize=11,
                 pad=28, loc="left")
    save(fig, "f1" if prompt == "exact" else f"f1_{prompt}")


def prompts_chart(rows, contexts, prompts):
    """Two panels, F1 of all smells and macro F1: per context one bar per prompt."""
    f1s = {(r["variant"], r["smell"]): r["f1"] for r in rows}
    width = 0.8 / len(prompts)
    fig, axes = plt.subplots(1, 2, figsize=(1.2 * len(contexts) * 2 + 1.5, 4.2), sharey=True)
    for ax, smell in zip(axes, (ALL, MACRO)):
        for k, prompt in enumerate(prompts):
            for i, c in enumerate(contexts):
                f1 = f1s.get((variant_name(c, prompt), smell))
                if not f1:   # no result for this variant, or undefined
                    continue
                x = i + (k - (len(prompts) - 1) / 2) * width
                ax.bar(x, float(f1), width, color=VARIANT_COLOURS[k], edgecolor="white", linewidth=1.5)
                ax.text(x, float(f1) + 0.02, f"{float(f1):.2f}", ha="center", va="bottom", fontsize=7, color=INK)
        ax.axhline(1, color=SECONDARY, linestyle="--", linewidth=1)
        ax.set_xticks(range(len(contexts)), contexts, fontsize=8)
        ax.set_ylim(0, 1.12)
        ax.set_title("F1, all smells" if smell == ALL else smell, color=INK, fontsize=9, loc="left")
        style(ax, "F1 (agreement with Designite)" if smell == ALL else "")
    axes[0].legend(handles=[Patch(color=VARIANT_COLOURS[k], label=f"{p} definitions") for k, p in enumerate(prompts)],
                   frameon=False, fontsize=8, ncol=len(prompts), loc="lower left", bbox_to_anchor=(0, 1.08))
    fig.suptitle("Exact vs general smell definitions", color=INK, fontsize=11, x=0.02, ha="left", y=1.06)
    save(fig, "prompts")


def counts_chart(rows, variant, ymax):
    """Per smell type a Designite bar and an LLM bar, each split into same smells (found by both) and different
    smells (found only by that tool: the LLM's misses on the D bar, what only the LLM reported on the L bar)."""
    by_smell = {r["smell"]: r for r in rows if r["variant"] == variant}
    fig, ax = plt.subplots(figsize=(1.3 * len(SMELLS) + 1.5, 4.2))
    for i, smell in enumerate(SMELLS):
        tp, fn, fp = (int(by_smell[smell][k]) for k in ("tp", "fn", "fp"))
        d, l = i - 0.2, i + 0.2
        ax.bar([d, l], [tp, tp], 0.38, color=SAME, edgecolor="white", linewidth=1.5)
        for x, n in ((d, fn), (l, fp)):   # D or L under the bar says whose smells the different part is
            if n:
                ax.bar(x, n, 0.38, bottom=tp, color="white", edgecolor=DIFFERENT, hatch="///", linewidth=1.5)
        for x, total, name in ((d, tp + fn, "D"), (l, tp + fp, "L")):
            ax.text(x, total + 0.08, str(total), ha="center", va="bottom", fontsize=8, color=INK)
            ax.text(x, -0.08, name, ha="center", va="top", fontsize=8, color=SECONDARY)
    ax.set_xticks(range(len(SMELLS)), [label(s) for s in SMELLS], fontsize=8)
    ax.tick_params(axis="x", pad=14)
    ax.set_ylim(0, ymax)
    style(ax, "Smell instances")
    ax.legend(handles=[Patch(color=SAME, label="Same smells"),
                       Patch(facecolor="white", edgecolor=DIFFERENT, hatch="///", label="Different smells")],
              frameon=False, fontsize=8, ncol=2, loc="lower left", bbox_to_anchor=(0, 1.0))
    ax.set_title(f"Smells found by Designite (D) and the LLM (L), {variant}", color=INK, fontsize=11, pad=28,
                 loc="left")
    save(fig, f"counts_{variant}")


def verdicts_chart(rows):
    """Per smell type one bar: its smells, split by Designite's verdict on the commit the LLM names (VERDICTS)."""
    counts = Counter((r["smell"], r["verdict"] if r["verdict"] in VERDICTS else "other") for r in rows)
    fig, ax = plt.subplots(figsize=(1.3 * len(SMELLS) + 1.5, 4.2))
    for i, smell in enumerate(SMELLS):
        total = 0
        for verdict, (_, bar) in VERDICTS.items():
            if n := counts[smell, verdict]:
                ax.bar(i, n, 0.5, bottom=total, linewidth=1.5, **bar)
                total += n
        ax.text(i, total + 0.08, str(total), ha="center", va="bottom", fontsize=8, color=INK)
    ax.set_xticks(range(len(SMELLS)), [label(s) for s in SMELLS], fontsize=8)
    ax.set_xlim(-0.5, len(SMELLS) - 0.5)   # also without a bar for the last smell type
    ax.yaxis.get_major_locator().set_params(integer=True)
    style(ax, "Smell instances")
    ax.legend(handles=[Patch(label=f"{name} ({sum(counts[s, verdict] for s in SMELLS)})", **bar)
                       for verdict, (name, bar) in VERDICTS.items()],
              frameon=False, fontsize=8, ncol=len(VERDICTS), loc="lower left", bbox_to_anchor=(0, 1.0))
    ax.set_title("Emergence commits named by the LLM, checked with Designite", color=INK, fontsize=11, pad=28,
                 loc="left")
    save(fig, "verdicts", VERIFICATION)


def main(variant):
    file = OUT / "scores.csv"
    if not file.is_file():
        raise SystemExit("No output/comparison/scores.csv - run python scripts/compare.py first.")
    rows = read(file)
    variants = list(dict.fromkeys(r["variant"] for r in rows))
    if variant is not None and variant not in variants:
        raise SystemExit(f"No scores for variant '{variant}'; there are: {', '.join(variants)}")
    ymax = max(int(r[k]) for r in rows if r["smell"] in SMELLS for k in ("designite", "llm")) + 1   # one for all
    contexts = list(dict.fromkeys(variant_parts(v)[0] for v in variants))
    prompts = list(dict.fromkeys(variant_parts(v)[1] for v in variants))
    for p in prompts:
        f1_chart(rows, [v for v in variants if variant_parts(v)[1] == p], contexts, p)
    if len(prompts) > 1:
        prompts_chart(rows, contexts, prompts)
    for v in [variant] if variant else variants:
        counts_chart(rows, v, ymax)
    verified = [r for file in VERIFICATION.glob("*/verification.csv")
                if file.parent.name != TESTBED.replace("/", "_") for r in read(file)]
    if verified:
        verdicts_chart(verified)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--variant", help="draw the counts chart only for this variant (default: every variant)")
    main(parser.parse_args().variant)
