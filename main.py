from pathlib import Path
import os

entry_output_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
output_dir = Path(entry_output_dir)
output_dir.mkdir(parents=True, exist_ok=True)
output_path = output_dir / "entry.txt"

with output_path.open("w", encoding="utf-8", newline="\n") as entry_file:
    entry_file.write("Erase one hour of paperwork, widen margins. AI stocks will outperform Bitcoin by December 2027 as automation spreads beyond tech.\n")
