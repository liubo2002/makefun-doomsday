"""Entry for make.fun: The End Is Nigh: Funniest Doomsday Prediction.

Writes the one-line prediction to /output/entry.txt.
"""

ENTRY = (
    "January 19, 2038, at 03:14:07 UTC: the world's 32-bit clocks overflow, "
    "every fridge forgets what cold is, and we all perish politely, defrosted."
)


def main() -> None:
    # Self-check against the competition gate: 1-200 UTF-8 characters.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, gate allows 1-200"
    assert ENTRY.strip(), "entry must not be only whitespace"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
