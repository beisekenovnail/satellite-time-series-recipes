# Why is the same Sentinel-2 image in my series twice?

ESA processes old images again, and some archives keep both versions. Here 144 rows are only 115 different images, and nearly all repeats are in 2022 and 2023. Keep the version with the latest processing date.

![Why is the same Sentinel-2 image in my series twice?](sentinel-2-duplicates.png)

```python
one = df.sort_values("image")   # the name ends with the processing date
one = one[~one.index.duplicated(keep="last")].sort_index()
```

Full script: [sentinel-2-duplicates.py](https://github.com/beisekenovnail/satellite-time-series-recipes/blob/main/recipes/sentinel-2-duplicates.py)

## Common mistakes

**Leaving the repeats in.** They give some dates double weight in every mean and trend, and they make the number of images grow in the years that were processed again. The two versions are also slightly different, so `drop_duplicates()` on the values does not find them. Compare the acquisition time.
