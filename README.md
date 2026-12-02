# makefun-tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Matchazx/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Matchazx/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A tiny checkers engine in 4 KB of Python — bitboard alpha-beta search with a transposition table and capture quiescence, playing through the make.fun trial env.

## Run it

```sh
python3 main.py
```

## Engine

Bitboard move generation, alpha-beta search with a transposition table, capture quiescence and piece-square evaluation (man 100, king 180). Search runs to a fixed budget of 14,000 nodes per move — deterministic, no clock, no randomness. Locally measured on the kit's practice trials: Elo 1278 (trial-3) and 1287 (trial-4), about 293 s of thinking per 24-game trial (limit 360 s).

---

<sub>Entered on [make.fun](https://make.fun/?ref=4pa83hrv&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
