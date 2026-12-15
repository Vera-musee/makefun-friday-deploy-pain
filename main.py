#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday — one-line entry."""
import os
from pathlib import Path
LINE = "Deploying Friday because I want the bug reports to have my weekend's full attention."
# Gate: exactly one non-empty line, within the limit.
assert 0 < len(LINE) <= 280 and "\n" not in LINE
out = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
