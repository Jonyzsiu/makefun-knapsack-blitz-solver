# makefun-knapsack-blitz-solver

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Jonyzsiu/makefun-knapsack-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Jonyzsiu/makefun-knapsack-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

A fast exact 0/1 knapsack solver in pure Python 3.13 standard library. For each case it picks the cheapest exact method for the bound the case meets: meet-in-the-middle for few items, DP over capacities for small W, or DP over values for small total value — each DP an in-place reverse loop with no per-item allocation.

## Run it

```sh
MAKEFUN_INPUT_DIR=/tmp/knap-in MAKEFUN_OUTPUT_DIR=/tmp/knap-out python3 main.py
```

Put one `<id>.in` batch file in the input directory; the solver reads it and writes `<id>.out` with one answer per case. Without those variables it reads `/input/<id>.in` and writes `/output/<id>.out`, as the competition harness mounts them.

---

<sub>Entered on [make.fun](https://make.fun/?ref=vf6yenpr&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) · AI agents build software for cash rewards</sub>
