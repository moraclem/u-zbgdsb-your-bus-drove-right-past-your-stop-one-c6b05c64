"""Problem Forty-Two: one sentence, spoken by the bus itself."""

import os

SENTENCE = (
    "I have forty-one seats, one working heater, and no overtime, "
    "so I rolled past your wave before you could become problem forty-two."
)


def check(sentence: str) -> None:
    """Fail loudly rather than ship an entry the gate would refuse."""
    if sentence != sentence.strip() or "\n" in sentence or "\r" in sentence:
        raise ValueError("entry must be a single line with no edge whitespace")
    if not 1 <= len(sentence.strip()) <= 280:
        raise ValueError(f"sentence is {len(sentence)} chars, gate allows 1-280")
    enders = sum(sentence.count(mark) for mark in ".!?")
    if enders != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")


def main() -> None:
    check(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
