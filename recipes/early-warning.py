"""Autocorrelation is rising. Is the ecosystem close to a tipping point?"""
import sys; sys.path.insert(0, ".")
import numpy as np
import pandas as pd
from scipy.signal import lfilter
import sat

rng = np.random.default_rng(3)
MONTHS, WINDOW, TIMES = 480, 120, 300

time = pd.date_range("1985-01-01", periods=MONTHS, freq="MS")
noise = np.where(time.year < 2013, 1.0, 0.3)          # an old noisy satellite, then a better one

ac1, variance = [], []
for _ in range(TIMES):
    ecosystem = lfilter([1], [1, -0.6], rng.normal(size=MONTHS + 200))[200:] * 0.8   # stable: nothing changes
    seen = pd.Series(ecosystem + noise * rng.normal(size=MONTHS), index=time)
    ac1.append(seen.rolling(WINDOW).corr(seen.shift(1)))
    variance.append(seen.rolling(WINDOW).var())
ac1, variance = (pd.concat(k, axis=1).mean(axis=1) for k in (ac1, variance))

print(f"Autocorrelation: {ac1['2012-12-01']:.2f} before the new satellite, {ac1.iloc[-1]:.2f} after")
print(f"Variance:        {variance['2012-12-01']:.2f} before the new satellite, {variance.iloc[-1]:.2f} after")

fig, axes = sat.figure(rows=2, height=2.3)
for ax, line, title in zip(axes, (ac1, variance), ("Autocorrelation rises like a warning", "Variance falls: a real warning would raise it too")):
    ax.plot(line, lw=2, color=sat.BLUE)
    ax.axvline(pd.Timestamp("2013-01-01"), color=sat.ORANGE, lw=2)
    ax.set_title(title)
axes[0].annotate("new satellite", (pd.Timestamp("2013-01-01"), ac1.max()), xytext=(-6, -4), textcoords="offset points", ha="right", color="#444444")
axes[1].set_xlabel("end of a 10-year window")
fig.savefig("recipes/early-warning.png")
