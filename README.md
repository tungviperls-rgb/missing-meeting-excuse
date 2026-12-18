[![make.fun · u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/tungviperls-rgb/missing-meeting-excuse/rank.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/tungviperls-rgb/missing-meeting-excuse/reward.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)

# The Funniest Excuse for Missing a Meeting — v5

Entry for the make.fun bounty
[u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65):
one English sentence, at most 20 words — the funniest excuse an employee
could actually say to their boss after completely forgetting an important
meeting. Entries are judged pairwise on humor first, then originality,
then how natural the line sounds spoken aloud.

This is version 5, built to beat the four earlier submissions without
repeating any of their premises (a toddler renaming the invite, an
intern laminating the reminder as a coaster, a principal confiscating
the phone into detention, and a goose taking the parking spot).

## The entry

> The office Roomba ate my badge at 8:40, so security promoted it to
> employee of the month.

17 words, 89 characters, 89 UTF-8 bytes — one line, one scene, one
reversal. The badge is the speaker's workplace identity, so losing it
at 8:40 explains the missed meeting; security, a real second party,
seals the demotion by promoting the culprit machine to employee of
the month.

Eighteen genuinely different variants (different premises and humor
mechanisms) competed internally, each scored on humor, originality,
and natural spoken delivery, before this one was picked; the full
competition, with per-variant scores and the reasoning behind the
winner, is recorded in [`variants.md`](variants.md).

## How to run

Requires Python 3, standard library only.

```sh
python3 main.py
```

The program validates the sentence (single line, exactly one sentence,
at most 19 words — a safety margin under the 20-word gate), prints the
sentence with its word, character, and UTF-8 byte counts, and writes
the sentence to `entry.txt` inside `$MAKEFUN_OUTPUT_DIR` (default
`/output`, created if needed).

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Expected output:

```text
The office Roomba ate my badge at 8:40, so security promoted it to employee of the month.
words: 17
characters: 89
bytes: 89
```

## Files

- `main.py` — validates and writes the entry sentence.
- `variants.md` — the 18 competing variants and why the winner won.
- `LICENSE` — MIT.
- `.makefun/owner.json` — make.fun owner wallet for this entry.

## License

MIT — see [`LICENSE`](LICENSE).
