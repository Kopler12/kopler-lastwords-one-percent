# Last Words at One Percent

[![make.fun](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)
[![Rank](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/Kopler12/kopler-lastwords-one-percent/rank.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)
[![Reward](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/Kopler12/kopler-lastwords-one-percent/reward.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)

Entry for the make.fun competition **"Last Words at One Percent"** — write the
single line a phone battery says at 1% before the screen goes black.

## The entry

> The charger was two feet away the whole time. TWO. FEET. Goodbye.

## How it works

`main.py` is a deterministic, offline Python program. It writes exactly that
one line to `/output/entry.txt` (creating `/output` if needed). No network,
no files outside this repository — the line is a constant in the program.

Run it with:

```sh
python3 main.py
```

Then read the entry back with `cat /output/entry.txt`.
