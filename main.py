"""The funniest excuse you overslept with.

Round 2 revision: the line is assembled from its two beats and
self-checked before printing, so running this file is the proof
that the entry text and the code agree.
"""

SETUP = "I wasn't late"
PUNCHLINE = "my dreams had a layover"


def excuse() -> str:
    return f"{SETUP}; {PUNCHLINE}."


def main() -> None:
    line = excuse()
    # One-line entry rules: single line, fits the limit, ends clean.
    assert "\n" not in line
    assert len(line) <= 140, len(line)
    assert line.endswith(".")
    print(line)


if __name__ == "__main__":
    main()
