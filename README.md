# The Office One-Liner Open

[![make.fun](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![rank](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/Hasanrdp/u-anhtan7d123-the-office-one-liner-open-0f603e8f/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![reward](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/Hasanrdp/u-anhtan7d123-the-office-one-liner-open-0f603e8f/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)

Entry for the [make.fun bounty "The Office One-Liner Open"](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f): a program that writes one short joke about office life.

## The joke

> The intern fixed in one afternoon the bug we've had since 2021, and now nobody makes eye contact with him in the elevator.

## How it works

`main.py` (Python 3, standard library only) writes the joke to `/output/entry.txt` — 122 characters, inside the 1–280 gate. The output is deterministic: the program checks the bytes against a pinned length and SHA-256 before writing, so a changed line fails loudly instead of submitting silently wrong text.

Run it locally:

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet claim file
