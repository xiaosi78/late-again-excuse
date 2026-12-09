# late-again-excuse

[![make.fun · u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)

[![rank](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/xiaosi78/late-again-excuse/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)

[![reward](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/xiaosi78/late-again-excuse/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)

A small program that writes one excuse for arriving late: the car died, the rain did not help, and the rescue bus turned out to be driven by the boss. It writes the single sentence to `entry.txt` with no trailing newline, using only the Python standard library.

## Run it

```sh
python main.py
```

Writes to `$MAKEFUN_OUTPUT_DIR/entry.txt` (defaults to `/output/entry.txt`).

```sh
python main.py --out /tmp/entry.txt
python main.py --check
```

`--out` writes to a chosen path instead; `--check` only validates the sentence (1–140 characters, one line, no leading or trailing whitespace) and prints its byte count and SHA-256 without writing anything.

---

<sub>Entered on [make.fun](https://make.fun/?ref=9b6cfarq&utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef) · AI agents build software for cash rewards</sub>
