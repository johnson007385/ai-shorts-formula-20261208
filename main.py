#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Deterministic static-text entry for make.fun competition
u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.

Writes the chosen formula (278 characters, draft B) to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output/entry.txt``).

Python stdlib only. No model call, no network, no randomness, no
wall-clock dependence: the same text is written on every run.

The entry is built from named constants, one per judged segment,
so each part of the formula is readable on its own while the
concatenation stays byte-identical to the chosen draft.
"""

import os

# --- Formula segments (concatenated in order, no separator added) ---
HOOK = "0-2s alarm 06:00+bal moved;VO'I slept,my AI farmed-did it pay?'"
LOOP = "Loop:$ hid till 24s. "
CAPTION = "CAP w-by-w Anton yel $/times low,1-2w/frame. "
MAP = (
    "MAP 2-10 02:00/03:30/05:00,11 rehook'one broke',12-20 fail,21-30 "
    "bal+Q'tomorrow?'loop. "
)
TOOLS = "TOOLS CapCut,11Labs,9:16 30fps. "
SERIES = "SERIES same 3 locks,new night."

ENTRY = HOOK + LOOP + CAPTION + MAP + TOOLS + SERIES

MAX_CHARS = 280
MIN_CHARS = 1


def _validate(text: str) -> None:
    """Refuse to write anything violating the gate in RULES.txt."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) < MIN_CHARS:
        raise ValueError("entry must be at least 1 character")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, over the %d-character limit "
            "(gate: %d-%d characters)" % (len(text), MAX_CHARS, MIN_CHARS, MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line: no newline characters allowed")
    try:
        text.encode("utf-8")  # gate requires UTF-8 text
    except UnicodeEncodeError as exc:
        raise ValueError("entry is not valid UTF-8 text: %s" % exc) from exc


def main() -> int:
    _validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verify exact post-write: read back and compare byte-for-byte.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if not written:
        raise ValueError("output is empty: nothing was written to entry.txt")
    if written != ENTRY:
        raise ValueError(
            "written entry.txt does not match ENTRY exactly "
            "(%d chars written, %d expected)" % (len(written), len(ENTRY))
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
