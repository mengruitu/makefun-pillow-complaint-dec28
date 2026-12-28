from pathlib import Path

line = "You flip me to the cool side like I’ve had time to make more cold."
output = Path("/output")
if output.is_dir():
    (output / "entry.txt").write_text(line + "\n", encoding="utf-8")
print(line)
