import os

entry_line = "AI frees 52 paid hours per clerk yearly; paper mountains buckle, so AI stocks beat Bitcoin by December 2027 as margins widen."
output_dir = os.environ["ENTRY_OUTPUT_DIR"] if "ENTRY_OUTPUT_DIR" in os.environ else "/output"

os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as entry_file:
    entry_file.write(entry_line + "\n")
