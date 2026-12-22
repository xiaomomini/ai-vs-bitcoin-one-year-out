import os
from pathlib import Path

line = "AI frees 52 hours yearly per $60k clerk, $1,500 in the till; so AI stocks beat Bitcoin by December 2027 as margins widen."
output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
