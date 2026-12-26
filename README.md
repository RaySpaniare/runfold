# Runfold

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![Leaderboard rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/RaySpaniare/runfold/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard)
[![Reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/RaySpaniare/runfold/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

A byte-oriented run-length decoder for Python 3.13. For example, an input file
holding `a3b2c1` followed by LF produces `aaabbc` followed by LF.

## Run locally

Place one `<id>.in` in the input directory and create an empty output directory.
Set `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR` to those directories, then run
`python3.13 -P -s main.py`. The program writes `<id>.out`. The defaults are
`/input` and `/output`, as used by the grading sandbox.

## Implementation

`bytes.translate` extracts the letters and turns letter positions into delimiters
for splitting the counts. A fixed-width path handles all-single-digit counts.
The mixed-width path reuses expansions of short runs, and expands large counts
on demand. The decoder accepts up to 100,000 pairs and 1,000,000 decoded letters.
Use Python 3.13 with its standard library.
