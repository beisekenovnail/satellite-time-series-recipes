"""Why is my Landsat NDVI so low?"""
import sys; sys.path.insert(0, ".")
import sat

# a forest in Missouri, USA
df = sat.series("landsat-c2-l2", lon=-91.2, lat=37.0, start="2013-04-01", end="2021-12-31",
                bands=["red", "nir08", "qa_pixel"], max_cloud=30, file="data/landsat_missouri.csv")
df = df[(df.qa_pixel.astype(int) & 0b11111) == 0]     # no fill, cloud, cirrus or shadow

red, nir = df.red * 0.0000275 - 0.2, df.nir08 * 0.0000275 - 0.2

raw = (df.nir08 - df.red) / (df.nir08 + df.red)
fixed = (nir - red) / (nir + red)

summer = df.index.month.isin([6, 7, 8])
print(f"Summer NDVI from raw numbers: {raw[summer].median():.2f}")
print(f"Summer NDVI from reflectance: {fixed[summer].median():.2f}")

fig, ax = sat.figure()
ax.plot(raw, "o", ms=4, color=sat.ORANGE, label="raw numbers")
ax.plot(fixed, "o", ms=4, color=sat.BLUE, label="reflectance")
ax.set(title="Forest, the same images", ylabel="NDVI", ylim=(-0.05, 1.15), yticks=[0, .25, .5, .75, 1])
ax.legend(loc="upper left", ncols=2)
fig.savefig("recipes/landsat-scale-factor.png")
