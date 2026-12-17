"""The Funniest Three-Word Production Outage Alert.

Exactly three words, written to /output/entry.txt
for the pairwise AI judge.
Revised after a local run: the line is unchanged, only this note added.
"""
import os

LINE = "It worked locally."

assert len(LINE.split()) == 3, LINE.split()
assert 1 <= len(LINE) <= 200, len(LINE)
assert "\n" not in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
