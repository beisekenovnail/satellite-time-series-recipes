"""Which pixels should I throw away?"""
import sys; sys.path.insert(0, ".")
import sat

df = sat.series("sentinel-2-l2a", lon=-83.40, lat=30.60, start="2023-01-01", end="2024-12-31",
                bands=["B04", "B08", "SCL"], file="data/s2_forest_all.csv")
df = df[~df.index.duplicated(keep="last")]
red, nir = df.B04 - 1000, df.B08 - 1000
df["ndvi"] = (nir - red) / (nir + red)

clear = df.SCL.isin([4, 5])                           # 4 vegetation, 5 bare soil (add 6, water, for wet places)
print(f"{len(df)} images, {clear.sum()} clear")
print(f"Median NDVI, all images: {df.ndvi.median():.2f}, clear only: {df.ndvi[clear].median():.2f}")

fig, ax = sat.figure()
ax.plot(df.ndvi[~clear], "o", ms=4, color=sat.ORANGE, label="cloud, shadow, haze")
ax.plot(df.ndvi[clear], "o-", ms=4, lw=1.5, color=sat.BLUE, label="clear")
ax.set(title="Forest, every image of two years", ylabel="NDVI", ylim=(-0.2, 1.1))
ax.legend(loc="lower left", ncols=2)
fig.savefig("recipes/cloud-mask.png")
