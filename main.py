"""Last Cookie Excuse: A One-Line Comedy Bout.

Writes one funny excuse line (at most 120 characters) to
/output/entry.txt, falling back to ./entry.txt when /output is
not writable (e.g. a local run).
"""

import os
from pathlib import Path

# Revision: replaced the flat "lonely cookie" pity excuse with a
# rescue mission — the cookie asks for help, and the hiding place
# is the punchline, so the excuse lands in one read.
ENTRY = (
    "The last cookie whispered, 'Save me from Uncle Dave,' so I "
    "hid it in the safest place I know: me."
)
MAX_CHARS = 120


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")


def main() -> None:
    validate(ENTRY)
    destination = Path(os.environ.get("OUTPUT_FILE", "/output/entry.txt"))
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(ENTRY, encoding="utf-8")
    except OSError:
        destination = Path("./entry.txt")
        destination.write_text(ENTRY, encoding="utf-8")
    print(f"{ENTRY} ({len(ENTRY)} chars) -> {destination}")


if __name__ == "__main__":
    main()
