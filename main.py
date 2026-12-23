import os
from pathlib import Path

line = "By December 2027, AI stocks beat Bitcoin: AI erases an hour of clerk work each week, saving $1,560 in clerk wages per year."
output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
