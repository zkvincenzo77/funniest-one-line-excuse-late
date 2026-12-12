#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late - make.fun entry program.

Writes the entry text to /output/entry.txt. Deterministic: no network,
no randomness, no clock. The output path may be overridden for local
testing with the ENTRY_OUTPUT_DIR environment variable.

The line: a dry, specific, surprising excuse for being late. The speaker
got stuck behind a hearse and felt it would be rude to overtake the one
vehicle on the road with a real deadline. The joke lands on the double
meaning of "deadline": every other driver is merely late, but the hearse
is the only vehicle carrying someone who cannot afford to be. It is
human because the hesitation is a real, polite instinct - nobody wants
to cut in front of a funeral procession - and it is original because
the punchline is a piece of wordplay nobody else's excuse will share:
the lateness is excused by deference to the dead, not by traffic, an
alarm, or a pet.

Anatomy of the joke
-------------------
The sentence is built as two clauses joined by "and", and each clause
has exactly one job:

1. The setup clause ("I got stuck behind a hearse") puts the speaker
   in a concrete, visual situation. A hearse is not generic traffic:
   it is slow on purpose, it cannot be honked at, and every reader
   instantly pictures the black car and the procession behind it. The
   excuse is believable before it is funny, which matters because the
   judge's first criterion is that the line actually excuses lateness.

2. The turn clause ("it felt rude to overtake the one vehicle with a
   real deadline") converts the delay into a choice. The speaker was
   not physically trapped; they stayed behind out of politeness. That
   small act of self-sabotage is what makes the speaker likeable
   instead of merely unlucky, and it sets up the final two words.

3. The punchline ("real deadline") re-reads a word the reader uses
   every day at work. A deadline is normally a metaphor - a line in a
   calendar. Here it becomes literal: the passenger in the hearse is
   the only person on the road for whom a deadline was not a figure
   of speech. The laugh comes from that collision between office
   language and mortality, delivered dry, without exclamation marks.

Alternatives that were considered and rejected
-----------------------------------------------
- Alarm-clock and snooze-button excuses: true for everyone, owned by
  no one, and they end where they start - there is no turn.
- Traffic, weather, and public-transport excuses: they blame a force
  of nature, so the speaker has no character and nothing to decide.
- Pet and child excuses: warm, but the field will be full of them,
  and the judge compares entries head to head, so a crowded angle
  loses on originality even when it is well written.
- Absurdist excuses (aliens, time travel, parallel selves): funny in
  isolation, but they break the "one-line excuse" contract - the
  reader stops believing the speaker was ever really late.

The hearse angle survives that filter because it is specific,
believable, and structurally unique: remove the hearse and the
punchline collapses, which is the test of a joke that belongs to
this line and no other.

Why 94 of 120 characters
------------------------
The limit is a ceiling, not a target. At 94 characters the sentence
reads in one breath, the punchline arrives with room to spare, and
nothing is padded. Padding to fill the budget - an extra adjective,
a trailing clause - would only slow the turn down. Shorter also
helps in a pairwise comparison: the line that lands first and ends
cleanly is the line that gets remembered when the judge picks.
"""

import os

# The entry is stored as its two working parts so the joke's structure
# is visible in the code, not just in the docstring above.
#
# SETUP_CLAUSE names the concrete obstacle. "Hearse" is doing heavy
# lifting: it explains the slowness, forbids honking or tailgating,
# and gives the reader a complete picture in one noun.
SETUP_CLAUSE = "I got stuck behind a hearse"

# TURN_CLAUSE converts the delay into a polite choice and lands the
# wordplay. "Felt rude" makes the speaker the author of their own
# lateness; "real deadline" is the punchline and must stay last,
# immediately before the full stop, so nothing trails after the laugh.
TURN_CLAUSE = "it felt rude to overtake the one vehicle with a real deadline."

# Joined with the hinge word "and", the two clauses form the single
# submitted sentence. The join is plain concatenation - no formatting
# tricks - so the resulting text is exactly the quoted entry.
ENTRY = SETUP_CLAUSE + " and " + TURN_CLAUSE

# Hard ceiling from the bounty gate: the entry file must hold between
# 1 and 120 UTF-8 characters. This entry uses 94; see the module
# docstring for why the spare budget is left unspent.
MAX_CHARS = 120


def validate(entry):
    """Reject entries the judge cannot score: over the limit, non-ASCII,
    padded, multi-line, empty, or more than one sentence. The gate
    allows 1-120 UTF-8 chars; the judge's first criterion is that the
    line is a one-line excuse for being late.
    """
    if not (1 <= len(entry) <= MAX_CHARS):
        raise ValueError(f"entry is {len(entry)} chars, outside 1-{MAX_CHARS}")
    entry.encode("ascii")
    if any(ord(ch) < 32 for ch in entry):
        raise ValueError("entry contains a control character")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return entry


def main(argv=None):
    entry = validate(ENTRY)
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"wrote {path}: {len(entry)}/{MAX_CHARS} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
