# Did the vegetation change, or did the satellite?

Landsat 8 sees slightly greener vegetation than Landsat 7. At three places in the eastern USA its NDVI is higher by 0.02 to 0.06 within 8 days. A series that moves from one satellite to the other rises by that much with no change on the ground.

![Did the vegetation change, or did the satellite?](landsat-7-to-8.png)

```python
# pairs of images taken at most 8 days apart
pairs = pd.merge_asof(l7, l8, on="time", direction="nearest", tolerance=pd.Timedelta("8D"), suffixes=("_7", "_8")).dropna()
diff = (pairs.ndvi_8 - pairs.ndvi_7).to_numpy()
```

Full script: [landsat-7-to-8.py](https://github.com/beisekenovnail/satellite-time-series-recipes/blob/main/recipes/landsat-7-to-8.py)

## Common mistakes

**Taking the correction from a paper without a check.** The well known equations of [Roy et al. 2016](https://doi.org/10.1016/j.rse.2015.12.024) were made from older versions of the data, over the USA. Measure the difference at your own site from pairs like these, then correct one satellite or report the size of the effect.
