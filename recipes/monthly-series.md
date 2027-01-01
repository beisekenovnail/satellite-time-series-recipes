# How do I get one value per month from images at random dates?

Take the median of the clear images of each month, then fill only short gaps. Here 90 images give 43 months, and 3 empty months are filled.

![How do I get one value per month from images at random dates?](monthly-series.png)

```python
month = ndvi.resample("MS").median()   # the median forgives one missed cloud
count = ndvi.resample("MS").size()
filled = month.interpolate(limit=1, limit_area="inside")   # fills one month, never the ends
```

Full script: [monthly-series.py](https://github.com/beisekenovnail/satellite-time-series-recipes/blob/main/recipes/monthly-series.py)

## Common mistakes

**Filling long gaps.** A straight line over four cloudy months is not data. It also makes the series smoother, which changes every statistic that depends on neighbouring values.

**Not keeping the count.** Save the number of images next to each value. Months with one image are noisier, and early years often have more of them.
