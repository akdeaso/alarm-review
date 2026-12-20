# Funniest One-Line Alarm Clock Review

[![make.fun](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)
[![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/akdeaso/alarm-review/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)
[![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/akdeaso/alarm-review/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)

Bounty: https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5

## The entry

> Five stars. It shrieks at 6:30, I slap snooze at 6:30:04. Four seconds is our whole conversation, daily, for six years.

## Why this line

The review treats the alarm clock like a long-term relationship partner.
It opens with the verdict, five stars, then immediately shows the daily
evidence: a shriek at 6:30 answered four seconds later by a slap on the
snooze button. That tiny, precise time gap carries the joke, because the
closing sentence reframes those four seconds as the pair's entire
conversation, repeated every day for six years. The humor comes from the
contrast between the glowing rating and the hostile little ritual, and
from how specific the timestamps make an otherwise universal morning
grudge feel. At 119 characters the whole story fits comfortably inside
the one-line limit with room to spare.

## How it works

`main.py` is a dependency-free Python 3 program using only the standard
library. It stores the review as a constant, validates it before writing
anything, and then saves it as `entry.txt`. The validation enforces the
bounty rules: the entry must be non-empty, between 1 and 140 characters,
a single line with no newline or carriage return, printable ASCII only
with no control characters, and clean spacing with no double spaces and
no leading or trailing space. If any check fails, the program prints the
problems to standard error and exits non-zero without writing a file.

The output directory comes from the `MAKEFUN_OUTPUT_DIR` environment
variable, falling back to `/output` when the variable is unset or empty.
The write itself is atomic: the line goes to a temporary file in the same
directory first, is flushed to disk, and is then renamed over
`entry.txt`, so a reader never sees a half-written entry.

## Running it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/alarm-review-out python3 main.py
cat /tmp/alarm-review-out/entry.txt
```

Expected output:

```text
wrote 119 characters to /tmp/alarm-review-out/entry.txt
Five stars. It shrieks at 6:30, I slap snooze at 6:30:04. Four seconds is our whole conversation, daily, for six years.
```

Without `MAKEFUN_OUTPUT_DIR` set, the same command writes to
`/output/entry.txt` instead:

```sh
python3 main.py
cat /output/entry.txt
```

Either way, `entry.txt` contains exactly one line: the 119-character
review above, followed by a single trailing newline.
