#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Writes a single brutally honest sentence about work to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only; fully deterministic.
"""

import os

ENTRY = (
    "Your boss doesn't want you to be efficient, they want you to look "
    "busy, because busy is the only proof of work they understand."
)


def main() -> None:
    # Gate self-check: 1-200 chars, non-blank, exactly one sentence.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, "entry length out of gate"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
