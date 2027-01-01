"""Satellite time series of one pixel, without an account or a key.

    import sat
    df = sat.series("sentinel-2-l2a", lon=-81.28, lat=31.45, start="2021-01-01", end="2022-12-31",
                    bands=["B04", "B08", "SCL"])

Add file="my_site.csv" to keep the download: the next run reads the file.

Data: Microsoft Planetary Computer (satellites) and NOAA CO-OPS (tide gauges).
"""
import gzip
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pandas as pd
import requests

STAC = "https://planetarycomputer.microsoft.com/api/stac/v1/search"
POINT = "https://planetarycomputer.microsoft.com/api/data/v1/item/point/{lon},{lat}"
TIDES = "https://api.tidesandcurrents.noaa.gov/api/prod/datagetter"


def _ask(method, url, **kw):
    for attempt in range(5):
        try:
            r = requests.request(method, url, timeout=60, **kw)
            if r.status_code < 500 and r.status_code != 429:
                r.raise_for_status()
                return r.json()
        except (requests.ConnectionError, requests.Timeout):
            pass
        time.sleep(2 ** attempt)
    raise RuntimeError(f"{url.split('/')[2]} does not answer now. Try again later.")


def _open(file, mode):
    return gzip.open(file, mode + "t") if str(file).endswith(".gz") else open(file, mode, newline="")


def _save(df, file, request):
    Path(file).parent.mkdir(parents=True, exist_ok=True)
    with _open(file, "w") as f:
        f.write(f"# {request}\n")
        df.to_csv(f)


def _load(file, request):
    """The saved download, if the file was made by the same request."""
    if not file or not Path(file).exists():
        return None
    with _open(file, "r") as f:
        if f.readline().strip() != f"# {request}":
            return None
        return pd.read_csv(f, index_col="time", parse_dates=True, dtype={"baseline": str})


def images(collection, lon, lat, start, end, max_cloud=None):
    """List of the images over the point (STAC items)."""
    body = {"collections": [collection], "intersects": {"type": "Point", "coordinates": [lon, lat]},
            "datetime": f"{start}/{end}", "limit": 250}
    if max_cloud is not None:
        body["query"] = {"eo:cloud_cover": {"lt": max_cloud}}
    found, url = [], STAC
    while url:
        page = _ask("POST", url, json=body)
        found += page["features"]
        following = [k for k in page["links"] if k["rel"] == "next"]
        url, body = (following[0]["href"], following[0].get("body", body)) if following else (None, None)
    return found


def series(collection, lon, lat, start, end, bands, max_cloud=None, file=None):
    """Raw pixel values, one row per image, UTC. Images without data at the point are left out."""
    request = f"{collection} lon={lon} lat={lat} {start}/{end} {','.join(bands)} max_cloud={max_cloud}"
    saved = _load(file, request)
    if saved is not None:
        return saved

    def one(item):
        p = item["properties"]
        try:
            v = _ask("GET", POINT.format(lon=lon, lat=lat), params={"collection": collection, "item": item["id"], "assets": bands})
        except requests.HTTPError:      # the point is outside this image, or the file is broken
            return None
        except RuntimeError:            # the service is busy
            missed.append(item["id"])
            return None
        when = pd.Timestamp(p.get("datetime") or p["start_datetime"]).tz_convert(None)
        return {"time": when, **dict(zip(bands, v["values"])), "satellite": p.get("platform"),
                "baseline": p.get("s2:processing_baseline"), "image": item["id"]}

    missed = []
    with ThreadPoolExecutor(8) as pool:
        rows = [r for r in pool.map(one, images(collection, lon, lat, start, end, max_cloud)) if r]
    if missed:
        print(f"The service was busy and {len(missed)} images are missing. Run again later for the full series.")
    if not rows:
        raise ValueError("No images for this place and time")
    df = pd.DataFrame(rows).dropna(subset=bands, how="any").set_index("time").sort_index()
    df = df.dropna(axis=1, how="all")
    if file and not missed:
        _save(df, file, request)
    return df


def tide(station, start, end, datum="MSL", file=None):
    """Hourly water level of a NOAA tide gauge in metres, UTC."""
    request = f"tide gauge {station} {start}/{end} {datum}"
    saved = _load(file, request)
    if saved is not None:
        return saved["level_m"]

    parts = []
    for a in pd.date_range(start, end, freq="YS").union([pd.Timestamp(start)]):
        b = min(pd.Timestamp(a.year, 12, 31), pd.Timestamp(end))
        d = _ask("GET", TIDES, params={"station": station, "product": "hourly_height", "datum": datum, "units": "metric",
                                       "time_zone": "gmt", "format": "json", "begin_date": f"{a:%Y%m%d}", "end_date": f"{b:%Y%m%d}"})
        parts += d.get("data", [])
    s = pd.Series({pd.Timestamp(r["t"]): pd.to_numeric(r["v"], errors="coerce") for r in parts}, dtype=float).sort_index().rename("level_m").rename_axis("time")
    if file:
        _save(s, file, request)
    return s


def at(series, times):
    """Values of an hourly record at the image times (linear interpolation)."""
    s = series.dropna()
    return s.reindex(s.index.union(times)).interpolate("time").reindex(times)


def figure(rows=1, height=3.6):
    """An empty chart in the style of the recipes."""
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 11, "font.family": "sans-serif", "axes.spines.top": False, "axes.spines.right": False,
                         "axes.edgecolor": "#9aa0a6", "axes.labelcolor": "#444444", "xtick.color": "#444444", "ytick.color": "#444444",
                         "axes.grid": True, "axes.grid.axis": "y", "grid.color": "#e6e8eb", "axes.axisbelow": True,
                         "axes.titlesize": 12, "axes.titleweight": "bold", "axes.titlelocation": "left", "legend.frameon": False, "savefig.dpi": 160})
    return plt.subplots(rows, 1, figsize=(8, height * rows), sharex=rows > 1, layout="constrained")


BLUE, ORANGE, GREY = "#257de0", "#f47230", "#9aa0a6"
