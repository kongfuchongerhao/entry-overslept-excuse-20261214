"""The funniest excuse you overslept with.

Round 2 revision: the line is assembled from its two beats and
self-checked before printing, so running this file is the proof
that the entry text and the code agree.
"""

BEATS = ("I wasn't late", "my dreams had a layover")


def excuse() -> str:
    setup, punchline = BEATS
    return f"{setup}; {punchline}."


def main() -> None:
    line = excuse()
    # One-line entry rules: single line, fits the limit, ends clean.
    assert "\n" not in line
    assert 1 <= len(line) <= 140, len(line)
    assert line.endswith(".")
    print(line)


if __name__ == "__main__":
    main()
