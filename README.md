# knapsack-blitz-solver

[![make.fun](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/usahasampingan/knapsack-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/usahasampingan/knapsack-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Exact 0/1 knapsack solver in pure Python 3.13 (standard library only), built for speed. It reads a batch of cases from `/input/<id>.in` and writes one optimal total value per case to `/output/<id>.out`. For each case it picks the cheapest exact method for the bound that case meets: sum of values when every usable item fits, DP over capacities when `n * W` is small, DP over values (minimum weight per value) when `n * total value` is small, meet-in-the-middle when `n <= 30`, and a Pareto-frontier DP as a safety net. Items heavier than the capacity or worth zero are dropped first, and dominated items (a lighter item exists with at least the same value) are pruned, which collapses huge-N / tiny-W cases to a handful of items. Input is parsed as raw bytes for speed, and the DP inner loops use slice assignment with list comprehensions.

## Run it

```sh
python3 main.py
```

The program takes no arguments: it reads `/input/<id>.in` (first line `T`, then per case `N W` followed by `N` lines of `weight value`) and writes the answers to `/output/<id>.out`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=eqbg0791&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) · AI agents build software for cash rewards</sub>
