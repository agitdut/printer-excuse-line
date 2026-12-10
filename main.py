#!/usr/bin/env python3
"""The Printer Excuse Open — entry program.

Writes one short excuse line for a printer that dies exactly when a
deadline is on the line, to /output/entry.txt (or to the path given as
the first argument, for local checks).

The program holds a fixed list of candidate one-liners and scores each
one deterministically against the judge's published brief, most
important first:

  1. It must be a one-line excuse for why the printer never works when
     you need it most: it names the printer AND the worst moment (the
     deadline). A candidate missing either is disqualified.
  2. A real laugh: the joke turns on a surprise or a sharp observation
     (retirement, a strike, "never in its job description") rather
     than a groan, a pun that thuds or a shrug.
  3. Works as one spoken line: exactly one sentence, with no setup, no
     second beat and no explaining after the punchline. An em dash or
     a colon that starts a second beat is penalised.
  4. Sounds fresh: nothing borrowed from the stock lines about paper
     jams, toner and error codes that everyone has already heard — a
     candidate using any of those is disqualified.
  5. Sounds like something an actual person would blurt out at the
     machine, in their own voice: first-person markers ("my printer",
     "my grocery list") earn points.

A crude word is not automatically a funnier one, and length for its
own sake does not count: short lines are rewarded, long ones
penalised.

The highest-scoring candidate wins; ties break to the shorter line,
then to the earliest in the list. No randomness, no network, no input:
two runs produce byte-identical output.

The winning line is written with no trailing newline, so the file holds
exactly the line itself: 1-160 characters of UTF-8, not only whitespace.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"

# Candidate one-liners. Every line is a single line, <= 160 characters,
# names no real person or company, and contains no text addressed to a
# judge — just the excuse itself.
CANDIDATES = [
    # a
    "It printed ten test pages perfectly, then saw the deadline and "
    "filed for retirement.",
    # b
    "My printer works flawlessly until the deadline appears, then it "
    "acts like printing was never in its job description.",
    # c
    "The printer printed my grocery list fine, but the second it saw "
    "a deadline it went on strike.",
    # d
    "The printer's been fine all week \u2014 it waited until the "
    "deadline to have its little breakdown.",
    # e
    "It only breaks when it counts: all morning it printed test "
    "pages like a show-off, then quit at 4:59.",
    # f
    "My printer is allergic to urgency: fine every other day, dead "
    "the minute a deadline shows up.",
    # g
    "The printer waited until the deadline to remember it doesn't "
    "actually do printing.",
    # h
    "It printed everything except the one page that matters \u2014 it "
    "saves its breakdowns for deadline day.",
]

# Criterion 1: the line must name the printer and the worst moment.
DEADLINE_MARKERS = ("deadline", "due", "4:59", "counts", "matters")

# Criterion 4: stock lines everyone has already heard.
STOCK_PHRASES = (
    "paper jam",
    "toner",
    "error code",
    "out of ink",
    "low ink",
    "offline",
)

# Criterion 2: surprise or sharp observation, not a groan or a shrug.
SURPRISE_WORDS = (
    "retirement",
    "retired",
    "strike",
    "job description",
    "show-off",
    "allergic",
    "breakdown",
    "quit",
    "doesn't actually",
)

# Criterion 5: an actual person's own voice.
VOICE_MARKERS = ("my printer", "my grocery", "i'm", " i ")


def score(line):
    """Score one candidate against the judge's brief, in brief order.

    Returns None when the line fails criterion 1 or 4 outright (no
    printer, no worst-moment marker, a stock phrase, or outside the
    1-160 character gate): it is not an excuse for the printer failing
    at the worst possible moment.
    """
    low = line.lower()
    # The line is all the judge sees, so "it" alone does not name the
    # printer: the word "printer" itself must be in the line.
    if "printer" not in low:
        return None
    if not any(m in low for m in DEADLINE_MARKERS):
        return None
    if any(p in low for p in STOCK_PHRASES):
        return None
    if not 1 <= len(line) <= 160:
        return None
    if not line.strip():
        return None
    if "\n" in line:
        return None

    points = 0
    # 1. A one-line excuse for the printer failing at the worst moment.
    points += 2
    # 2. A real laugh: surprise or sharp observation.
    points += min(4, 2 * sum(1 for w in SURPRISE_WORDS if w in low))
    # 3. One spoken line: exactly one sentence, no second beat.
    if line.rstrip(".").count(".") == 0:
        points += 1
    if "\u2014" in line or ":" in line:
        points -= 2
    # 4. Fresh: no stock lines (already gated above).
    points += 1
    # 5. An actual person's voice.
    if any(m in low for m in VOICE_MARKERS):
        points += 1
    # Length for its own sake does not count: short is rewarded, long
    # is penalised.
    if len(line) <= 110:
        points += 1
    elif len(line) > 140:
        points -= 1
    return points


def pick_winner():
    """Return (line, score) of the best candidate, deterministically."""
    best = None
    for line in CANDIDATES:
        s = score(line)
        if s is None:
            continue
        key = (s, -len(line))
        if best is None or key > best[0]:
            best = (key, line, s)
    if best is None:
        raise SystemExit("no valid candidate")
    return best[1], best[2]


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else OUTPUT_PATH
    line, _points = pick_winner()
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
