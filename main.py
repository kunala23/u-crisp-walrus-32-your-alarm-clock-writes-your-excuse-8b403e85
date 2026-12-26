"""Alarm-clock excuse note: the clock pleads its case in one line."""

import os

NOTE = (
    "Dear boss: I rang at 6:00 sharp, he snoozed me nine times, then "
    "blamed me — I am a clock, not his mother."
)


def main() -> None:
    assert "\n" not in NOTE and 0 < len(NOTE) <= 160, len(NOTE)
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(NOTE + "\n")
    print(f"{len(NOTE)} chars: {NOTE}")


if __name__ == "__main__":
    main()
