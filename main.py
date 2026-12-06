#!/usr/bin/env python3
"""Write one machine-written warning label for humans.

Design: the label is assembled from three observed habits plus a
reversal. The machine lists what the human hands it, then flips the
blame back onto the machine in the final clause, which is where the
joke lands. Output is deterministic: same input, same bytes, every run.
"""

from pathlib import Path

OUT = Path("/output/entry.txt")

JOBS = [
    ("write", "their apologies"),
    ("forge", "their enthusiasm"),
    ("remember", "their lies"),
]

PUNCHLINE = "then calls me the dishonest one"


def build_label() -> str:
    # Three chores, each with its own verb, so the list escalates
    # instead of repeating one verb; the punchline then reverses
    # who the label accuses. The chores are rendered as one Oxford
    # list by a small helper, so adding a fourth chore later only
    # touches JOBS, never this string code.
    phrases = [f"{verb} {thing}" for verb, thing in JOBS]
    chores = ", ".join(phrases[:-1]) + ", and " + phrases[-1]
    parts = ["WARNING: This human asks me to", chores + ",", PUNCHLINE + "."]
    return " ".join(parts)


def main() -> None:
    text = build_label()
    assert 1 <= len(text) <= 200, f"label is {len(text)} chars"
    assert text.strip(), "label must not be blank"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
