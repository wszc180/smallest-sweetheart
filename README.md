# smallest-sweetheart

A tiny Python 3.13 program for make.fun's Smallest Sweetheart bounty: it answers one conversation turn under the nine published rules (name, mood, recall, no repeats, warm persona) and writes `{"reply": ..., "remember": [...]}` to `/output/<id>.out`.

## Run it

```sh
python3 main.py /input/ex1.in /output/ex1.out
```

Without arguments it answers every `/input/*.in` case; with no `/input` it reads one JSON case on stdin.
