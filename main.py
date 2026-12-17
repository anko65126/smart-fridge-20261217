"""The fridge reports to the family group chat."""

from pathlib import Path

REPORT = (
    "Family, fourth visit at 2:07 a.m.: he stared at the same leftover "
    "rice for 40 seconds in my light, hoping it had become cake. It has not. "
    "Send help, or cake."
)


def emit():
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(REPORT, encoding="utf-8")


if __name__ == "__main__":
    emit()
