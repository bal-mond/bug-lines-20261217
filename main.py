"""Self-incriminating bug-report subject line entry.

Writes one funny subject line to /output/entry.txt, per the bounty
contract (UTF-8 text, 1-200 characters).
"""

import os

# The line: a reporter indignantly blaming the app for a blunder that
# is entirely their own, with the turn landing on the last words.
LINE = "Fitness app refuses to count my marathon just because I drove it"


def main() -> None:
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
