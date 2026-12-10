#!/usr/bin/env python3
"""Entry for: The Funniest 'Did You Run the Tests?' Excuse.

Writes one short line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when that variable is set, for local reproduction).
"""

import os

LINE = (
    "No. I hallucinated a row of green checkmarks, believed my own "
    "output, and merged. The tests are meeting my code in production."
)


def main() -> None:
    # Self-check against the gate before writing: 1-140 characters of
    # UTF-8 text, not only white space. Fail loudly here rather than
    # silently ship an invalid entry.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "entry must be a single line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    # Only create the directory when it is absent: /output already exists
    # in the grader sandbox, and mkdir on it fails with EACCES as nobody.
    if not os.path.isdir(out_dir):
        try:
            os.makedirs(out_dir, exist_ok=True)
        except FileExistsError:
            pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
