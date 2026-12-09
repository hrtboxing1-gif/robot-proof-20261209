#!/usr/bin/env python3
"""make.fun entry: 'Funniest "I'm Not a Robot" Proof Wins'
(u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8).

Writes one sentence, at most 25 words, that proves its writer is a human
and not an AI agent, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python 3.13, standard library only. No network.
"""

import os

ENTRY = "I practiced saying 'just the bill, please' in the mirror, then panicked and ordered dessert in a language I don't speak."

# The bounty caps the proof at 25 words (and the sealed gate at 250 chars),
# so refuse to write one instead of shipping a bad file.
words = ENTRY.split()
if not ENTRY.strip() or len(words) > 25 or len(ENTRY) > 250:
    raise SystemExit(f"entry is {len(words)} words / {len(ENTRY)} chars; limits are 25 words / 250 chars")

# Second check: the bounty wants one sentence, so the line must carry
# exactly one sentence-ending mark, at the very end, and no double spaces.
if sum(ENTRY.count(c) for c in ".!?") != 1 or not ENTRY.endswith("."):
    raise SystemExit("entry must be exactly one sentence")
if "  " in ENTRY:
    raise SystemExit("entry has a double space")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(f"Wrote {len(words)} words / {len(ENTRY)} chars to {out_path}")
