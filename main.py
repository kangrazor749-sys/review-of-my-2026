"""Write the entry line to /output/entry.txt.

One fixed line, under the 160-character cap.
MAKEFUN_OUTPUT_DIR stands in for /output outside the grader.
"""

import os
from pathlib import Path

OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
LINE = "2026: a slow-burn comedy where the hero kept saying 'next week' until the credits rolled over an unmade bed and 47 open tabs."


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise SystemExit(f"line is {len(LINE)} characters, over the cap")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

# Entry: 2026 reviewed as a slow-burn comedy of procrastination, closing on an unmade bed and 47 open windows.
