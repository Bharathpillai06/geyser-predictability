"""Old Faithful interval analysis.

Question: what controls how predictable Yellowstone's geysers are?
Approach: test whether the length of one eruption predicts the wait until the next,
which is what you'd expect if eruptions drain a shallow reservoir that must refill and reheat.

Run from repo root:  python src/analysis.py
"""
from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/old_faithful_1985_MASS.csv"
OUT = ROOT / "data/processed/old_faithful_clean.csv"
FIG = ROOT / "figures"
FIG.mkdir(exist_ok=True)

# Colorblind-safe (Okabe-Ito); every series also differs by marker or line style.
BLUE, ORANGE, GREY = "#0072B2", "#E69F00", "#555555"
plt.rcParams.update({"font.size": 12, "axes.titlesize": 13, "axes.labelsize": 12,
                     "figure.dpi": 150, "axes.spines.top": False, "axes.spines.right": False})

SHORT_LONG_CUTOFF = 3.0  # minutes; the gap between the two eruption types


def load():
    d = pd.read_csv(RAW).rename(columns={"rownames": "eruption", "waiting": "wait_before_min",
                                         "duration": "duration_min"})
    # Night-time eruptions were logged only as short/medium/long, coded as exactly 2, 3, 4 min.
    d["duration_estimated"] = d["duration_min"].isin([2.0, 3.0, 4.0])
    d["type"] = np.where(d["duration_min"] < SHORT_LONG_CUTOFF, "short", "long")
    # The interval this eruption "sets up" is the wait before the NEXT one.
    d["wait_after_min"] = d["wait_before_min"].shift(-1)
    return d


def main():
    d = load()
    d.to_csv(OUT, index=False)
    pairs = d.dropna(subset=["wait_after_min"])
    timed = pairs[~pairs.duration_estimated]

    # Model 1: naive, always predict the mean interval.
    mean_w = pairs.wait_after_min.mean()
    mae_naive = (pairs.wait_after_min - mean_w).abs().mean()
    # Model 2: two-rule (park-style) prediction from eruption type.
    by_type = pairs.groupby("type").wait_after_min.mean()
    pred_type = pairs["type"].map(by_type)
    mae_type = (pairs.wait_after_min - pred_type).abs().mean()
    within10_naive = ((pairs.wait_after_min - mean_w).abs() <= 10).mean()
    within10_type = ((pairs.wait_after_min - pred_type).abs() <= 10).mean()
    # Model 3: linear fit on precisely timed eruptions.
    lr = stats.linregress(timed.duration_min, timed.wait_after_min)
    # Does the PREVIOUS wait predict the next? (memory beyond one eruption)
    r_wait = stats.pearsonr(pairs.wait_before_min, pairs.wait_after_min)[0]

    res = {
        "n_eruptions": int(len(d)), "n_pairs": int(len(pairs)), "n_timed_pairs": int(len(timed)),
        "n_estimated_durations": int(d.duration_estimated.sum()),
        "mean_interval_min": round(mean_w, 1), "sd_interval_min": round(pairs.wait_after_min.std(), 1),
        "interval_after_short_min": round(by_type["short"], 1),
        "interval_after_long_min": round(by_type["long"], 1),
        "share_short": round((d["type"] == "short").mean(), 3),
        "mae_naive_min": round(mae_naive, 1), "mae_type_rule_min": round(mae_type, 1),
        "within10_naive": round(within10_naive, 3), "within10_type_rule": round(within10_type, 3),
        "slope_min_per_min": round(lr.slope, 1), "intercept_min": round(lr.intercept, 1),
        "r2_duration_vs_next_wait": round(lr.rvalue ** 2, 3),
        "r_prev_wait_vs_next_wait": round(r_wait, 3),
    }
    (ROOT / "data/processed/results.json").write_text(json.dumps(res, indent=2))

    # Fig 1: two kinds of intervals.
    fig, ax = plt.subplots(figsize=(7, 4))
    bins = np.arange(40, 112, 4)
    for t, c, h in [("short", ORANGE, "//"), ("long", BLUE, "")]:
        ax.hist(pairs.loc[pairs.type == t, "wait_after_min"], bins=bins, color=c, hatch=h,
                edgecolor="white", alpha=.9, label=f"after a {t} eruption")
    ax.set(xlabel="Minutes until next eruption", ylabel="Number of eruptions",
           title="Old Faithful has two typical waits, not one")
    ax.legend(frameon=False)
    fig.tight_layout(); fig.savefig(FIG / "fig1_interval_histogram.png"); plt.close(fig)

    # Fig 2: duration vs next wait.
    fig, ax = plt.subplots(figsize=(7, 4.5))
    for t, c, m in [("short", ORANGE, "^"), ("long", BLUE, "o")]:
        s = timed[timed.type == t]
        ax.scatter(s.duration_min, s.wait_after_min, c=c, marker=m, s=28, alpha=.8,
                   label=f"{t} eruption")
    xs = np.linspace(timed.duration_min.min(), timed.duration_min.max(), 50)
    ax.plot(xs, lr.intercept + lr.slope * xs, color=GREY, ls="--", lw=2,
            label=f"trend: +{lr.slope:.0f} min wait per min of eruption")
    ax.set(xlabel="How long this eruption lasted (min)", ylabel="Wait until next eruption (min)",
           title="Longer eruptions are followed by longer waits")
    ax.legend(frameon=False, loc="lower right")
    fig.tight_layout(); fig.savefig(FIG / "fig2_duration_vs_next_wait.png"); plt.close(fig)

    # Fig 3: prediction accuracy.
    fig, ax = plt.subplots(figsize=(6.5, 4))
    labels = ["Always guess\nthe average", "Guess from\nlast eruption's type"]
    vals = [within10_naive * 100, within10_type * 100]
    bars = ax.bar(labels, vals, color=[GREY, BLUE], hatch=["//", ""], edgecolor="white", width=.55)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 2, f"{v:.0f}%", ha="center", fontsize=13)
    ax.set(ylim=(0, 100), ylabel="Predictions within ±10 min (%)",
           title="Knowing the last eruption makes prediction much better")
    fig.tight_layout(); fig.savefig(FIG / "fig3_prediction_accuracy.png"); plt.close(fig)

    # Fig 4: interval sequence (memory).
    fig, ax = plt.subplots(figsize=(7.5, 3.6))
    seg = pairs.iloc[:60]
    ax.plot(seg.eruption, seg.wait_after_min, color=GREY, lw=1)
    for t, c, m in [("short", ORANGE, "^"), ("long", BLUE, "o")]:
        s = seg[seg.type == t]
        ax.scatter(s.eruption, s.wait_after_min, c=c, marker=m, s=36, zorder=3, label=f"after {t}")
    ax.set(xlabel="Eruption number (consecutive, Aug 1985)", ylabel="Next wait (min)",
           title="Short waits rarely come back to back")
    ax.legend(frameon=False, ncol=2, loc="lower right")
    fig.tight_layout(); fig.savefig(FIG / "fig4_interval_sequence.png"); plt.close(fig)

    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
