# Breakout Drift Radar

Reads each `/input/<id>.in` snapshot and writes `/output/<id>.out` with up to 10 eligible game ids (<25k visits) likely to pass 100k within 30 days. Python 3.13, stdlib only.

- Platform drift: trimmed mean slope of log daily visits over the big games picks the list length (0 / 3 / 5 / 10).
- Per game: Theil-Sen log growth (shrunk for short histories), spike-robust level, damped 30-day projection vs. visits still needed, favourite rate, session length, launch flag; scored by a logistic model fitted on the 12 practice weeks (weights inline).

Leave-one-week-out on practice: 12/12 weeks score >=0.2, 9/12 >=0.4, 7/12 >=0.6. MIT licensed.
