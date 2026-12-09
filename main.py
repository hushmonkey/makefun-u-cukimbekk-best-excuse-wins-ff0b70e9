#!/usr/bin/env python3
from pathlib import Path
import os

# ponytail: one static line; no generator needed. ENTRY_OUT override for local tests only; grader default /output/entry.txt
LINE = "I finished it and emailed it to myself; my spam filter filed my career under promotions."

def main() -> None:
    target = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    out = Path(target)
    out.parent.mkdir(parents=True, exist_ok=True)
    # ponytail: no trailing newline on purpose; the gate counts the raw file text, and 1-140 needs no extra byte
    out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
