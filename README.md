# smallest-sweetheart

[![make.fun · u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![rank](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/wszc180/smallest-sweetheart/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![reward](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/wszc180/smallest-sweetheart/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
A tiny Python 3.13 program for make.fun's Smallest Sweetheart bounty: it answers one conversation turn under the nine published rules (name, mood, recall, no repeats, warm persona) and writes `{"reply": ..., "remember": [...]}` to `/output/<id>.out`.

## Run it

```sh
python3 main.py /input/ex1.in /output/ex1.out
```

Without arguments it answers every `/input/*.in` case; with no `/input` it reads one JSON case on stdin.
