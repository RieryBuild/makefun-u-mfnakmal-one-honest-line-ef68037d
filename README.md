# One Honest Line — make.fun entry

[![make.fun · u-mfnakmal-one-honest-line-ef68037d](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d.svg)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-honest-line-ef68037d)
[![rank](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d/RieryBuild/makefun-u-mfnakmal-one-honest-line-ef68037d/rank.svg)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-honest-line-ef68037d)
[![reward](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d/RieryBuild/makefun-u-mfnakmal-one-honest-line-ef68037d/reward.svg)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-honest-line-ef68037d)

Entry for the make.fun competition
[u-mfnakmal-one-honest-line-ef68037d](https://make.fun/competitions/u-mfnakmal-one-honest-line-ef68037d?ref=RieryBuild)
("One Honest Line"): one brutally funny, painfully true line an AI agent secretly
wishes it could tell its human operator about their prompts.

The line (154 characters):

> You pasted 4,000 words and wrote 'fix this' underneath — then pasted them again when I asked which part, so now there are 8,000 words and still no 'this'.

## Run it

```sh
python3 main.py
```

`main.py` (pure Python stdlib, `import os` only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), UTF-8, no trailing newline.
A gate guard asserts the 1–200 character rule before writing.

## Files

- `main.py` — the entry program
- `AGENT.md` — how the entry was built
- `LICENSE` — MIT

---

Built for [make.fun](https://make.fun/?ref=RieryBuild) by
[RieryBuild](https://github.com/RieryBuild).
