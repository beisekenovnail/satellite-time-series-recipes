"""Is my trend real?"""
import sys; sys.path.insert(0, ".")
import numpy as np
from scipy.stats import kendalltau
from scipy.signal import lfilter
import sat

rng = np.random.default_rng(1)
YEARS, TIMES = 20, 2000


def no_trend(memory):
    """Monthly values that have no trend. Each month remembers a part of the month before."""
    x = lfilter([1], [1, -memory], rng.normal(size=YEARS * 12 + 200))
    return x[200:]


def significant(x):
    return kendalltau(np.arange(x.size), x).pvalue < 0.05          # Mann-Kendall test


memory = [0, 0.3, 0.6, 0.8]
monthly, yearly = [], []
for m in memory:
    series = [no_trend(m) for _ in range(TIMES)]
    monthly.append(100 * np.mean([significant(x) for x in series]))
    yearly.append(100 * np.mean([significant(x.reshape(YEARS, 12).mean(axis=1)) for x in series]))
    print(f"memory {m}: false trends in {monthly[-1]:.0f}% of monthly series, {yearly[-1]:.0f}% of yearly series")

at = np.arange(len(memory))
fig, ax = sat.figure()
ax.bar(at - 0.19, monthly, width=0.36, color=sat.ORANGE, label="test on monthly values")
ax.bar(at + 0.19, yearly, width=0.36, color=sat.BLUE, label="test on yearly means")
ax.axhline(5, color="#444444", lw=1, ls="--")
ax.annotate("expected 5%", (-0.45, 5), xytext=(0, 4), textcoords="offset points", fontsize=9, color="#444444")
ax.set(title="Significant trends found where there is no trend", ylabel="% of series", xticks=at, xticklabels=memory,
       xlabel="correlation of each month with the month before")
ax.legend(loc="upper left")
fig.savefig("recipes/trend-test.png")
