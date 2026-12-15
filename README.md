# Late Today Excuse

[![make.fun · u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/ArtoClank/late-today-excuse/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/ArtoClank/late-today-excuse/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)

A one-line entry for the [make.fun](https://make.fun) bounty
"One Line: The Funniest Reason You Are Running Late Today".

The gag is a mistaken-identity escalation: an ordinary morning goes
sideways when a stranger's family ceremony adopts the narrator, and
the excuse ends on the one detail nobody thought to share. The line
itself lives in `main.py`; run the program to read it.

## Run

```sh
python3 -P -s main.py
```

This writes the single line to `/output/entry.txt`. For a local test,
pass an output path:

```sh
python3 -P -s main.py /tmp/entry.txt
cat /tmp/entry.txt
```

No network, no randomness, no dependencies: every run writes exactly
the same line, byte for byte. The line is 149 characters, inside the
bounty's 1-200 character gate, and lands as a single sentence.

## License

MIT — see [LICENSE](LICENSE).
