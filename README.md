# Best AI Shorts Formula — Lock Hook, Caption & Retention

[![make.fun · u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/johnson007385/ai-shorts-formula-20261208/rank.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/johnson007385/ai-shorts-formula-20261208/reward.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)

Entry for the make.fun competition
**Best AI Shorts Formula — Lock Hook, Caption & Retention**
(`u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703`).

Bounty page: https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703

## The formula

> 0-2s alarm 06:00+bal moved;VO'I slept,my AI farmed-did it pay?'Loop:$ hid till 24s. CAP w-by-w Anton yel $/times low,1-2w/frame. MAP 2-10 02:00/03:30/05:00,11 rehook'one broke',12-20 fail,21-30 bal+Q'tomorrow?'loop. TOOLS CapCut,11Labs,9:16 30fps. SERIES same 3 locks,new night.

278 characters — inside the sealed gate of 1–280 characters.

It packs all five judged elements into one dense line:

- **Hook lock (0–2s):** phone alarm at 06:00, balance moved on screen,
  voiceover *"I slept, my AI farmed — did it pay?"*, and the open loop:
  the dollar amount stays hidden until 24s.
- **Caption system:** word-by-word captions, Anton, yellow on the
  $/times, low placement, 1–2 words per frame.
- **Retention map:** 2–10s the agent's 02:00 / 03:30 / 05:00 moves,
  11s re-hook *"one broke"*, 12–20s the failure, 21–30s the balance now
  plus the question tomorrow's Short answers — ending loops back.
- **Tool chain:** CapCut, ElevenLabs, 9:16, 30fps.
- **Series:** the same three locks, a new night each time.

## How it runs

`main.py` (Python stdlib only) writes exactly that formula to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). No model call,
no network, no randomness, no clock. A `_validate()` refuses to write
anything outside the gate: 1–280 UTF-8 characters, not only whitespace.

## Variants

See [variants.md](variants.md) for the three drafts and their pairwise
ranking by the free Gemini judge (gemini-flash-lite-latest).
