"""Alarm-clock text after the fifth snooze, kept under 140 characters.

Five snoozes in, the clock is no longer an alarm. It is evidence.
The joke turns on that demotion: a witness can testify at the meeting
about the promise made to it last night, blanket and all.
"""

from pathlib import Path

SNOOZE_COUNT = 5
CHARACTER_LIMIT = 140
OPENING = "Fifth snooze: I've stopped being your alarm and started being your witness"
THREAT = "get up before I tell the meeting what you promised last night"
LINE = f"{OPENING} - {THREAT}."


def build_entry_text() -> str:
    """Return the single line, checking the bounty limit as we go."""
    text = LINE.strip()
    assert SNOOZE_COUNT == 5
    assert len(text) < CHARACTER_LIMIT, len(text)
    assert "\n" not in text
    return text


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(build_entry_text().encode("utf-8"))


if __name__ == "__main__":
    main()
