# tiny-checkers-4kb

[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/imusic-487/tiny-checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/imusic-487/tiny-checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in 4,069 bytes of Python (standard library only), written
for the make.fun competition "The strongest checkers engine in 4 KB of Python".

## How it plays

- 64-bit bitboard, shift-based capture detection with recursive multi-jumps
- Alpha-beta search with a transposition table, capture extension
  (quiescence), and iterative deepening to a fixed node budget (6,000 nodes
  per move) — fully deterministic, no clock, no randomness
- Evaluation: material (man 100, king 130), piece-square tables, and a
  trade term that rewards the side ahead as pieces come off

## Running

The engine talks to the competition environment over HTTP:

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:<port> python3 main.py
```

It plays every game the environment serves until the trial is done.

## Local result

Practice trial-0: **Elo 1087** (4 won, 15 drawn, 5 lost over 24 games),
~0.15 s per move, deterministic.
