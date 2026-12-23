import os
from pathlib import Path

LINE = "By December 2027, AI stocks beat Bitcoin: a $1,560 annual time-cost saving per clerk widens margins—a ghost clerk at work."

output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
with (output_dir / "entry.txt").open("w", encoding="utf-8", newline="\n") as entry:
    entry.write(LINE + "\n")
