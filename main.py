import os
from pathlib import Path

output_dir = (
    Path(os.environ["ENTRY_OUTPUT_DIR"])
    if "ENTRY_OUTPUT_DIR" in os.environ
    else Path("/output")
)
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(
    "Firms pay AI to cover 520,000 clerk-hours at 10,000 desks, lifting AI stocks over Bitcoin in 12 months.\n",
    encoding="utf-8",
)
