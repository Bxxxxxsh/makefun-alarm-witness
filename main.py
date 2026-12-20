"""The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze.

After the fifth snooze, the alarm clock stops being an alarm and becomes a witness.
"""

from pathlib import Path

LINE = (
    "Fifth snooze: I've stopped being your alarm and started being your witness - get up before I tell the meeting what you promised last night."
)


def main() -> None:
    folder = Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
