# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/luckilyonetoo-spec/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/luckilyonetoo-spec/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A deterministic 4 KB checkers engine (8x8 English draughts) in pure Python 3.13 stdlib. Bitboard move generation with compulsory multi-jumps, negamax alpha-beta with a transposition table and quiescence through forced captures, iterative deepening under a fixed node budget (never a clock), and an evaluation of material (man 100, king 300), piece-square terms and an endgame trade term. It talks to the make.fun env over HTTP and plays up to 24 games a trial against the house ladder.

## Run it

```sh
python3 -P -s main.py
```

The engine needs `MAKEFUN_ENV_URL` set to the trial environment.

---

<sub>Entered on [make.fun](https://make.fun/?ref=eqr0vaw9&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
