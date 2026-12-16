"""Missed the 9 AM Call? Best One-Line Excuse Wins.

Writes one excuse line, at most 120 characters, to /output/entry.txt.
The judge wants believable, funny, tight, and no alarm-clock or
traffic cliches. So the excuse is a calendar mix-up: the speaker
showed up early, presented to nobody, and only then checked.
That specific six-minute detail is what makes it sting.
"""

import os

LINE = (
    "I joined at 8:59 and presented the update to nobody "
    "for six minutes before checking it was last Tuesday's invite."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
