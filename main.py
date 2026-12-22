import os
from pathlib import Path

LINE = "A clerk gets one hour back weekly, 52 hours yearly; AI stocks beat Bitcoin as output per paid hour lifts margins."
output_dir = Path(os.environ["ENTRY_OUTPUT_DIR"] if "ENTRY_OUTPUT_DIR" in os.environ else "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
