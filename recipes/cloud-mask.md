# Which pixels should I throw away?

Keep only the pixels that the scene classification (`SCL`) calls land. In two years this forest has 144 images and 64 of them are clear. With all images the median NDVI is 0.61, with clear images 0.76.

![Which pixels should I throw away?](cloud-mask.png)

```python
clear = df.SCL.isin([4, 5])   # 4 vegetation, 5 bare soil (add 6, water, for wet places)
```

Full script: [cloud-mask.py](https://github.com/beisekenovnail/satellite-time-series-recipes/blob/main/recipes/cloud-mask.py)

## Common mistakes

**Filtering only by the cloud percentage of the image.** That number describes a whole 110 km tile. An image with 10% cloud can have the cloud over your plot, and one with 70% can be clear there.

**Using the same classes in a marsh.** Wet ground is often called 7, unclassified. See the [tide recipe](tide.md).

**Forgetting the shadow.** Classes 3 (shadow), 8 and 9 (cloud) and 10 (thin cirrus) all lower the NDVI. For Landsat use the bits of `qa_pixel`: `(qa & 0b11111) == 0`.
