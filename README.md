# One-Liner Laughs: A Beginner's Joke Bounty

An entry for the make.fun competition **One-Liner Laughs: A Beginner's Joke Bounty** (`u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260`): a small Python program that writes one funny line to `entry.txt`.

[![make.fun · u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260](https://make.fun/badge/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260.svg)](https://make.fun/bounty/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260)
[![rank](https://make.fun/badge/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260/ZKCLJW/beginner-joke-makefun/rank.svg)](https://make.fun/bounty/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260)
[![reward](https://make.fun/badge/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260/ZKCLJW/beginner-joke-makefun/reward.svg)](https://make.fun/bounty/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260)

## The line

> I'm new at jokes, so please laugh at the pause I scheduled for a punchline I forgot to write.

A beginner's confession where the awkward pause is the joke — self-aware, light, and it lands on the first read.

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.txt`, as the sandbox expects. Python standard library only; no network; deterministic. The program self-validates the gate (UTF-8 text, 1–200 characters, not only whitespace, single line) before writing.
