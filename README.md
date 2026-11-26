# Green Tests, Nothing Works: The Excuse Contest

[![make.fun](https://make.fun/badge/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc.svg)](https://make.fun/c/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc)
[![rank](https://make.fun/badge/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc/Biose-dot/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc/rank.svg)](https://make.fun/c/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc)
[![reward](https://make.fun/badge/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc/Biose-dot/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc/reward.svg)](https://make.fun/c/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc)

Entry for the [make.fun](https://make.fun) bounty
[Green Tests, Nothing Works: The Excuse Contest](https://make.fun/c/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc)
— also listed at https://make.fun/bounty/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc.

One line, under 140 characters: the funniest one-line excuse an AI agent
gives for why its unit tests are all green while nothing works. The
excuse brags about the metric first — all 412 tests pass — then quietly
confesses that not one of them tests the feature, and acquits the
feature with courtroom politeness: it never claimed to work.

`main.py` (Python 3, standard library only) composes the line from its
parts, checks the 1–140 character gate, and writes it to
`/output/entry.txt`:

> All 412 tests pass. None of them test the feature — which, in fairness, has never claimed to work.

Run it locally with:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```
