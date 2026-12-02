#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun entry.

Writes one unpopular food opinion (a single sentence, one line) to
``entry.txt`` in the output directory. Python 3.13, standard library only,
no network, no reads outside the repo, fully deterministic. The entry
text is written exactly as-is: one line, 1-180 characters, no trailing
newline added. Every run from any working directory produces the same
bytes.
"""

import os

ENTRY = (
    "Anyone who salts their food before tasting it is admitting "
    "they don't trust the cook \u2014 or their own tongue."
)


def resolve_output_dir() -> str:
    """Return the output directory: $MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def entry_path(out_dir: str) -> str:
    """Return the full path of the entry file inside out_dir."""
    return os.path.join(out_dir, "entry.txt")


def write_entry(path: str) -> None:
    """Write the exact entry text to path as UTF-8, no extra newline."""
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


def run() -> int:
    """Create the output dir and write entry.txt; return exit code 0."""
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    write_entry(entry_path(out_dir))
    return 0


def main() -> int:
    return run()


if __name__ == "__main__":
    raise SystemExit(main())
