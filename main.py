#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Deterministic static-text entry for make.fun competition
u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.

Writes the chosen formula (278 characters) to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output/entry.txt``).

Python stdlib only. No model call, no network, no randomness, no
wall-clock dependence: the same text is written on every run.
"""

import os

ENTRY = (
    "0-2s alarm 06:00+bal moved;VO'I slept,my AI farmed-did it pay?'"
    "Loop:$ hid till 24s. CAP w-by-w Anton yel $/times low,1-2w/frame. "
    "MAP 2-10 02:00/03:30/05:00,11 rehook'one broke',12-20 fail,21-30 "
    "bal+Q'tomorrow?'loop. TOOLS CapCut,11Labs,9:16 30fps. SERIES same "
    "3 locks,new night."
)

MAX_CHARS = 280


def _validate(text: str) -> None:
    """Refuse to write anything violating the gate in RULES.txt."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) < 1:
        raise ValueError("entry must be at least 1 character")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, over the %d limit" % (len(text), MAX_CHARS)
        )
    text.encode("utf-8")  # gate requires UTF-8 text


def main() -> int:
    _validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
