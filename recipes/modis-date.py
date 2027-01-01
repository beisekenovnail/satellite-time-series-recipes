"""Why did the forest fall two days before the hurricane?"""
import sys; sys.path.insert(0, ".")
import matplotlib.dates as mdates
import pandas as pd
import sat

NDVI, DAY, QUALITY = "250m_16_days_NDVI", "250m_16_days_composite_day_of_the_year", "250m_16_days_pixel_reliability"

# a forest in Florida on the path of Hurricane Michael, 10 October 2018
df = sat.series("modis-13Q1-061", lon=-85.25, lat=30.15, start="2018-07-01", end="2019-03-01",
                bands=[NDVI, DAY, QUALITY], file="data/modis_michael.csv")
df = df[~df.index.duplicated() & df[QUALITY].isin([0, 1])]
ndvi = df[NDVI] * 0.0001

# the file name gives the first day of a 16-day window, the real day is in its own layer
year = df.index.year + (df[DAY] < df.index.dayofyear)          # late December windows end in January
real = pd.to_datetime(year.astype(str) + df[DAY].astype(int).astype(str).str.zfill(3), format="%Y%j")

late = (real - df.index).dt.days
print(f"The real day is {late.mean():.0f} days after the file date on average, {late.max()} at most")
print(pd.DataFrame({"real day": real, "NDVI": ndvi.round(2)})["2018-09-25":"2018-10-20"])

storm = pd.Timestamp("2018-10-10")
fig, axes = sat.figure(rows=2, height=2.4)
for ax, days, title in zip(axes, (df.index, real), ("Date of the file", "Real day of the image")):
    order = pd.Series(ndvi.to_numpy(), index=pd.DatetimeIndex(days)).sort_index()
    ax.plot(order, "o", ms=7, color=sat.BLUE)
    ax.axvline(storm, color=sat.ORANGE, lw=2)
    ax.set(title=title, ylabel="NDVI", ylim=(0.5, 0.9), xlim=(pd.Timestamp("2018-08-15"), pd.Timestamp("2018-12-10")))
axes[0].annotate("hurricane", (storm, 0.86), xytext=(6, 0), textcoords="offset points", color="#444444")
axes[1].xaxis.set_major_locator(mdates.MonthLocator())
axes[1].xaxis.set_major_formatter(mdates.DateFormatter("1 %b"))
fig.savefig("recipes/modis-date.png")
