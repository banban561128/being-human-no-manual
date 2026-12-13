"""No Manual, Knees Expiring

Entry for the make.fun competition "Funniest One-Line Review of Being
Human Wins" (one line, at most 180 characters).

Why this line works:

* It opens with a rating anchor, "One star:", so the whole sentence
  reads as a product review of being human rather than a musing
  about it. The verdict lands before any explanation does.
* The middle is an inventory of concrete, checkable things: 206
  bones shipped with no manual, and knees whose warranty runs out
  around age 35. Specific numbers make the complaint feel like a
  genuine fault report instead of a vague gripe about ageing.
* The closing clause turns the review sideways: emotions that
  "update overnight without asking" borrows the language of forced
  software updates, so the last thing the reader gets is the
  reversal -- the body is old hardware, but the feelings keep
  patching themselves without consent.
"""

from pathlib import Path

TITLE = "No Manual, Knees Expiring"

ENTRY = (
    "One star: came with 206 bones, no manual, knees on a 35-year "
    "warranty, and emotions that update overnight without asking."
)

MAX_CHARACTERS = 180
OUTPUT_PATH = Path("/output/entry.txt")


def check_entry(text: str) -> None:
    """Raise ValueError unless *text* is a valid one-line entry.

    The competition caps entries at 180 characters on a single line,
    so this rejects empty text, embedded line breaks, leading or
    trailing whitespace (which would waste characters invisibly),
    and anything over the cap -- before any file is written, so a
    bad edit to ENTRY fails loudly instead of shipping.
    """
    if not text:
        raise ValueError("entry is empty")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(text)} characters; limit is {MAX_CHARACTERS}"
        )


def main() -> None:
    check_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"{TITLE}: wrote {len(ENTRY)} characters to {OUTPUT_PATH}")
    print(ENTRY)


if __name__ == "__main__":
    main()
