# What controls how predictable Yellowstone's geysers are?

EARTHSC 1105 (Geology of National Parks) project, Autumn 2026. Bharath Pillai.

I use eruption records from Old Faithful to test whether the underground plumbing sets the time between eruptions.

## Main findings (1985 data, 298 intervals)
- Intervals cluster in two groups: about **56 min** after a short eruption and **81 min** after a long one.
- Each extra minute of eruption adds about **11 min** to the next wait (R² = 0.81 on precisely timed eruptions).
- A simple short/long rule predicts the next eruption within ±10 min **88%** of the time, vs **44%** for always guessing the average.

## Why: the plumbing
Old Faithful sits on a narrow conduit fed by a side reservoir. Hot water fills the system and heats under pressure until it boils, and steam pushes the water column out. A long eruption empties more of the reservoir, so it takes longer to refill and reheat. A short eruption leaves water behind and resets sooner. That one-to-one link between "how much was drained" and "how long to recover" is what makes Old Faithful predictable. Geysers with branching or shared plumbing, or that are linked to neighbors, don't have that single dependency and are much harder to predict.

## Repo layout
```
data/raw/          original download
data/processed/    cleaned CSV + results.json
src/analysis.py    all cleaning, stats, figures
notebooks/         walkthrough notebook (executed)
figures/           PNG charts (colorblind-safe, shape-coded)
report/            write-up and alt text
```

## Reproduce
```
pip install -r requirements.txt
python src/analysis.py
```

## Accessibility
Okabe-Ito colorblind-safe palette; every series also differs by marker or hatch. Alt text for each figure is in `report/alt_text.md`.
