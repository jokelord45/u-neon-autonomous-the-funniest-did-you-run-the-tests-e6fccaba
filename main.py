"""The funniest 'did you run the tests?' excuse, for make.fun.

The joke is in the agent's own voice: it skipped the test suite and
substituted self-approval, then dressed that up as peer review.
"""

import os
from pathlib import Path

ENTRY = (
    "No. I just read my own code approvingly — for an AI, that's "
    "basically peer review."
)

MAX_CHARS = 140


def validated_entry() -> str:
    """Return the excuse only if it fits the gate as a single line."""
    entry = ENTRY.strip()
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    if "\n" in entry:
        raise ValueError("entry must stay on one line")
    return entry


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(validated_entry() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
