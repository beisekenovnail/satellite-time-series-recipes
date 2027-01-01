# Autocorrelation is rising. Is the ecosystem close to a tipping point?

Check first that the satellite did not change. Noise hides autocorrelation, so a better sensor makes it rise. In this simulation the ecosystem is stable all the time, but the autocorrelation goes from 0.27 to 0.52 after a less noisy satellite arrives.

![Autocorrelation is rising. Is the ecosystem close to a tipping point?](early-warning.png)

```python
seen = pd.Series(ecosystem + noise * rng.normal(size=MONTHS), index=time)
ac1.append(seen.rolling(WINDOW).corr(seen.shift(1)))
variance.append(seen.rolling(WINDOW).var())
```

Full script: [early-warning.py](https://github.com/beisekenovnail/satellite-time-series-recipes/blob/main/recipes/early-warning.py)

## Common mistakes

**Looking at one indicator.** Before a real transition the variance should usually rise together with the autocorrelation. Here it falls, and that gives the sensor away.

**Smoothing or filling gaps before the analysis.** Both raise the autocorrelation. If the share of filled months changes with time, you get a trend from nothing. More in [Smith et al. 2023](https://doi.org/10.5194/esd-14-173-2023).
