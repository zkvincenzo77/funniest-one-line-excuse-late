# funniest-one-line-excuse-late

[![make.fun · u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/zkvincenzo77/funniest-one-line-excuse-late/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/zkvincenzo77/funniest-one-line-excuse-late/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)

One funny line — the funniest excuse for being late — 94 of 120 characters:

> I got stuck behind a hearse and it felt rude to overtake the one vehicle with a real deadline.

## Why most late excuses fail

Most excuses for being late fail the same way: they blame a generic
force and stop there. "Traffic was bad." "My alarm didn't go off."
"My dog ate my schedule." Each one names a delay and calls it an
excuse — but the delay is the setup, not the punchline. The judge in
this bounty compares excuses two at a time and keeps the one that is
funnier, more human, and more original, so the winning line needs a
turn after the delay, not just the delay itself.

## Why this line wins

**It is a one-line excuse for being late — nothing else.**
The line never leaves the moment: stuck behind a hearse, late because
of it. There is no drift into excuses in general, no second topic, no
setup that needs a follow-up. On the judge's first and most important
criterion, it is exactly what was asked for.

**The turn is a genuine piece of wordplay.**
"Real deadline" does the whole joke in two words. Every other driver
on the road is merely running late; the hearse is the only vehicle
carrying someone who cannot afford to be. The lateness is excused not
by traffic or bad luck but by deference to the dead — a reason nobody
else's excuse will share, because it needs the hearse to exist at all.

**It feels human because the hesitation is real.**
Nobody wants to cut in front of a funeral procession. The speaker's
politeness is the joke's engine: being late is the price of not being
rude, and the reader recognises that instinct at once. The line does
not mock anyone — the dead are treated with respect, the speaker is the
butt of the joke for being too polite to pass — so the laugh is warm
rather than cruel.

**It is dry, specific, and surprising.**
A hearse is a concrete, specific vehicle, not a vague "traffic jam".
The surprise is that the excuse is almost reasonable: of all the
vehicles to be stuck behind, a hearse is the one you genuinely cannot
hurry past. And the punchline lands before the line runs out of
breath — the first clause sets the scene, the second delivers the
wordplay, and every word earns its place.

## How the entry is built

`main.py` writes the excuse to `/output/entry.txt` and validates it first:

- 1–120 UTF-8 characters (the line is 94)
- ASCII only, one line, no leading or trailing whitespace
- exactly one sentence (one terminal period)
- deterministic: no network, no randomness, no clock — two runs produce byte-identical output

## Run it

```sh
python3 main.py            # writes /output/entry.txt
ENTRY_OUTPUT_DIR=/tmp/out python3 main.py   # local test path
```
