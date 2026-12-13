# Data

## Source
`raw/old_faithful_1985_MASS.csv`: 299 consecutive eruptions of Old Faithful, 1-15 August 1985.
Azzalini, A. and Bowman, A. W. (1990). A look at some data on the Old Faithful geyser. *Applied Statistics* 39, 357-365.
Downloaded from the Rdatasets mirror of R's MASS package (`MASS::geyser`).

## Cleaned file: `processed/old_faithful_clean.csv`
| column | meaning |
|---|---|
| eruption | order of the eruption in the series |
| wait_before_min | minutes since the previous eruption |
| duration_min | eruption length in minutes |
| duration_estimated | TRUE if duration was a night-time short/medium/long code (exactly 2, 3, 4) |
| type | `short` (< 3 min) or `long` |
| wait_after_min | minutes until the next eruption (the interval this eruption sets up) |

## Adding GeyserTimes data
GeyserTimes publishes eruption exports at geysertimes.org. Save an export to `raw/` and adapt `load()` in `src/analysis.py`.
