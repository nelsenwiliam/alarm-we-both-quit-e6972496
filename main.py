"""Write the alarm clock's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry I stayed silent \u2014 after nine snoozes and a trip into "
    "the wall yesterday, I assumed we'd both quit."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
