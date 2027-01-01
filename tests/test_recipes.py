"""Runs every recipe on the saved data and checks that the pages say what the scripts print."""
import os
import re
import subprocess
import sys
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).parent.parent
RECIPES = sorted((ROOT / "recipes").glob("*.py"))
OFFLINE = {**os.environ, "HTTPS_PROXY": "http://127.0.0.1:9", "HTTP_PROXY": "http://127.0.0.1:9", "MPLBACKEND": "Agg"}

# numbers that a page quotes, as the script prints them
QUOTED = {
    "sentinel-2-jump-2022": ["0.76 and 0.42", "0.76 and 0.75"],
    "sentinel-2-duplicates": ["144 rows, 115 different images"],
    "landsat-scale-factor": ["raw numbers: 0.41", "reflectance: 0.85"],
    "landsat-7-to-8": ["+0.022", "+0.026", "+0.059"],
    "cloud-mask": ["144 images, 64 clear", "0.61, clear only: 0.76"],
    "tide": ["0.37, more than 1 m above: 0.08"],
    "modis-date": ["6 days", "15 at most", "2018-10-08 2018-10-13"],
    "monthly-series": ["90 clear images, 43 months", "3, filled: 3"],
    "trend-test": ["memory 0.6: false trends in 32% of monthly series, 7% of yearly"],
    "early-warning": ["0.27 before the new satellite, 0.52 after"],
}


def run(path):
    return subprocess.run([sys.executable, path.relative_to(ROOT)], cwd=ROOT, env=OFFLINE, capture_output=True, text=True)


class Recipes(unittest.TestCase):
    def test_every_recipe_runs_and_prints_the_quoted_numbers(self):
        self.assertEqual([p.stem for p in RECIPES], sorted(QUOTED))
        with ThreadPoolExecutor(4) as pool:
            for path, done in zip(RECIPES, pool.map(run, RECIPES)):
                with self.subTest(path.stem):
                    self.assertEqual(done.returncode, 0, done.stderr)
                    for text in QUOTED[path.stem]:
                        self.assertIn(text, done.stdout)

    def test_code_on_the_pages_is_in_the_scripts(self):
        squeeze = lambda s: re.sub(r"\s+", " ", s).strip()
        for path in RECIPES:
            page = path.with_suffix(".md").read_text(encoding="utf-8")
            script = {squeeze(k) for k in path.read_text(encoding="utf-8").splitlines()}
            for line in re.search(r"```python\n(.*?)```", page, re.S).group(1).splitlines():
                self.assertIn(squeeze(line), script, path.stem)

    def test_local_links(self):
        for page in [ROOT / "README.md", ROOT / "index.md", ROOT / "SKILL.md", *(ROOT / "recipes").glob("*.md")]:
            for link in re.findall(r'(?:\]\(|(?:href|src)=")([^)"#]+)', page.read_text(encoding="utf-8")):
                if "://" not in link and not link.startswith("../.."):
                    self.assertTrue((page.parent / link.replace(".html", ".md")).exists(), f"{page.name}: {link}")


if __name__ == "__main__":
    unittest.main()
