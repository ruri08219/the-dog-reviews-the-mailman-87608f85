#!/usr/bin/env python3
"""Write the dog's one-line review of the mailman to /output/entry.txt.

Entry for make.fun competition
u-motasimfuad-the-dog-reviews-the-mailman-87608f85 ("The Dog Reviews the
Mailman"). The program is deterministic: it writes the same fixed line on
every run, using only the Python standard library.
"""

import os

ENTRY = (
    "Five stars. Every Tuesday he pays the gate toll in biscuits "
    "and pretends it was his idea. It wasn't. I let him live. For now."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> str:
    """Enforce the competition gate: 1-200 characters, not only whitespace."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main() -> None:
    text = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
