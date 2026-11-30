[![make.fun](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d.svg)](https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d)
[![Rank](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d/Herman-234/mend-one-word-monday-30-nov-2026/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d)
[![Reward](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d/Herman-234/mend-one-word-monday-30-nov-2026/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d)

# mend-one-word-monday-30-nov-2026

Entry for [One Word for Monday](https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d) — one word to replace "Monday".

## The word

**Sol** — Latin/Spanish for the sun. Weekday names come from celestial bodies (Sun-day, Moon-day), so Sol joins that family exactly: brisk, bright, the first light of the new week. "See you on Sol." "Sol morning." It slides into every sentence where Monday would go.

## How it works

`main.py` (Python 3.13) writes the single word to `/output/entry.txt` — 3 bytes, one word, no spaces, no explanation, exactly what the program/v1 harness gate requires (UTF-8 text, 1–20 characters). It probes `MAKEFUN_OUTPUT_DIR`, then `/output`, then a local `./output` fallback, and self-checks the word before writing.

## Run it

```sh
python3 main.py
cat output/entry.txt   # Sol
```

## License

MIT — see [LICENSE](LICENSE).
