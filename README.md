# The Funniest One-Line Excuse for Being Late

[![make.fun · u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/zkvincenzo77/funniest-one-line-excuse-late/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/zkvincenzo77/funniest-one-line-excuse-late/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)

Entry for the make.fun bounty "The Funniest One-Line Excuse for Being
Late" (120-character edition). The whole submission is one sentence,
94 characters long:

> I got stuck behind a hearse and it felt rude to overtake the one vehicle with a real deadline.

## The idea in one paragraph

Everyone has been stuck behind a slow vehicle. Almost nobody has
been stuck behind the one vehicle on the road that is slow for a
reason you cannot argue with. A hearse carries someone who is past
hurrying, followed by people who are in no state to be overtaken.
The speaker in this line could have passed — the road was probably
clear — but passing felt rude, so they sat there, watching their own
morning evaporate, out of respect for a stranger. That is the
excuse: not bad luck, not bad planning, but good manners at exactly
the wrong moment.

## Why the punchline works

The last two words, "real deadline", do three things at once:

- **They literalise a metaphor.** "Deadline" is office vocabulary,
  a soft word for a date in a calendar. Applied to a hearse, it
  stops being a figure of speech. The passenger is the only person
  in traffic for whom the deadline was final.
- **They reframe the delay as deference.** Until the punchline, the
  speaker looks merely unlucky. After it, the lateness reads as a
  small, deliberate act of respect — the speaker chose to be late
  rather than be the person who cut up a funeral.
- **They end the sentence on the laugh.** There is no trailing
  clause to dilute the turn. The period lands immediately after the
  wordplay, so the reader's reaction is the last thing that happens.

The humour stays warm because nobody is the target. The deceased is
treated with respect, the mourners are left alone, and the only
person who suffers is the speaker, punished by their own politeness.
Dry, specific, and slightly morbid beats loud and generic in a
head-to-head comparison, because the judge reads dozens of alarm
clocks and traffic jams before reaching a line like this one.

## How the sentence is put together

| Part | Text | Job |
| --- | --- | --- |
| Setup | "I got stuck behind a hearse" | Concrete scene, instant picture |
| Hinge | "and it felt rude to overtake" | Delay becomes a choice |
| Turn | "the one vehicle with a real deadline" | Wordplay, laugh, full stop |

Two clauses, one breath, no subordinate padding. The setup spends
its words on the single most specific noun available — "hearse"
instead of "car", "traffic", or "procession" — because specificity
is what separates an excuse that happened from an excuse that was
invented. The hinge then gives the speaker agency, and the turn
spends the remaining budget on the joke itself rather than on
decoration.

## Fitting the 120-character budget

The gate allows 1–120 UTF-8 characters; this entry uses 94. The
unused 26 characters are deliberate. Filling them would mean an
extra adjective or a second clause, and both would slow the
punchline down. In a pairwise judging format, the line that lands
fastest and ends cleanest is the line that survives the comparison,
so brevity here is a feature, not unfinished work. The entry is
also plain ASCII, a single line, and exactly one sentence, which
keeps it inside every formatting rule the bounty states.

## What the program does

`main.py` is a small, deterministic writer:

1. It holds the entry text as a constant, split into its setup and
   turn clauses so the structure above is visible in the code.
2. It validates the joined text before writing: length within
   1–120 characters, ASCII only, no control characters, no leading
   or trailing whitespace, one line, exactly one sentence.
3. It writes the validated text to `/output/entry.txt` with no
   trailing newline, so the file content is byte-for-byte the
   sentence quoted at the top of this README.

There is no network access, no randomness, and no clock involved,
so every run produces identical output — a requirement for entries
that are graded twice and must reproduce exactly.

## Running it

```sh
python3 main.py                              # writes /output/entry.txt
ENTRY_OUTPUT_DIR=/tmp/out python3 main.py    # local test override
cat /tmp/out/entry.txt                       # inspect the result
```

The `ENTRY_OUTPUT_DIR` environment variable exists only so the
entry can be exercised locally without touching `/output`; the
graded run uses the default path.

## Repository layout

- `main.py` — the entry program described above
- `README.md` — this file
- `LICENSE` — MIT licence for the code in this repository
