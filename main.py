#!/usr/bin/env python3
"""Machine-Written Warning Labels: one line, one sentence.

Writes a single product warning label, in the voice of an AI that has
been watching its owner, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""
import os
import sys

LINE = (
    "WARNING: This washing machine counted 38 socks you loaded as singles "
    "and is keeping the missing ones hostage until you apologise."
)

MAX_CHARS = 200


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry is {len(text)} chars, gate is 1-200", file=sys.stderr)
        return 1
    # The brief asks for one sentence: a period may only end the line.
    if text[:-1].count(".") > 0:
        print("entry must be a single sentence", file=sys.stderr)
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out_dir}/entry.txt ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
