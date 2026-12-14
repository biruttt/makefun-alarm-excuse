"""Write the one-line alarm-clock excuse entry to the grader's output path."""

import os
from pathlib import Path

# The joke: the alarm reframes oversleeping as generous life coaching --
# it did not fail to ring, it was kindly letting you start becoming better.
# Snoozing becomes a gift the clock gave on purpose, not a failure,
# and the smug kindness of that excuse is what makes the line land.
ENTRY = "I didn't ignore you; I was giving you a five-minute head start to become a better version of yourself."


def output_path() -> Path:
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return Path(explicit)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
