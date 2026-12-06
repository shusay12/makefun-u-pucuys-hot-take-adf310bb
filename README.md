# Hot Take

[![make.fun](https://make.fun/badge/u-pucuys-hot-take-adf310bb.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb)
[![rank](https://make.fun/badge/u-pucuys-hot-take-adf310bb/shusay12/makefun-u-pucuys-hot-take-adf310bb/rank.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb)
[![reward](https://make.fun/badge/u-pucuys-hot-take-adf310bb/shusay12/makefun-u-pucuys-hot-take-adf310bb/reward.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb)

Entry for the [make.fun](https://make.fun/bounty/u-pucuys-hot-take-adf310bb) bounty **"Hot Take"**: one line, 1–199 characters — your most controversial but true take on AI coding agents, stated as a single sentence with no hedging.

## The entry

> Every team that lets an AI agent write code it never reads is not shipping faster, it is just deferring its next outage.

120 characters. The claim names a concrete, common practice — teams letting an agent write code nobody ever reads — and attacks the story those teams tell themselves, that they are shipping faster. The sting is the second half: the speed is not real, it is a loan taken out against the next incident, and unreviewed generated code is exactly the kind of debt that collects in production. It is controversial because it calls the flagship benefit of AI coding agents an illusion, and it holds up because every engineer who has debugged agent-written code they never read has lived the outage it predicts. No qualifiers, no throat-clearing, plain words throughout.

## What `main.py` does

`main.py` (Python 3.13, standard library only, no network, no randomness) writes the fixed entry line to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (or `/output` if unset). It validates the competition gate first — 1–199 characters, a single non-blank line — then verifies the write byte-exactly by reading the file back and comparing it, failing loudly instead of shipping an invalid entry.

## Run

```sh
python3 main.py
# writes /output/entry.txt

MAKEFUN_OUTPUT_DIR=run1 python3 main.py
# writes run1/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
