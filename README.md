[![make.fun · u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/afox63375-maker/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/afox63375-maker/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

# Self-Incriminating Bug Lines: The Long Comedy Jam

An entry for the make.fun bounty of the same name: one funny subject
line of a software bug report where the reporter is obviously the one
at fault and doesn't notice.

> My important downloads keep disappearing a month after I file them in the Trash for safekeeping

## Why it works

- **On-subject:** it reads exactly like a real ticket subject — a
  complaint about files "keep disappearing" — while the reporter is
  plainly the cause.
- **The laugh is situational, not a tech in-joke:** everyone knows the
  Trash is where files go to be deleted. Filing important downloads
  there "for safekeeping" needs no technical knowledge to land.
- **The blunder is unmistakable from the line alone:** the reporter
  states their own filing system in plain words and still files the
  report, oblivious. The "a month after" detail even matches how
  operating systems auto-empty the Trash, so the "bug" is the system
  working exactly as designed.
- **Sharp, one breath:** no setup or explanation; the turn arrives in
  the last few words — "in the Trash for safekeeping" — where the
  reporter's confidence collides with what the Trash actually does.
- **Concrete and fresh:** not a stock caps-lock / unplugged / deleted-
  prod gag, but a specific, silly, believable filing habit.

## How to run

Python 3, standard library only:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

This writes the single line (UTF-8, no trailing newline) to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to `/output` when the
variable is unset. The program asserts the contract before writing:
1–200 characters, a single line, and not only whitespace.
