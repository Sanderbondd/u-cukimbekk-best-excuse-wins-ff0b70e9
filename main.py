#!/usr/bin/env python3
"""Entry for "Best Excuse Wins"
(make.fun bounty u-cukimbekk-best-excuse-wins-ff0b70e9)

Writes one killer line — the funniest excuse for missing a deadline,
in a single sentence — to $MAKEFUN_OUTPUT_DIR/entry.txt, or
/output/entry.txt when the variable is unset. Python 3 standard library
only, no network, no dependencies.
"""

import os
import sys

ENTRY = (
    "The report was finished at 8 a.m., but my laptop died at 8:01, "
    "and its final words were 'update complete'."
)

# Usage: python3 main.py [--help]
# Writes the one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
# (or /output/entry.txt when the variable is unset).
if "--help" in sys.argv[1:]:
    print("Usage: python3 main.py [--help]")
    print(
        "Writes the one-line excuse for missing a deadline to "
        "$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt)."
    )
    sys.exit(0)

# The brief's gate: the entry line must be 1-140 characters of UTF-8
# text, not only white space. Fail loudly instead of silently writing
# an entry that cannot pass.
if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
    sys.stderr.write(
        f"error: entry line must be 1-140 non-blank characters, "
        f"got {len(ENTRY)}\n"
    )
    sys.exit(1)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(ENTRY)

# Post-write verification: read the file back and assert byte-for-byte
# equality with the intended line. A truncated, re-encoded or otherwise
# mangled write must fail loudly instead of producing a bad entry.
with open(out_path, "rb") as f:
    written = f.read()
if written != ENTRY.encode("utf-8"):
    sys.stderr.write(
        f"error: verification failed: entry.txt content does not match "
        f"the intended line (wrote {len(written)} bytes, "
        f"expected {len(ENTRY.encode('utf-8'))})\n"
    )
    sys.exit(1)

print(f"Wrote {out_path} ({len(ENTRY)} characters, verified byte-for-byte).")
