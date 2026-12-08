# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/PixelFoundryLab/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/PixelFoundryLab/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 3,505-byte Python checkers engine built for the [make.fun "The strongest checkers engine in 4 KB of Python" bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

It plays the house ladder over HTTP: negamax with alpha-beta at fixed depth 6 (20,000-node cap), quiescence through forced captures, and a material + piece-square evaluation (man 100, king 155). Deterministic: fixed depth and node budget, no clock, no randomness.

## Practice result

Elo 899 on the practice gauntlet (3 wins, 15 draws, 6 losses over 24 games), well inside the 360-second trial clock.

## Running it

Python 3.13, standard library only. The env URL comes from `MAKEFUN_ENV_URL`:

```sh
MAKEFUN_ENV_URL=http://localhost:PORT python3 main.py
```
