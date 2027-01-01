"""Why is the same Sentinel-2 image in my series twice?"""
import sys; sys.path.insert(0, ".")
import sat

df = sat.series("sentinel-2-l2a", lon=-83.40, lat=30.60, start="2020-06-01", end="2023-12-31",
                bands=["B04", "B08", "SCL"], max_cloud=40, file="data/s2_forest.csv")

one = df.sort_values("image")                         # the name ends with the processing date
one = one[~one.index.duplicated(keep="last")].sort_index()

print(f"{len(df)} rows, {len(one)} different images")
twice = df[df.index.duplicated(keep=False)]
print(twice[["baseline", "B04", "B08"]].head(4))

rows, images = df.groupby(df.index.year).size(), one.groupby(one.index.year).size()
fig, ax = sat.figure(height=3)
ax.bar(rows.index, rows, width=0.5, color=sat.ORANGE, label="repeated")
ax.bar(images.index, images, width=0.5, color=sat.BLUE, label="different images")
ax.set(title="Rows in the download", xticks=rows.index)
ax.legend(loc="upper left")
fig.savefig("recipes/sentinel-2-duplicates.png")
