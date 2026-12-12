"""Draws how well the LLM detects architectural smells compared with Designite (RQ1), from the scores of compare.py.
Both figures sum all repos a variant has results for, as scores.csv does.
  f1             F1 per smell type, one bar per variant (0shot, 1shot, ..., history). Designite is the reference, so a
                 bar at the dashed line (F1 = 1) means the LLM found exactly Designite's smells. Under each smell type,
                 n is the number of instances Designite found.
  counts_<v>     for one variant: per smell type a Designite bar (D) and an LLM bar (L). The solid part of both is the
                 same smells (found by both); the hatched part is the different smells, found only by that bar's tool
                 (on D what the LLM missed, on L what only the LLM reported). An LLM close to Designite has two bars
                 of the same height, almost all solid.
Needs:   output/comparison/scores.csv (python scripts/compare.py) and pip install -r requirements.txt
Usage:   python scripts/plot.py                  counts for the variant with the highest F1 over all smells
         python scripts/plot.py --variant 1shot  counts for the given variant
Output:  output/comparison/f1.png and output/comparison/counts_<variant>.png
"""
import argparse
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

from compare import ALL, OUT, SMELLS, read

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
    smells = [s for s in SMELLS + [ALL] if any(r["smell"] == s for r in rows)]
    designite = {r["smell"]: r["designite"] for r in rows}   # the same for every variant on the same repos
    width = 0.8 / len(variants)
    fig, ax = plt.subplots(figsize=(1.3 * len(smells) + 1.5, 4.2))
    for k, v in enumerate(variants):
        by_smell = {r["smell"]: r for r in rows if r["variant"] == v}
        xs = [i + (k - (len(variants) - 1) / 2) * width for i in range(len(smells))]
        ys = [float(by_smell[s]["f1"]) if s in by_smell and by_smell[s]["f1"] else 0 for s in smells]
        ax.bar(xs, ys, width, color=VARIANT_COLOURS[k % len(VARIANT_COLOURS)], edgecolor="white", linewidth=1.5,
               label=v)
        x_all, y_all = xs[-1], ys[-1]   # the values of "All smells" are written on the bars
        ax.text(x_all, y_all + 0.02, f"{y_all:.2f}", ha="center", va="bottom", fontsize=8, color=INK)
    ax.axhline(1, color=SECONDARY, linestyle="--", linewidth=1)
    ax.text(len(smells) - 0.5, 1.01, "Designite", ha="right", va="bottom", fontsize=8, color=SECONDARY)
    ax.set_xticks(range(len(smells)), [f"{label(s)}\nn = {designite[s]}" for s in smells], fontsize=8)
    ax.set_ylim(0, 1.12)
    style(ax, "F1 (agreement with Designite)")
    ax.legend(frameon=False, fontsize=8, ncol=len(variants), loc="lower left", bbox_to_anchor=(0, 1.0))
    ax.set_title("How well each LLM variant finds Designite's smells", color=INK, fontsize=11, pad=28, loc="left")
    save(fig, "f1")


def counts_chart(rows, variant):
    """Per smell type a Designite bar and an LLM bar, each split into same smells (found by both) and different
    smells (found only by that tool: the LLM's misses on the D bar, what only the LLM reported on the L bar)."""
    rows = [r for r in rows if r["variant"] == variant and r["smell"] != ALL]
    fig, ax = plt.subplots(figsize=(1.3 * len(rows) + 1.5, 4.2))
    for i, r in enumerate(rows):
        tp, fn, fp = int(r["tp"]), int(r["fn"]), int(r["fp"])
        d, l = i - 0.2, i + 0.2
        ax.bar([d, l], [tp, tp], 0.38, color=SAME, edgecolor="white", linewidth=1.5)
        for x, n in ((d, fn), (l, fp)):   # D or L under the bar says whose smells the different part is
            if n:
                ax.bar(x, n, 0.38, bottom=tp, color="white", edgecolor=DIFFERENT, hatch="///", linewidth=1.5)
        for x, total, name in ((d, tp + fn, "D"), (l, tp + fp, "L")):
            ax.text(x, total + 0.08, str(total), ha="center", va="bottom", fontsize=8, color=INK)
            ax.text(x, -0.08, name, ha="center", va="top", fontsize=8, color=SECONDARY)
    ax.set_xticks(range(len(rows)), [label(r["smell"]) for r in rows], fontsize=8)
    ax.tick_params(axis="x", pad=14)
    ax.set_ylim(0, max([int(r["designite"]) for r in rows] + [int(r["llm"]) for r in rows]) + 1)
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
    if variant is None:   # the variant with the highest F1 over all smells
        variant = max((r for r in rows if r["smell"] == ALL), key=lambda r: float(r["f1"] or 0))["variant"]
    if variant not in variants:
        raise SystemExit(f"No scores for variant '{variant}'; there are: {', '.join(variants)}")
    f1_chart(rows, variants)
    counts_chart(rows, variant)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--variant", help="variant of the counts chart (default: the one with the highest F1)")
    main(parser.parse_args().variant)
