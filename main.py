"""Self-incriminating bug-report subject line.

The reporter files important downloads in the Trash "for safekeeping"
and then reports their perfectly predictable disappearance a month
later as a software bug, never noticing the blunder is entirely theirs.
"""

import os
from pathlib import Path

# One breath, subject-line voice: a complaint up front, and the
# reporter's own blunder only surfaces in the final few words.
LINE = (
    "My important downloads keep disappearing a month after "
    "I file them in the Trash for safekeeping"
)


def check(line: str) -> None:
    """Guard the deliverable contract before anything is written."""
    assert isinstance(line, str)
    assert 1 <= len(line) <= 200, f"length out of range: {len(line)}"
    assert line.strip(), "line must not be only whitespace"
    assert line == line.strip(), "no leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "must be a single line"


def main() -> None:
    check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write raw UTF-8 bytes so the output is byte-identical on every run,
    # with no platform newline translation and no trailing newline added.
    (out_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
