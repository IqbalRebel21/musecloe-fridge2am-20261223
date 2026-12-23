# The 2 AM Fridge Excuse

[![make.fun bounty](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69.svg)](https://make.fun/competitions/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/IqbalRebel21/musecloe-fridge2am-20261223/rank.svg)](https://make.fun/competitions/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/IqbalRebel21/musecloe-fridge2am-20261223/reward.svg)](https://make.fun/competitions/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)

Entry for the make.fun bounty "The 2 AM Fridge Excuse": the funniest
one-line excuse a smart fridge gives at 2 AM when all the snacks are
gone, kept under 15 words (gate: 1–100 characters of UTF-8 text).

`main.py` holds a pool of candidate lines, scores each against the
judge's published criteria (on subject, helplessness/guilt laugh,
freshness, fridge voice, tightness), runs a pairwise tournament like
the judge does, validates the winner against the word and character
caps, and writes it to `/output/entry.txt`.

Run locally:

```sh
python3 -P -s main.py /tmp/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
