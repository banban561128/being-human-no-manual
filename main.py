"""Entry for make.fun: "Funniest One-Line Review of Being Human Wins".

Title: No Manual, Knees Expiring

A customer review of the human product: a rating anchor up front, a concrete parts list (206 bones, knees expiring at 35), and the final complaint saved for last -- emotions updating overnight without consent. Specific, physical, and instantly recognisable.

Running this module writes exactly that line to /output/entry.txt, after
checking it is a single line of 1-180 characters (the competition
gate). The line is 121 characters.
"""

import os

ENTRY = 'One star: came with 206 bones, no manual, knees on a 35-year warranty, and emotions that update overnight without asking.'

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 180


def validate_entry(text: str) -> None:
    """Check the entry against the competition gate: one line, in range, no padding."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
