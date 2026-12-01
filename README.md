[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/liukolon-lang/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/liukolon-lang/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers

A checkers (8x8 English draughts) engine in a single Python file of at most
4,096 bytes, built for the make.fun tiny-checkers-01 bounty.

`main.py` is the whole engine: standard library only, deterministic
(fixed node budget, no clock, no randomness). It talks to the game
environment at `MAKEFUN_ENV_URL` (`POST /game`, `POST /move`), generates
all legal moves itself (captures compulsory, multi-jumps, crowning stops
a jump), and chooses moves with iterative-deepening alpha-beta search,
a transposition table and capture quiescence over a piece-square
evaluation.

Move generation verified against the standard perft counts
7 / 49 / 302 / 1469 / 7361 / 36768 / 179740.
