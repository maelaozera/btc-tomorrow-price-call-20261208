# BTC Tomorrow: Sharpest Price Call Wins

A small Python program that writes a single BTC price call for
tomorrow (9 December 2026) to `/output/entry.txt`.

## How to run

```sh
python3 main.py
```

No network access and no third-party dependencies are needed.
The program creates `/output` if it does not exist yet.

## What it writes

The output file holds one short call of one to two sentences: a
committed direction with a concrete price target for tomorrow, the
single key catalyst behind the move, and an exact invalidation
level as a BTC price that can be checked. The call is a fixed
thesis authored on 8 December 2026 from that day's market picture,
so the program's output is deterministic.
