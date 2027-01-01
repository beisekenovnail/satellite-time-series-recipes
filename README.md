# Satellite time series recipes

Short answers to the problems that spoil Sentinel-2, Landsat and MODIS time series. Python, real data, no account needed.

**[Open the site](https://beisekenovnail.github.io/satellite-time-series-recipes/)**

![Run a recipe and get the chart](docs/demo.gif)

```bash
git clone https://github.com/beisekenovnail/satellite-time-series-recipes
cd satellite-time-series-recipes
pip install -r requirements.txt
python recipes/tide.py
```

Change `lon` and `lat` in a script to run it for your own place.

| Problem | Fix |
|---|---|
| [Sentinel-2 values jump in January 2022](recipes/sentinel-2-jump-2022.md) | Subtract 1000 if the processing baseline is 04.00 or later. Use the baseline, not the date. |
| [The same Sentinel-2 image comes twice](recipes/sentinel-2-duplicates.md) | One row per acquisition time, latest processing date. |
| [Landsat NDVI is too low](recipes/landsat-scale-factor.md) | Collection 2: `DN * 0.0000275 - 0.2` before any index. |
| [Landsat 7 and 8 do not agree](recipes/landsat-7-to-8.md) | Measure the difference from image pairs at the site before joining the two. |
| [Which pixels to throw away](recipes/cloud-mask.md) | Sentinel-2: keep `SCL` 4 and 5, and check 6 and 7 in wetlands. Landsat: `(qa_pixel & 0b11111) == 0`. |
| [A salt marsh loses vegetation on some dates](recipes/tide.md) | Add the water level at the image time, keep the low ones. |
| [MODIS shows the damage before the hurricane](recipes/modis-date.md) | Use the layer `composite_day_of_the_year`, not the file date. Never mix versions 6 and 6.1 (`006` and `061`). |
| [One value per month from random dates](recipes/monthly-series.md) | Median of clear images, fill one month at most, keep the count. |
| [Is the trend real?](recipes/trend-test.md) | Mann-Kendall on yearly values, not on monthly ones. |
| [Autocorrelation rises: a tipping point?](recipes/early-warning.md) | Rule out a change of sensor noise. Variance must rise too. |

<img src="docs/site.png" alt="The site with ten recipes" width="720">

## With an AI assistant

[`SKILL.md`](SKILL.md) has the same rules in one page. Give it to your assistant before it writes code for satellite data.

Made by [Nail Beisekenov](https://nailbeisekenov.com). [MIT license](LICENSE). Found a mistake or want another recipe? Open an [issue](../../issues).

Data: modified Copernicus Sentinel data, Landsat and MODIS courtesy of USGS and NASA, tides from NOAA.
