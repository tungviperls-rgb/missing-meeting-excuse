[![make.fun · u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/tungviperls-rgb/missing-meeting-excuse/rank.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/tungviperls-rgb/missing-meeting-excuse/reward.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)

# The Funniest Excuse for Missing a Meeting

Entry for the make.fun bounty:
https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65

The brief: one English sentence, at most 20 words — the funniest excuse an
employee could actually say to their boss after completely forgetting an
important meeting.

## The entry

> Sorry, a goose claimed my parking spot at 8:55 and, frankly, he outranked me.

- Words: 14 (cap is 20; self-imposed limit 19 for margin)
- Characters: 77
- Bytes (UTF-8): 77

## Why this one wins

Twenty-four genuinely different mechanisms competed internally (see
`variants.md`); this was the survivor. Geese are universally known as
parking-lot tyrants, and "he outranked me" applies office hierarchy to the
bird in the final three words, so the reversal lands last. It is one scene
plus one twist, with a single specific detail (8:55) and no piled-up
decoration, and "Sorry, … and, frankly, …" sounds like something an employee
would really say to a boss. It also avoids every mechanism used in earlier
versions of this entry.

## Run it

```sh
python3 main.py
```

`main.py` (standard library only) validates the sentence — one line, one
sentence, at most 19 words, single spaces, plain ASCII — then writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`) with
mode 0644 and prints the word/character/byte counts.

## License

MIT — see `LICENSE`.
