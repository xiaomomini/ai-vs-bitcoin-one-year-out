import os

line = "520,000 clerk-hours a year become paid software invoices; vendor earnings lift AI stocks over Bitcoin by December 2027."
output_dir = os.environ.get("ENTRY_OUTPUT_DIR") or "/output"
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as output_file:
    output_file.write(line + "\n")
