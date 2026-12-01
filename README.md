# Tiny Checkers

English draughts (8x8 checkers) engine in at most 4,096 bytes of Python 3.13, standard library only, for the make.fun bounty.

- `main.py` is the whole engine: a negamax alpha-beta search deepened one ply at a time to depth 8, capped at 120,000 nodes per move, compulsory capture with free choice, crowning ends the move, 40-ply no-capture draw and 400-ply cap as in OpenSpiel.
- Deterministic: fixed depth/node budget, no wall clock, no unseeded randomness.
- Talks to the env at `MAKEFUN_ENV_URL` via `POST /game`, `POST /move`.

## Size

`main.py`: 3,684 bytes (limit 4,096). Whole repository: under 8,192 bytes, no file over 4,096.

## License

MIT.

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/putrifransiska/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/putrifransiska/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
