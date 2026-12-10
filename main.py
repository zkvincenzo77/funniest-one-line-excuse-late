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
"""

import os

ENTRY = "I got stuck behind a hearse and it felt rude to overtake the one vehicle with a real deadline."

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
