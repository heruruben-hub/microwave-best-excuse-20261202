#!/usr/bin/env python3
"""Write the microwave's best excuse to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "I quit heating months ago; I just keep spinning your leftovers "
    "so they get the full tour before you eat them cold."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry must be 1-280 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert "#" not in ENTRY, "entry must not contain hashtags"
    assert ENTRY.strip(), "entry must not be only whitespace"
    # A single sentence: exactly one terminal punctuation mark, at the end.
    assert ENTRY.endswith("."), "entry must end with a full stop"
    assert sum(ENTRY.count(mark) for mark in ".!?") == 1, (
        "entry must be a single sentence"
    )

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
