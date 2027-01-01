"""How do I get one value per month from images at random dates?"""
import sys; sys.path.insert(0, ".")
import pandas as pd
import sat

df = sat.series("sentinel-2-l2a", lon=-83.40, lat=30.60, start="2020-06-01", end="2023-12-31",
                bands=["B04", "B08", "SCL"], max_cloud=40, file="data/s2_forest.csv")
df = df[df.SCL.isin([4, 5]) & ~df.index.duplicated(keep="last")]
offset = (df.baseline.astype(float) >= 4) * 1000
red, nir = df.B04 - offset, df.B08 - offset
ndvi = (nir - red) / (nir + red)

month = ndvi.resample("MS").median()                  # the median forgives one missed cloud
count = ndvi.resample("MS").size()
filled = month.interpolate(limit=1, limit_area="inside")   # fills one month, never the ends
gap = month.isna().groupby(month.notna().cumsum()).transform("sum")
filled[month.isna() & (gap > 1)] = float("nan")       # a longer gap stays empty

print(f"{len(ndvi)} clear images, {len(month)} months")
print(f"Months without an image: {(count == 0).sum()}, filled: {(filled.notna() & month.isna()).sum()}")

middle = lambda s: s.set_axis(s.index + pd.Timedelta("15D"))      # draw at mid-month
fig, ax = sat.figure()
ax.plot(ndvi, "o", ms=4, color=sat.GREY, label="images")
ax.plot(middle(filled), "o-", ms=6, lw=2, color=sat.BLUE, label="one value per month")
only = filled[filled.notna() & month.isna()]
ax.plot(middle(only), "o", ms=6, mfc="white", mew=1.5, color=sat.BLUE, label="filled")
ax.set(title="Forest, Sentinel-2", ylabel="NDVI", ylim=(0.3, 1))
ax.legend(loc="lower left", ncols=3)
fig.savefig("recipes/monthly-series.png")
