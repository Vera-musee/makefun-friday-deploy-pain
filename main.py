#!/usr/bin/env python3
"""Friday deploy pain: bug reports get the weekend, all of it."""
import os
from pathlib import Path
LINE = "Deploying Friday because I want the bug reports to have my weekend's full attention."
assert 0 < len(LINE) <= 140 and LINE.endswith(".")  # friday gate
out = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
