"""Why does my salt marsh lose vegetation on some dates?"""
import sys; sys.path.insert(0, ".")
import sat

# a salt marsh in Georgia, USA, 6 km from the Fort Pulaski tide gauge
df = sat.series("sentinel-2-l2a", lon=-80.95, lat=32.00, start="2022-02-01", end="2025-12-31",
                bands=["B04", "B08", "SCL"], max_cloud=30, file="data/s2_marsh.csv")
df = df[~df.index.duplicated(keep="last") & ~df.SCL.isin([0, 1, 3, 8, 9, 10, 11])]   # no cloud or shadow
red, nir = df.B04 - 1000, df.B08 - 1000
df["ndvi"] = (nir - red) / (nir + red)

level = sat.tide("8670870", "2022-02-01", "2025-12-31",
                 file="data/tide_fort_pulaski.csv.gz")
df["tide"] = sat.at(level, df.index)                  # water level at the time of each image

summer = df[df.index.month.isin(range(6, 11))]
low = summer[summer.tide < 0]
print(f"Correlation of NDVI with the tide, June-October: {summer.ndvi.corr(summer.tide):.2f}")
print(f"NDVI below mean sea level: {low.ndvi.median():.2f}, more than 1 m above: {summer[summer.tide > 1].ndvi.median():.2f}")
print(f"Spread of NDVI (SD), all images: {summer.ndvi.std():.2f}, low tide only: {low.ndvi.std():.2f}")

fig, ax = sat.figure()
ax.axvspan(summer.tide.min() - 0.1, 0, color=sat.BLUE, alpha=0.07, lw=0)
ax.plot(summer.tide, summer.ndvi, "o", ms=5, color=sat.BLUE)
ax.text(summer.tide.min() - 0.05, 0.5, "keep these", color="#444444")
ax.set(title="The same marsh in summer: high water hides the plants", xlabel="water level at the time of the image, m above mean sea level",
       ylabel="NDVI", ylim=(-0.15, 0.55), xlim=(summer.tide.min() - 0.1, None))
fig.savefig("recipes/tide.png")
