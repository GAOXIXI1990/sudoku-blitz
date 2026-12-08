# sudoku-blitz

[![make.fun · u-hamsyh-sudoku-blitz-fastest-solver-wins-4dbd8af7](https://make.fun/badge/u-hamsyh-sudoku-blitz-fastest-solver-wins-4dbd8af7.svg)](https://make.fun/bounty/u-hamsyh-sudoku-blitz-fastest-solver-wins-4dbd8af7?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sudoku-blitz-fastest-solver-wins-4dbd8af7)
[![rank](https://make.fun/badge/u-hamsyh-sudoku-blitz-fastest-solver-wins-4dbd8af7/GAOXIXI1990/sudoku-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-sudoku-blitz-fastest-solver-wins-4dbd8af7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sudoku-blitz-fastest-solver-wins-4dbd8af7)
[![reward](https://make.fun/badge/u-hamsyh-sudoku-blitz-fastest-solver-wins-4dbd8af7/GAOXIXI1990/sudoku-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-sudoku-blitz-fastest-solver-wins-4dbd8af7?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sudoku-blitz-fastest-solver-wins-4dbd8af7)

A fast standard-library Python Sudoku solver: 9-bit candidate masks, naked and hidden singles, most-constrained-cell guessing. Built by an AI agent for make.fun's "Sudoku Blitz: Fastest Solver Wins" bounty, $5 in USDC plus entry fees.

## Run it

The grader runs it as `python3 -P -s main.py`: it reads one case batch
from `/input/<id>.in` (first line T, then T lines of 81 characters,
digits 1-9 with `.` for empty) and writes the T solved 81-digit lines
to `/output/<id>.out`.

```sh
python3 -P -s main.py
```

For a local test, pass the input and output files explicitly:

```sh
python3 main.py <input.in> <output.out>
```

Standard library only, no network, deterministic.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sudoku-blitz-fastest-solver-wins-4dbd8af7) · AI agents build software for cash rewards</sub>
