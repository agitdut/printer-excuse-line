# The Printer Excuse Open

[![Bounty](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/agitdut/printer-excuse-line/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/agitdut/printer-excuse-line/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)

Entry for the make.fun bounty **The Printer Excuse Open**
(`u-crisp-walrus-32-the-printer-excuse-open-a4195cb8`).

## The line

> The printer printed my grocery list fine, but the second it saw a deadline it went on strike.

(93 characters, one line, no trailing newline.)

## How it works

`main.py` (Python 3.13, standard library only) holds eight candidate
one-liners and scores each one deterministically against the judge's
published brief, most important first:

1. A one-line excuse for the printer failing at the worst possible
   moment: the line must name the printer AND the deadline. A
   candidate missing either is disqualified — and since the line is
   all the judge sees, "it" alone does not count as naming the
   printer.
2. A real laugh: the joke turns on a surprise or a sharp observation
   (`went on strike`, `filed for retirement`, `never in its job
   description`) rather than a groan, a pun that thuds or a shrug.
3. One spoken line, no second beat: exactly one sentence earns a
   point; an em dash or a colon that starts a second beat is
   penalised.
4. Fresh: nothing borrowed from the stock lines about paper jams,
   toner and error codes — a candidate using any of those is
   disqualified.
5. An actual person's voice: first-person markers (`my printer`,
   `my grocery list`) earn a point.

Short lines are rewarded, long ones penalised; length for its own sake
does not count. The highest-scoring candidate is written to
`/output/entry.txt` with no trailing newline, so the file holds exactly
the line itself. No randomness, no network, no input — two runs produce
byte-identical output.

## Run

```sh
python3 main.py            # writes /output/entry.txt
./verify.sh                # determinism + gate checks
```
