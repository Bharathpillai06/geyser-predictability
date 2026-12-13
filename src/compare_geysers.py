"""Compare interval predictability across six Yellowstone geysers (GeyserTimes, 2023-2025).

Input: data/processed/geysertimes_interval_{summary,percentiles}.csv
Run from repo root:  python src/compare_geysers.py
"""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "figures"
s = pd.read_csv(ROOT / "data/processed/geysertimes_interval_summary.csv").set_index("geyser")
p = pd.read_csv(ROOT / "data/processed/geysertimes_interval_percentiles.csv")

order = s.sort_values("cv").index.tolist()  # most to least regular
plt.rcParams.update({"font.size": 12, "figure.dpi": 150,
                     "axes.spines.top": False, "axes.spines.right": False})
BLUE, ORANGE, GREY = "#0072B2", "#E69F00", "#555555"

# Fig 5: spread of intervals relative to each geyser's own median (log scale).
fig, ax = plt.subplots(figsize=(7.5, 4.2))
for i, g in enumerate(order):
    med = s.loc[g, "median"]
    q = lambda k: p.loc[k, g] / med
    ax.plot([q(10), q(90)], [i, i], color=GREY, lw=2)            # 10th-90th
    ax.plot([q(25), q(75)], [i, i], color=BLUE, lw=8, solid_capstyle="butt")  # middle half
    ax.plot(1, i, marker="|", color="black", ms=16, mew=2)
    unit = s.loc[g, "unit"]
    ax.text(q(90) * 1.08, i, f"median {med:g} {unit}", va="center", fontsize=10)
ax.set_xscale("log")
ax.set_xticks([0.25, 0.5, 1, 2, 4, 10]); ax.set_xticklabels(["¼×", "½×", "1×", "2×", "4×", "10×"])
ax.set_xlim(0.2, 40)
ax.set_yticks(range(len(order))); ax.set_yticklabels(order); ax.invert_yaxis()
ax.set_xlabel("Interval as a multiple of that geyser's median (log scale)")
ax.set_title("Most geysers keep a steady rhythm; Steamboat doesn't")
ax.plot([], [], color=BLUE, lw=8, label="middle 50% of intervals")
ax.plot([], [], color=GREY, lw=2, label="middle 80%")
ax.legend(frameon=False, loc="upper right", fontsize=10)
fig.tight_layout(); fig.savefig(FIG / "fig5_geyser_interval_spread.png"); plt.close(fig)

# Fig 6: share of intervals within 10% of the median.
fig, ax = plt.subplots(figsize=(7, 4))
vals = s.loc[order, "share_within_10pct_of_median"] * 100
bars = ax.barh(order, vals, color=[BLUE if v >= 70 else ORANGE for v in vals],
               hatch=["" if v >= 70 else "//" for v in vals], edgecolor="white")
for b, v in zip(bars, vals):
    ax.text(v + 1.5, b.get_y() + b.get_height() / 2, f"{v:.0f}%", va="center")
ax.invert_yaxis(); ax.set_xlim(0, 105)
ax.set_xlabel("Intervals within ±10% of the median (%)")
ax.set_title("How often a simple 'typical interval' guess works")
fig.tight_layout(); fig.savefig(FIG / "fig6_geyser_predictability.png"); plt.close(fig)
print(s[["median", "unit", "cv", "share_within_10pct_of_median"]].loc[order])
