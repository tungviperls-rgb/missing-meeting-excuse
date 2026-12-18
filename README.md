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

## The entry

> My toddler renamed the invite 'Do Not Attend,' so I respected
> management's decision.

13 words, one line, one scene, one reversal: a second person causes the
miss, the renamed invite is concrete evidence, and the closer quietly
promotes the toddler to management.

Eighteen genuinely different variants (different humor mechanisms) were
drafted and scored against each other before this one was picked; the
full internal competition, with per-variant scores and the reasoning
behind the winner, is recorded in [`variants.md`](variants.md).

## How to run

Requires Python 3, standard library only.

```sh
python3 main.py
```

The program validates the sentence (single line, at most 19 words —
a safety margin under the 20-word gate), prints the word, character,
and UTF-8 byte counts, and writes the sentence to `entry.txt` inside
`$MAKEFUN_OUTPUT_DIR` (default `/output`, created if needed, mode 0644).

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
