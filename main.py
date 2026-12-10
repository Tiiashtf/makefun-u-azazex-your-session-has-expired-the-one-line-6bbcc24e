"""Your Session Has Expired — writes one painful line to /output/entry.txt."""

import os

LINE = (
    "Your session has expired, taking your 47-field form with it; "
    "log in again and prove you're not a robot to the site that "
    "just forgot who you are."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 199, "line must fit the 199-character gate"
    assert "\n" not in line, "line must be a single line"
    assert line == " ".join(line.split()), "line must have no stray spacing"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
