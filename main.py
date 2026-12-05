"""Your Alarm Clock's Resignation Letter, In One Line.

Deterministic entry writer for the make.fun sprint.
This line was chosen because it keeps the clock's own voice while
covering a grievance, a final day, and a handover: years of snoozing
made it lie about the time, so it quits on Monday and passes the
job to a phone that is already ignored even more expertly.
"""

import os
from pathlib import Path

LINE = "I resign, effective Monday: after four years of being snoozed into a liar who cries 6:30 and means 7:15, I hand my duties to your phone, which you already ignore with far more practice."
TEXT = LINE + "\n"
MAX_CHARS = 199


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("text must not be empty or whitespace-only")
    if "\n" in text or "\r" in text:
        raise ValueError("text must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("text length out of range")


def main() -> None:
    validate(LINE)
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError("LINE length out of range")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
