"""Why do Sentinel-2 values jump in January 2022?"""
import sys; sys.path.insert(0, ".")
import sat

# a forest in Georgia, USA
df = sat.series("sentinel-2-l2a", lon=-83.40, lat=30.60, start="2020-06-01", end="2023-12-31",
                bands=["B04", "B08", "SCL"], max_cloud=40, file="data/s2_forest.csv")
df = df[df.SCL.isin([4, 5])]                          # clear land only
df = df[~df.index.duplicated(keep="last")]            # one version of each image

offset = (df.baseline.astype(float) >= 4) * 1000      # look at the baseline, not at the date
red, nir = (df.B04 - offset) / 10000, (df.B08 - offset) / 10000

raw = (df.B08 - df.B04) / (df.B08 + df.B04)
fixed = (nir - red) / (nir + red)

old = df.baseline.astype(float) < 4
print(f"NDVI before and after the change, raw:   {raw[old].median():.2f} and {raw[~old].median():.2f}")
print(f"NDVI before and after the change, fixed: {fixed[old].median():.2f} and {fixed[~old].median():.2f}")

fig, ax = sat.figure()
ax.plot(raw, "o", ms=4, color=sat.ORANGE, label="raw values")
ax.plot(fixed, "o", ms=4, color=sat.BLUE, label="offset removed")
ax.set(title="Forest: the drop is not real", ylabel="NDVI", ylim=(0, 1))
ax.legend(loc="lower left", ncols=2)
fig.savefig("recipes/sentinel-2-jump-2022.png")
