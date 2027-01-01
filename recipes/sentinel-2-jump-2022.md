# Why do Sentinel-2 values jump in January 2022?

The format changed, not the land. Since processing baseline 04.00 (25 January 2022) every band has 1000 added to it. Subtract it before you compute anything. In this forest the NDVI falls from 0.76 to 0.42 with raw values and stays at 0.75 after the correction.

![Why do Sentinel-2 values jump in January 2022?](sentinel-2-jump-2022.png)

```python
offset = (df.baseline.astype(float) >= 4) * 1000   # look at the baseline, not at the date
red, nir = (df.B04 - offset) / 10000, (df.B08 - offset) / 10000
```

Full script: [sentinel-2-jump-2022.py](https://github.com/beisekenovnail/satellite-time-series-recipes/blob/main/recipes/sentinel-2-jump-2022.py)

## Common mistakes

**Correcting by date.** Old images are being processed again with new baselines, so an image from 2018 can also have the offset. Read `s2:processing_baseline` of each image.

**Correcting twice.** Planetary Computer, used here, keeps the original values. `COPERNICUS/S2_SR_HARMONIZED` in Earth Engine has the offset removed. So has Earth Search on AWS: in four images checked from 2022 the 1000 was already gone, although the metadata still lists `offset: -0.1`.
