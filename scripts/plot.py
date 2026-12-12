"""Draws how well the LLM detects architectural smells compared with Designite (RQ1), from the scores of compare.py.
Both figures sum all repos, as scores.csv does.
  f1             F1 per smell type, for all smells together and as macro F1, one bar per variant (0shot, 1shot, ...,
                 history). Designite is the reference, so a bar at the dashed line (F1 = 1) means the LLM found exactly
                 Designite's smells. Under each smell type, n is the number of instances Designite found; 0 marks an
                 F1 of 0, n/a an undefined one (neither tool found an instance).
  counts_<v>     one per variant: per smell type a Designite bar (D) and an LLM bar (L). The solid part of both is the
                 same smells (found by both); the hatched part is the different smells, found only by that bar's tool
                 (on D what the LLM missed, on L what only the LLM reported). An LLM close to Designite has two bars
                 of the same height, almost all solid. All variants share the y-axis.
Needs:   output/comparison/scores.csv (python scripts/compare.py) and pip install -r requirements.txt
Usage:   python scripts/plot.py                  counts for every variant in scores.csv
         python scripts/plot.py --variant 1shot  counts only for the given variant
Output:  output/comparison/f1.png and output/comparison/counts_<variant>.png (one per variant)
"""
import argparse
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

from compare import ALL, MACRO, OUT, SMELLS, read

# colours: the first categorical slots of a colour-blind-safe palette, and recessive greys for text and axes
VARIANT_COLOURS = ["#257de0", "#f47230", "#00b894", "#f2a600", "#6a4ce2"]
SAME, DIFFERENT = "#257de0", "#f47230"
INK, SECONDARY, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"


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


def save(fig, name):
    fig.savefig(OUT / f"{name}.png", dpi=200, bbox_inches="tight")
    plt.close(fig)
    print(f"    -> output/comparison/{name}.png")


def f1_chart(rows, variants):
    """Grouped bars: per smell type one bar per variant, F1 from 0 to 1."""
    smells = SMELLS + [ALL, MACRO]
    designite = {r["smell"]: r["designite"] for r in rows}   # the same for every variant: all have the same repos
    width = 0.8 / len(variants)
    fig, ax = plt.subplots(figsize=(1.3 * len(smells) + 1.5, 4.2))
    for k, v in enumerate(variants):
        by_smell = {r["smell"]: r for r in rows if r["variant"] == v}
        colour = VARIANT_COLOURS[k % len(VARIANT_COLOURS)]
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
    ax.legend(handles=[Patch(color=VARIANT_COLOURS[k % len(VARIANT_COLOURS)], label=v) for k, v in enumerate(variants)],
              frameon=False, fontsize=8, ncol=len(variants), loc="lower left", bbox_to_anchor=(0, 1.0))
    ax.set_title("How well each LLM variant finds Designite's smells", color=INK, fontsize=11, pad=28, loc="left")
    save(fig, "f1")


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


def main(variant):
    file = OUT / "scores.csv"
    if not file.is_file():
        raise SystemExit("No output/comparison/scores.csv - run python scripts/compare.py first.")
    rows = read(file)
    variants = list(dict.fromkeys(r["variant"] for r in rows))
    if variant is not None and variant not in variants:
        raise SystemExit(f"No scores for variant '{variant}'; there are: {', '.join(variants)}")
    ymax = max(int(r[k]) for r in rows if r["smell"] in SMELLS for k in ("designite", "llm")) + 1   # one for all
    f1_chart(rows, variants)
    for v in [variant] if variant else variants:
        counts_chart(rows, v, ymax)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--variant", help="draw the counts chart only for this variant (default: every variant)")
    main(parser.parse_args().variant)
