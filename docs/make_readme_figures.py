# Orchestral Input Pipeline
# Author: KEYUR SHAILESHKUMAR PATEL
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#   Brunel University London, UK; (2) KP26 Research Lab (independent), London, UK.
# Conducted independently; not an official Brunel University London project.
# Copyright (c) 2026 KEYUR SHAILESHKUMAR PATEL
# Licence: MIT (see LICENSE)
"""The figures shown in README.md, drawn from the registered full run's own tables.

    pip install matplotlib && python docs/make_readme_figures.py   -> docs/figures/*.png
"""
from __future__ import annotations

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RUN = ROOT / "results" / "20261030-223515_full_7a8b2b82" / "tables"
OUT = ROOT / "docs" / "figures"
GEN = {"midi": ("MIDI route", "#257de0"), "musicgen": ("MusicGen", "#f47230"), "stable_audio": ("Stable Audio Open", "#00b894")}
METRIC = {"prompt_adherence": "Prompt adherence", "section_clarity": "Section clarity",
          "dynamics_accuracy": "Dynamics accuracy", "structure_f": "Structure (boundary F)"}
INK, INK2, GRID = "#191919", "#666666", "#e7e7e7"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": INK2,
    "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
    "savefig.dpi": 200,
})


def tint(hex_colour, keep=0.45):
    """The same hue mixed with white (an opaque light step, so gridlines never show through)."""
    rgb = [int(hex_colour[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(255 - (255 - v) * keep):02x}" for v in rgb)


def rows(name):
    with open(RUN / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def effects():
    tests = [r for r in rows("hypothesis_tests.csv") if r["family"] == "confirmatory"]
    fig, ax = plt.subplots(figsize=(8.4, 4.8))
    labels, y = [], 0
    for m, mlabel in METRIC.items():
        for g, (glabel, c) in GEN.items():
            r = next(t for t in tests if t["metric"] == m and t["generator"] == g)
            eff, sig = float(r["rank_biserial"]), r["significant"] == "True"
            ax.plot([0, eff], [y, y], color=c, linewidth=2, solid_capstyle="round")
            ax.plot(eff, y, "o", markersize=9, color=c if sig else "white", markeredgecolor=c, markeredgewidth=2)
            ax.text(eff + (0.04 if eff >= 0 else -0.04), y, f"r = {eff:+.2f}" + ("  *" if sig else ""),
                    va="center", ha="left" if eff >= 0 else "right", fontsize=8.5, color=INK)
            labels.append(f"{mlabel} · {glabel}")
            y += 1
        y += 0.6
    pos = [i + 0.6 * (i // 3) for i in range(len(labels))]
    ax.set_yticks(pos)
    ax.set_yticklabels(labels, fontsize=8.5)
    ax.invert_yaxis()
    ax.axvline(0, color=INK2, linewidth=1)
    ax.set_xlim(-1.25, 1.35)
    ax.set_xlabel("Effect size, rank-biserial r (pipeline vs plain request; right = pipeline better)")
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)
    ax.spines["left"].set_visible(False)
    fig.text(0.01, 0.985, "12 preregistered tests, 48 requests each: the score-like plan helps the MIDI route strongly;\n"
             "for the two audio models, prompt adherence dropped slightly and the rest did not change significantly",
             color=INK, fontsize=10.5, va="top")
    fig.text(0.01, 0.01, "Filled dot and * = significant after Holm correction. Source: results/20261030-223515_full_7a8b2b82/"
             "tables/hypothesis_tests.csv", color=INK2, fontsize=7.5)
    fig.tight_layout(rect=(0, 0.03, 1, 0.9))
    fig.savefig(OUT / "confirmatory_effects.png", facecolor="white")
    plt.close(fig)


def fad():
    data = rows("fad.csv")
    order = ["plain", "expert", "pipeline"]
    fig, ax = plt.subplots(figsize=(8.4, 3.6))
    y, ticks, names = 0, [], []
    for g, (glabel, c) in GEN.items():
        for cond in order:
            r = next((d for d in data if d["generator"] == g and d["condition"] == cond), None)
            if r is None:
                continue
            v = float(r["fad_clap"])
            ax.barh(y, v, height=0.7, color=c if cond == "pipeline" else tint(c), zorder=2)
            ax.text(v + 0.002, y, f"{v:.3f}", va="center", fontsize=8.5, color=INK)
            ticks.append(y)
            names.append(f"{glabel} · {cond}")
            y += 1
        y += 0.5
    ax.set_yticks(ticks)
    ax.set_yticklabels(names, fontsize=8.5)
    ax.invert_yaxis()
    ax.set_xlabel("Frechet Audio Distance (CLAP); lower = closer to 52 real recordings (MTG-Jamendo)")
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)
    ax.spines["left"].set_visible(False)
    fig.text(0.01, 0.975, "Closest to real recordings: the pipeline condition had the lowest FAD for every generator",
             color=INK, fontsize=10.5, va="top")
    fig.text(0.01, 0.01, "144 pieces per bar; descriptive comparison. Source: results/20261030-223515_full_7a8b2b82/tables/fad.csv",
             color=INK2, fontsize=7.5)
    fig.tight_layout(rect=(0, 0.04, 1, 0.92))
    fig.savefig(OUT / "fad.png", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    effects()
    fad()
    print("wrote", *sorted(p.name for p in OUT.glob("*.png")))
