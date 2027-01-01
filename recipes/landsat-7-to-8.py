"""Did the vegetation change, or did the satellite?"""
import sys; sys.path.insert(0, ".")
import numpy as np
import pandas as pd
import sat

places = {"missouri": (-91.2, 37.0), "north_carolina": (-83.43, 35.06), "georgia": (-83.40, 30.60)}

fig, ax = sat.figure(height=3.2)
for row, (name, (lon, lat)) in enumerate(places.items()):
    df = sat.series("landsat-c2-l2", lon, lat, "2013-04-01", "2021-12-31",
                    bands=["red", "nir08", "qa_pixel"], max_cloud=30, file=f"data/landsat_{name}.csv")
    df = df[(df.qa_pixel.astype(int) & 0b11111) == 0]
    red, nir = df.red * 0.0000275 - 0.2, df.nir08 * 0.0000275 - 0.2
    df = df.assign(ndvi=(nir - red) / (nir + red))[red.between(0, 0.3)]

    # pairs of images taken at most 8 days apart
    l7, l8 = (df.loc[df.satellite == s, ["ndvi"]] for s in ("landsat-7", "landsat-8"))
    pairs = pd.merge_asof(l7, l8, on="time", direction="nearest", tolerance=pd.Timedelta("8D"), suffixes=("_7", "_8")).dropna()
    diff = (pairs.ndvi_8 - pairs.ndvi_7).to_numpy()

    rng = np.random.default_rng(0)
    low, high = np.percentile([np.median(rng.choice(diff, diff.size)) for _ in range(5000)], [2.5, 97.5])
    print(f"{name:15s} {diff.size} pairs, Landsat 8 minus Landsat 7: {np.median(diff):+.3f} ({low:+.3f} to {high:+.3f})")
    ax.plot([low, high], [row, row], lw=2, color=sat.BLUE)
    ax.plot(np.median(diff), row, "o", ms=9, color=sat.BLUE)

ax.axvline(0, color=sat.GREY, lw=1)
ax.grid(axis="y", visible=False)
ax.set(title="NDVI, Landsat 8 minus Landsat 7, same place and same week", yticks=range(3),
       yticklabels=[n.replace("_", " ").title() for n in places], ylim=(-0.6, 2.6), xlabel="median difference and its 95% range")
fig.savefig("recipes/landsat-7-to-8.png")
