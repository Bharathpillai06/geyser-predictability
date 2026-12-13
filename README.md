# What controls how predictable Yellowstone's geysers are?

EARTHSC 1105 (Geology of National Parks), Autumn 2026. Bharath Pillai.

**Audience:** curious adults with no geology or data background (Yellowstone visitors, intro college students), plus park staff and geologists looking for a shared, plain-language reference.

## Short answer

A geyser is predictable when it has **one simple plumbing system that fully resets after each eruption**. Then the time to the next eruption mostly depends on how much water and heat the last one used. Geysers whose plumbing is shared with neighbors, has several chambers, or gets its heat and water unevenly are much harder to predict.

The data backs this up in two ways:

1. **Within Old Faithful:** the length of one eruption predicts the wait until the next. Using that one fact, I can predict the next eruption to within 10 minutes 88% of the time, compared with 44% when I just guess the average.
2. **Across six geysers:** Riverside, Daisy, and Old Faithful erupt within 10% of their typical interval 85 to 93% of the time. Grand and Castle are less regular. Steamboat, the world's tallest active geyser, has gaps from half a day to more than 260 days.

## How a geyser works

A geyser needs three things: heat, water, and a constriction in its plumbing.

1. **Fill.** Groundwater seeps into underground cracks and chambers and is heated by hot rock, which sits above Yellowstone's magma.
2. **Heat under pressure.** The weight of the water column above raises the boiling point, so water deep in the system gets hotter than 100 °C without boiling.
3. **Trigger.** Eventually some water boils. Steam bubbles push water out of the top, which lowers the pressure below. Superheated water then flashes to steam all at once.
4. **Erupt and drain.** The eruption lasts until the system runs low on water or heat.
5. **Recover.** The cycle restarts. How long it takes depends on how much was drained and how fast water and heat come back in.

Researchers have found that many geysers, Old Faithful included, have a **side chamber or "bubble trap"** next to the main conduit, where steam collects before an eruption (Hurwitz & Manga, 2017). The shape of that plumbing sets the rhythm.

## Part 1: Old Faithful, one eruption at a time

Data: 299 consecutive Old Faithful eruptions, 1 to 15 August 1985, with timed durations (Azzalini & Bowman, 1990).

![Histogram of minutes until the next Old Faithful eruption. Two separate humps: one near 55 minutes after short eruptions (orange, hatched) and one near 80 minutes after long eruptions (blue, solid).](figures/fig1_interval_histogram.png)

*Figure 1. Old Faithful had two typical waits in 1985: about 56 minutes after a short eruption and 81 minutes after a long one.*

![Scatter plot of eruption length against the wait until the next eruption. Short eruptions (orange triangles) cluster near 2 minutes and 55-minute waits. Long eruptions (blue circles) cluster near 4.5 minutes and 80-minute waits. A dashed trend line rises about 11 minutes of wait per minute of eruption.](figures/fig2_duration_vs_next_wait.png)

*Figure 2. Each extra minute of eruption adds about 11 minutes to the next wait. Eruption length explains 81% of the variation in the next interval.*

**What this means geologically:** a long eruption drains more of the reservoir, so the system needs more time to refill and reheat. A short eruption stops early, probably because it ran out of heat before it ran out of water. That leaves hot water behind, so the next eruption comes sooner.

![Bar chart of predictions within 10 minutes. Always guessing the average: 44%. Guessing from the last eruption's type: 88%.](figures/fig3_prediction_accuracy.png)

*Figure 3. This is essentially how the park predicts Old Faithful: watch how long the last eruption lasted, then add the matching interval.*

![Line plot of the next wait for the first 60 eruptions. The points zigzag, and short waits (orange triangles) are almost always followed by long waits (blue circles).](figures/fig4_interval_sequence.png)

*Figure 4. Short waits rarely come back to back. Consecutive waits are strongly negatively correlated (r = -0.70), which fits a system that alternates between partly and fully emptying.*

## Part 2: Six geysers compared

Data: every eruption time logged as exact in GeyserTimes from 2023 to 2025 (2018 to 2024 for Steamboat). Logs have gaps, especially at night, and a gap merges two intervals into one. I kept only intervals between 0.5× and 1.5× each geyser's typical interval, which removes most merged intervals. Steamboat is watched closely enough that I kept all of its intervals except duplicates under half a day.

| Geyser | Typical interval | Within ±10% of typical | Variation (CV) |
|---|---|---|---|
| Riverside | 383 min (6.4 h) | 93% | 0.06 |
| Daisy | 111 min | 86% | 0.08 |
| Old Faithful | 101 min | 85% | 0.08 |
| Castle | 992 min (16.5 h) | 75% | 0.15 |
| Grand | 425 min (7.1 h) | 55% | 0.14 |
| Steamboat | 7.5 days | 20% | 1.96 |

CV is the standard deviation divided by the mean. Lower means more regular.

![Chart showing each geyser's spread of intervals relative to its own median on a log scale. Riverside, Daisy, and Old Faithful have very narrow bars close to 1×. Grand and Castle are somewhat wider. Steamboat's middle half runs from about 0.7× to 2× its median and its middle 80% stretches past 10×.](figures/fig5_geyser_interval_spread.png)

*Figure 5. When each geyser is compared against its own typical interval, five of the six stay in a tight band. Steamboat is in a different category.*

![Horizontal bar chart of the share of intervals within 10% of the median: Riverside 93%, Daisy 86%, Old Faithful 85%, Castle 75%, Grand 55%, Steamboat 20%. Bars at or above 70% are solid blue; the rest are orange and hatched.](figures/fig6_geyser_predictability.png)

*Figure 6. A simple "typical interval" guess works most of the time for most geysers, about half the time for Grand, and rarely for Steamboat.*

### Why they differ

- **Riverside, Daisy, Old Faithful (regular):** each has a fairly self-contained plumbing system with a steady supply of heat and water, so every cycle looks like the last one. Old Faithful's two-mode pattern (Part 1) is regular too, once you know which mode the last eruption was in.
- **Grand (moderately regular):** Grand's eruptions are tied to its neighbor Turban Geyser and depend on whether Grand's pool is full when Turban erupts. A shared system adds a second clock, so intervals spread out.
- **Castle (moderately regular):** Castle has full eruptions and smaller ones. A smaller eruption leaves the system partly charged and changes the next interval, much like Old Faithful's short eruptions do, but less consistently.
- **Steamboat (unpredictable):** Steamboat sits in the Norris Geyser Basin, the hottest and most changeable part of Yellowstone. Its plumbing is deep and connected to a basin whose water supply and temperature shift over weeks to years. Steamboat went years at a time without major eruptions before it became active again in 2018.

**Plumbing also changes over time.** Old Faithful's typical interval was about 72 minutes in 1985 and about 101 minutes in 2023 to 2025. Earthquakes (including the 1959 Hebgen Lake and 1983 Borah Peak quakes) and changes in water supply have been linked to longer intervals. The cause of predictability is the plumbing, not the geyser's name, so predictability can change when the plumbing does.

## Limitations

- The Part 1 data is from 1985. Old Faithful now has fewer short eruptions and longer intervals.
- GeyserTimes logs are volunteer observations with gaps. My 0.5× to 1.5× filter removes merged intervals, but it can also drop real long intervals. This matters most for Castle and Grand.
- I only had Old Faithful durations for 1985, so the duration-to-interval model isn't tested on recent data.
- The explanations of each geyser's plumbing summarize published work. I didn't measure plumbing directly.

## Reproduce

```
pip install -r requirements.txt
python src/analysis.py          # Part 1: Old Faithful 1985, figures 1-4
python src/compare_geysers.py   # Part 2: six geysers, figures 5-6
```

The walkthrough notebook is at `notebooks/old_faithful_analysis.ipynb`. Every dataset is a CSV in `data/`, and `data/README.md` describes each column.

## Repo layout

```
data/raw/          original Old Faithful 1985 download
data/processed/    cleaned CSVs, results.json, GeyserTimes summaries
src/               analysis.py (Old Faithful), compare_geysers.py (six geysers)
notebooks/         executed walkthrough notebook
figures/           PNG charts
```

## Accessibility

- The charts use the Okabe-Ito colorblind-safe palette. Every series also differs by marker shape, hatching, or labels, so no chart depends on color alone.
- Every image in this README has full alt text, and every figure has a caption that states its takeaway.
- All data is in plain CSV.

## Sources

- Azzalini, A., & Bowman, A. W. (1990). A look at some data on the Old Faithful geyser. *Applied Statistics*, 39(3), 357-365. Data via R package MASS (`geyser`).
- GeyserTimes eruption database, geysertimes.org (accessed 13 Dec 2026, API v5).
- Hurwitz, S., & Manga, M. (2017). The fascinating and complex dynamics of geyser eruptions. *Annual Review of Earth and Planetary Sciences*, 45, 31-59.
- National Park Service, Yellowstone geyser prediction pages, nps.gov/yell.
