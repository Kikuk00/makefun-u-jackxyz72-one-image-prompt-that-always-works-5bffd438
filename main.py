#!/usr/bin/env python3
"""Write a reusable two-line image prompt entry.

Line 1 is a subject-agnostic image-generation prompt. Line 2 names the
one concrete visual detail that prompt forces. The whole file stays
within the 140-character gate.
"""

import os
from pathlib import Path

LINE_1 = (
    "[subject] where it belongs, eye-level 35mm photo, one shaft of "
    "4pm side light, dust motes drifting in it, muted"
)
LINE_2 = "dust motes in the shaft"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(
        LINE_1 + "\n" + LINE_2 + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
