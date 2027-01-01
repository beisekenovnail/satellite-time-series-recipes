---
name: satellite-time-series
description: Rules for building and analysing Sentinel-2, Landsat and MODIS time series (NDVI and other indices, trends, early warning signals, coastal wetlands). Use before writing code that downloads, joins, cleans or tests satellite time series.
---

# Satellite time series

Check every rule that matches the data. Each link has the evidence and a script that runs.

## Before computing an index

- **Sentinel-2 values jump in January 2022.** Subtract 1000 if the processing baseline is 04.00 or later. Use the baseline, not the date. [Recipe](recipes/sentinel-2-jump-2022.md)
- **The same Sentinel-2 image comes twice.** One row per acquisition time, latest processing date. [Recipe](recipes/sentinel-2-duplicates.md)
- **Landsat NDVI is too low.** Collection 2: `DN * 0.0000275 - 0.2` before any index. [Recipe](recipes/landsat-scale-factor.md)
- **Landsat 7 and 8 do not agree.** Measure the difference from image pairs at the site before joining the two. [Recipe](recipes/landsat-7-to-8.md)
- **Which pixels to throw away.** Sentinel-2: keep `SCL` 4 and 5, and check 6 and 7 in wetlands. Landsat: `(qa_pixel & 0b11111) == 0`. [Recipe](recipes/cloud-mask.md)

## Before reading the series

- **A salt marsh loses vegetation on some dates.** Add the water level at the image time, keep the low ones. [Recipe](recipes/tide.md)
- **MODIS shows the damage before the hurricane.** Use the layer `composite_day_of_the_year`, not the file date. Never mix versions 6 and 6.1 (`006` and `061`). [Recipe](recipes/modis-date.md)
- **One value per month from random dates.** Median of clear images, fill one month at most, keep the count. [Recipe](recipes/monthly-series.md)

## Before claiming a change

- **Is the trend real?.** Mann-Kendall on yearly values, not on monthly ones. [Recipe](recipes/trend-test.md)
- **Autocorrelation rises: a tipping point?.** Rule out a change of sensor noise. Variance must rise too. [Recipe](recipes/early-warning.md)

## Getting data without an account

`sat.py` returns the raw values of one pixel, one row per image:

```python
import sat
df = sat.series("sentinel-2-l2a", lon=-81.28, lat=31.45, start="2022-01-01", end="2022-12-31", bands=["B04", "B08", "SCL"])
level = sat.tide("8670870", "2022-01-01", "2022-12-31")   # NOAA gauge, metres, UTC
```

Collections: `sentinel-2-l2a`, `landsat-c2-l2`, `modis-13Q1-061`. Values are raw, so the rules above still apply.

Report how many images were used, how many were removed and why.
