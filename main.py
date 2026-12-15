"""Day 3 of the quick fix — a one-line entry for the make.fun Quick Fix bounty."""

import os

LINE = (
    "Day 3 of the quick fix: button label corrected, brand-new database live, "
    "and Priya from accounting is now user_4471 — please log in again, everyone!"
)


def main() -> None:
    # Guard the bounty limit before writing: the entry must stay 1-280 chars.
    assert 1 <= len(LINE) <= 280, f"entry line is {len(LINE)} chars, must be 1-280"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
