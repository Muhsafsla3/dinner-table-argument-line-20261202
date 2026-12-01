#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun entry.

Writes one unpopular food opinion (a single sentence, one line) to
``entry.txt`` in the output directory. Python 3.13, standard library only,
no network, no reads outside the repo, fully deterministic. The entry
text is written exactly as-is: one line, 1-180 characters, no trailing
newline added.
"""

import os

ENTRY = (
    "Anyone who salts their food before tasting it is admitting "
    "they don't trust the cook \u2014 or their own tongue."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
