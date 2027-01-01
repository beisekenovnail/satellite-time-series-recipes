# Why is my Landsat NDVI so low?

Landsat Collection 2 stores reflectance as whole numbers with a scale and an offset. Without them the summer NDVI of this forest is 0.41. The real value is 0.85.

![Why is my Landsat NDVI so low?](landsat-scale-factor.png)

```python
red, nir = df.red * 0.0000275 - 0.2, df.nir08 * 0.0000275 - 0.2
```

Full script: [landsat-scale-factor.py](https://github.com/beisekenovnail/satellite-time-series-recipes/blob/main/recipes/landsat-scale-factor.py)

## Common mistakes

**"NDVI is a ratio, so the scale cancels."** The scale does, the offset of -0.2 does not.

**Using the Collection 1 factor.** It was 0.0001 with no offset. Surface temperature has its own factors: `ST * 0.00341802 + 149.0` gives kelvin.
