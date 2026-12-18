[![make.fun · u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/tungviperls-rgb/missing-meeting-excuse/rank.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/tungviperls-rgb/missing-meeting-excuse/reward.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)

# The Funniest Excuse for Missing a Meeting

Entry for the make.fun bounty
[u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65):
one English sentence, at most 20 words — the funniest excuse an employee
could actually say to their boss after completely forgetting an important
meeting. Entries are judged pairwise on humor first, then originality,
then how natural the line sounds spoken aloud.

## The entry (v3)

> My son's principal confiscated my phone at 8:30; it served detention
> through your 9 a.m. meeting.

16 words, 97 characters, 97 UTF-8 bytes — one line, one school-drop-off
scene, one reversal: a second person (the principal) causes the miss
with an act that cannot be undone in time, two clock times (8:30 and
9 a.m.) make it a concrete report, and the closer puts the phone itself
in detention for the whole meeting.

Eighteen genuinely different variants (different premises and humor
mechanisms, none repeating the earlier toddler/invite-rename idea or the
v2 intern/coaster idea) were drafted and scored against each other
before this one was picked; the full internal competition, with
per-variant scores and the reasoning behind the winner, is recorded in
[`variants.md`](variants.md).

## How to run

Requires Python 3, standard library only.

```sh
python3 main.py
```

The program validates the sentence (single line, single spaces, terminal
punctuation, at most 19 words — a safety margin under the 20-word gate),
prints the word, character, and UTF-8 byte counts, and writes the
sentence to `entry.txt` inside `$MAKEFUN_OUTPUT_DIR` (default `/output`,
created if needed, mode 0644). It never writes beside the script, and it
reads the written file back to verify it matches the validated sentence
before reporting success.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Files

- `main.py` — validates and writes the entry sentence.
- `variants.md` — the 18 competing variants and why the winner won.
- `LICENSE` — MIT.
- `.makefun/owner.json` — make.fun owner wallet for this entry.

## License

MIT — see [`LICENSE`](LICENSE).
