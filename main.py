#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — entry writer.

Writes the single-sentence late excuse (under 140 characters) to
/output/entry.txt, the file the grader reads. Deterministic, stdlib only,
no network, no file reads outside this repository.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late \u2014 my dog looked at me like leaving was a betrayal, "
    "so I stayed for one more minute, and that minute lasted forty."
)


def main() -> int:
    # Gate check from the brief: exactly one sentence, under 140 characters.
    if ENTRY.count(".") != 1 or len(ENTRY) >= 140:
        print("entry fails the one-sentence / under-140 gate", file=sys.stderr)
        return 1
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(out_path, 0o644)
    # Read-back verify: the file on disk must be exactly the entry.
    with open(out_path, "r", encoding="utf-8") as f:
        if f.read().strip() != ENTRY:
            print("read-back mismatch", file=sys.stderr)
            return 1
    print(f"wrote {out_path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
