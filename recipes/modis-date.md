# Why did the forest fall two days before the hurricane?

The date of a MODIS composite is the first day of a 16-day window, not the day of the image. The file of 8 October 2018 shows a forest already damaged by Hurricane Michael, which came on 10 October. The pixel was really seen on 13 October.

![Why did the forest fall two days before the hurricane?](modis-date.png)

```python
year = df.index.year + (df[DAY] < df.index.dayofyear)   # late December windows end in January
real = pd.to_datetime(year.astype(str) + df[DAY].astype(int).astype(str).str.zfill(3), format="%Y%j")
```

Full script: [modis-date.py](https://github.com/beisekenovnail/satellite-time-series-recipes/blob/main/recipes/modis-date.py)

## Common mistakes

**Plotting against the file date.** The real day is 6 days later on average here, and up to 15. This moves the start of spring, fires and storms. The real day is in the layer `composite_day_of_the_year`, and each pixel has its own.

**Losing the new year.** A window that starts on 27 December can have day 10, which is 10 January of the next year.

**Mixing versions 6 and 6.1.** NASA made the whole archive again, and the two versions are not the same. In version 6 the red and near infrared bands of Terra had a [calibration error](https://landweb.modaps.eosdis.nasa.gov/data/userguide/MODIS_Land_C61_Changes.pdf) from January 2012 to February 2017, and the way to choose the best day changed in September 2017. Both can look like a change of the vegetation. Version 6 was [retired in July 2023](https://www.earthdata.nasa.gov/data/catalog/lpcloud-mod13q1-006), so download the old years again and use only files with `061` in the name.
