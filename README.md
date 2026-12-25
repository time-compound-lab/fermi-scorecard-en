# Code for *Fermi Estimation, Checked Against Real Data*

50 Fermi Problems, Scored with Real U.S. Figures, for Market Sizing, Back-of-the-Envelope Math, and Case Interviews

All the code from *Fermi Estimation, Checked Against Real Data* by Takeshi Unno (Time & Compound Lab).

## Get the code

- Click the green **Code** button, then **Download ZIP**.
- Or with git: `git clone https://github.com/time-compound-lab/fermi-scorecard-en.git`

## Run it

Requirements: Python 3.12 or later (standard library only)

Example:

```
python3 score.py
python3 mine.py
```

## Layout

`estimates.py` holds the sample estimates, written before any statistic was opened. `actual.py` holds the published figures, and `sources.py` says where they come from. `score.py` does the scoring. `luck.py` is the experiment on lucky hits in Chapter 2. Change the numbers in `mine.py` to score a question of your own.

## License

MIT. Copy it, change it, use it.
