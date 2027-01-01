# Is my trend real?

Test yearly values, not monthly ones. Each month resembles the month before, and the usual Mann-Kendall test does not know that. In series made without any trend it still finds one in 32% of cases at a correlation of 0.6. With yearly means it is 7%, close to the expected 5%.

![Is my trend real?](trend-test.png)

```python
def significant(x):
    return kendalltau(np.arange(x.size), x).pvalue < 0.05   # Mann-Kendall test
```

Full script: [trend-test.py](https://github.com/beisekenovnail/satellite-time-series-recipes/blob/main/recipes/trend-test.py)

## Common mistakes

**Thousands of points, so p < 0.001.** More images per year do not add more years. A test for every pixel of a map has the same problem many times over.

If the yearly values are still correlated, use a corrected test, for example `hamed_rao_modification_test` in [pyMannKendall](https://github.com/mmhs013/pyMannKendall). Report the slope with its range, not only the p value.
