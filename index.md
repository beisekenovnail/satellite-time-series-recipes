# Satellite time series recipes

Ten short answers to problems that spoil Sentinel-2, Landsat and MODIS series. Each has a picture from real or simulated data, tested Python code and the common mistakes.

<ul class="cards">
<li><a href="recipes/sentinel-2-jump-2022.html"><img src="recipes/sentinel-2-jump-2022.png" alt=""><span>Sentinel-2 values jump in January 2022</span></a></li>
<li><a href="recipes/sentinel-2-duplicates.html"><img src="recipes/sentinel-2-duplicates.png" alt=""><span>The same Sentinel-2 image comes twice</span></a></li>
<li><a href="recipes/landsat-scale-factor.html"><img src="recipes/landsat-scale-factor.png" alt=""><span>Landsat NDVI is too low</span></a></li>
<li><a href="recipes/landsat-7-to-8.html"><img src="recipes/landsat-7-to-8.png" alt=""><span>Landsat 7 and 8 do not agree</span></a></li>
<li><a href="recipes/cloud-mask.html"><img src="recipes/cloud-mask.png" alt=""><span>Which pixels to throw away</span></a></li>
<li><a href="recipes/tide.html"><img src="recipes/tide.png" alt=""><span>A salt marsh loses vegetation on some dates</span></a></li>
<li><a href="recipes/modis-date.html"><img src="recipes/modis-date.png" alt=""><span>MODIS shows the damage before the hurricane</span></a></li>
<li><a href="recipes/monthly-series.html"><img src="recipes/monthly-series.png" alt=""><span>One value per month from random dates</span></a></li>
<li><a href="recipes/trend-test.html"><img src="recipes/trend-test.png" alt=""><span>Is the trend real?</span></a></li>
<li><a href="recipes/early-warning.html"><img src="recipes/early-warning.png" alt=""><span>Autocorrelation rises: a tipping point?</span></a></li>
</ul>

## Run it for your own place

```bash
git clone https://github.com/beisekenovnail/satellite-time-series-recipes
cd satellite-time-series-recipes
pip install -r requirements.txt
python recipes/tide.py
```

Then change `lon` and `lat` in the script. The data comes from [Planetary Computer](https://planetarycomputer.microsoft.com) and [NOAA](https://tidesandcurrents.noaa.gov), no account needed.
