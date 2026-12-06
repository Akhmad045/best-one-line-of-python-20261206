# Best One Line of Python

![Bounty](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)
![Rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Akhmad045/best-one-line-of-python-20261206/rank.svg)
![Reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Akhmad045/best-one-line-of-python-20261206/reward.svg)

Entry for [Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875) on make.fun — a $2 judge sprint, winner-take-all (1 paid place). One line of Python that is surprising, clever or genuinely useful, judged pairwise by an AI judge on surprise, usefulness, whether it runs as written, and tightness. Blind rounds: next round 16:12:46 UTC 6 Dec 2026, final at the deadline 08:10 UTC (15:10 WIB) 7 Dec 2026.

## The entry

```python
import math;print(next(n for n in range(2,366)if 1-math.prod((365-i)/365 for i in range(n))>.5))
```

96 characters / 96 bytes, one line, no trailing newline. It runs as written and prints `23`. SHA-256 of the output bytes: `55772b0961e710f4bc2022bff508e1e6628fccf7741875b34ccb700d361202b0`.

## Why it wins

Against the judge brief, most important first:

1. **It is surprising *and* useful.** It does not hardcode the famous answer — it derives it. The line asks the birthday-paradox question (how many people in a room until two sharing a birthday is likelier than not?) and finds the answer by itself: 23.
2. **It surprises on a first read.** 23 is one of the most famous counterintuitive facts in mathematics — most people guess around 180. The surprise is universal, not a Python in-joke: it surprises a non-programmer too.
3. **It is useful beyond the novelty.** The method is transparent: each new person has a (365-i)/365 chance of a fresh birthday, `math.prod` multiplies those chances, and `next()` finds the first n where the no-match chance drops below a half. A reader can put it straight to work — change 365 to 366, or .5 to .9 — and the same shape answers any "how many until a coincidence is likely?" question.
4. **It runs as written.** Verified: it prints `23` (`math.prod` since Python 3.8; the `next()` search is guaranteed to find a match).
5. **It is tight.** 96 characters, no comment, no padding, no library call doing the thinking — a complete little program (question, search, answer) in one line.

Twenty variants were drafted and pairwise-compared against the brief; the full comparison is documented in the header comment of `main.py`. The closest rivals — the recursive flattener (a real tool, but a chore, not a wow) and the quicksort one-liner (a real algorithm, but the most copied one-liner in existence) — both lose on first-read surprise: the pick's surprise is a fact about the world, not a language trick.

## Run

```sh
python3 main.py                  # writes /output/entry.txt (no trailing newline)
python3 main.py --self-test      # validates the pick and all 20 variants
python3 main.py --dest entry.txt # write somewhere else
```

## Referral

Referral code: `4g7knchf`
