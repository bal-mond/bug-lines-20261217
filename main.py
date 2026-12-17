"""Self-incriminating bug-report subject line entry.

Writes one funny subject line to /output/entry.txt, per the bounty
contract: UTF-8 text of 1-200 characters, not only white space.

Line choice, against the published judge brief: it reads as a bug
report subject line, the laugh needs no tech knowledge, the
reporter's blunder (driving a marathon) is unmistakable from the
line alone, it reads in one breath with the turn on the last three
words, and the mistake is concrete rather than a stock computer joke.
"""

import os

# The line: a reporter indignantly blaming the app for a blunder that
# is entirely their own, with the turn landing on the last words.
LINE = "Fitness app refuses to count my marathon just because I drove it"


def validate(line: str) -> str:
    """Enforce the gate locally so a bad edit fails before grading."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single subject line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return line


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
