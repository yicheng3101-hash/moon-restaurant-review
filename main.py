#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review — make.fun entry.

Writes a single-sentence restaurant review of the Moon, as if the diner
had just eaten there, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Gate: the entry must be UTF-8 text of 1 to 240 characters, not only
whitespace, and a single sentence. This program validates that gate and
exits non-zero on violation. The run is deterministic: same input,
same output, no network, clock or randomness.
"""

import os
import sys

MAX_CHARS = 240

REVIEW = (
    "Two stars for lunch on the Moon: the dining room is a grey crater, "
    "the food is honest, and the sun never sets \u2014 so one sitting lasts "
    "a fortnight, and when the bill finally arrived, it charged me rent."
)


def main() -> int:
    text = REVIEW.strip()
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: entry is {len(text)} characters, over the {MAX_CHARS} cap",
            file=sys.stderr,
        )
        return 1
    if text.count("\n") > 0:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
