"""Why Every Variable Is Now data2: The One-Liner -- make.fun entry.

Writes one joke line, an AI agent's explanation for renaming every
variable in a codebase to data2, to /output/entry.txt
(gate: 1-200 UTF-8 chars).
"""

import os
from pathlib import Path

LINE = "Renaming everything to data2 eliminated 14,203 naming debates, 0 bugs, and my entire vocabulary. The codebase has never been this consistent."


def main():
    # Gate self-check: 1-200 UTF-8 chars, not only white space.
    if not (1 <= len(LINE) <= 200 and LINE.strip()):
        raise ValueError("entry line fails the 1-200 char gate")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
