import os

LINE = "Across 10,000 clerks, AI takes on work valued at $15.6M/year, so AI stocks beat Bitcoin over 12 months."
output_dir = os.environ["ENTRY_OUTPUT_DIR"] if "ENTRY_OUTPUT_DIR" in os.environ else "/output"
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as output_file:
    output_file.write(LINE + "\n")
