"""Sell Ice to a Penguin in One Line — entry program.

Writes a single pitch line (1-199 characters, one line) to /output/entry.txt.

Stdlib only. Deterministic: the line is a fixed constant, so every run
produces byte-identical output. No network, no clock, no reads of any file
outside this repository.
"""

import os
from pathlib import Path

LINE = (
    "Hand-chipped, single-origin glacier, aged ten thousand years \u2014 "
    "one cube, and every penguin at the colony will think you married rich."
)

OUTPUT_PATH = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))


def main() -> None:
    # Gate: one line, 1-199 characters, not only whitespace.
    assert isinstance(LINE, str)
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 199, f"entry length {len(LINE)} outside 1-199"
    assert LINE.strip(), "entry must not be only whitespace"

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
