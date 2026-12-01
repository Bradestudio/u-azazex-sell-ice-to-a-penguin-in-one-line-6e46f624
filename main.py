"""Sell Ice to a Penguin in One Line — entry program (round 2).

Writes a single pitch line (1-199 characters, one line) to
/output/entry.txt (or $MAKEFUN_OUTPUT).

Stdlib only. Deterministic: the line is a fixed constant, so every run
produces byte-identical output. No network, no clock, no reads of any
file outside this repository.
"""

import os
from pathlib import Path

LINE = (
    "Hand-chipped, single-origin glacier, aged ten thousand years \u2014 "
    "one cube, and every penguin at the colony will think you married rich."
)

def resolve_output_path() -> Path:
    """Return the entry output path, honouring $MAKEFUN_OUTPUT.

    Defaults to /output/entry.txt when the variable is unset, matching
    the harness contract for this competition.
    """
    return Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))


OUTPUT_PATH = resolve_output_path()


def validate_line(line: str) -> str:
    """Check the pitch is one line of 1-199 non-blank characters."""
    assert isinstance(line, str)
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 199, f"entry length {len(line)} outside 1-199"
    assert line.strip(), "entry must not be only whitespace"
    return line


def write_entry(line: str, path: Path) -> int:
    """Write the validated line to path; return its character count."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line, encoding="utf-8")
    return len(line)


def main() -> None:
    """Validate the pitch line and write it to the output path."""
    line = validate_line(LINE)
    count = write_entry(line, OUTPUT_PATH)
    print(f"wrote {count} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
