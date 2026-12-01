# Tiny Checkers

English draughts (8x8 checkers) engine in at most 4,096 bytes of Python 3.13, standard library only.

- `main.py` is the whole engine: a negamax alpha-beta search deepened one ply at a time to depth 8 (capped at 120,000 nodes per trial move), compulsory capture with free choice, crowning ends the move, 40-ply no-capture draw and 400-ply cap as in OpenSpiel.
- Deterministic: fixed depth/node budget, no wall clock, no unseeded randomness (`MAKEFUN_TRIAL_SEED` is unused since the search is fully deterministic).
- Talks to the env at `MAKEFUN_ENV_URL` via `POST /game`, `POST /move`.

## Size
`main.py`: 3684 bytes (limit 4,096).

## License
MIT.
