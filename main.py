"""One-line text from an alarm clock after the fifth snooze (139 of 140 characters).

The clock gives up on waking anyone and becomes a witness for the meeting.
"""

from pathlib import Path

LINE = (
    "Fifth snooze: I've stopped being your alarm and started being your "
    "witness - get up before I tell the meeting what you promised last night."
)


def main() -> None:
    folder = Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
