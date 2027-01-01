# Why does my salt marsh lose vegetation on some dates?

The tide covers it. In this Georgia marsh the summer NDVI is 0.37 when the water is below mean sea level and 0.08 when it is more than 1 m above. Take the water level at the time of each image and keep the low ones.

![Why does my salt marsh lose vegetation on some dates?](tide.png)

```python
level = sat.tide("8670870", "2022-02-01", "2025-12-31",
                 file="data/tide_fort_pulaski.csv.gz")
df["tide"] = sat.at(level, df.index)   # water level at the time of each image
```

Full script: [tide.py](https://github.com/beisekenovnail/satellite-time-series-recipes/blob/main/recipes/tide.py)

## Common mistakes

**Trusting the scene classification.** Of the 14 summer images taken with the water level above 1 m, only 4 are called water. At low tide most good images of this marsh are in class 7, unclassified, so a filter that keeps only classes 4 and 5 throws them away.

**Using a gauge that is far away.** High water arrives later and has another height inside the marsh. Choose the limit from your own plot of NDVI against water level. Gauges: [NOAA](https://tidesandcurrents.noaa.gov/stations.html?type=Water+Levels) in the USA.
