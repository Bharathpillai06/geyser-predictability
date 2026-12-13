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
See the GeyserTimes section below.

## GeyserTimes comparison (`processed/geysertimes_interval_*.csv`)
Pulled from the GeyserTimes API v5 on 13 Dec 2026. I kept eruptions marked exact, dropped minor and in-eruption entries, and computed the intervals between consecutive eruptions. I kept intervals between 0.5x and 1.5x each geyser's median to remove gaps caused by missed eruptions. Steamboat is the exception: only intervals under 0.5 days were dropped. Period: 2023-2025, or 2018-05 to 2024-10 for Steamboat.

- `geysertimes_interval_summary.csv`: one row per geyser with median, mean, sd, cv (sd/mean), share of intervals within 10% of the median, and intervals used vs raw.
- `geysertimes_interval_percentiles.csv`: 0th to 100th percentile of each geyser's cleaned intervals. Units are minutes, or days for Steamboat.
