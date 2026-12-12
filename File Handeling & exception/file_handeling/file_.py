
from pathlib import Path

file_path = Path(__file__).parent / "abc.txt"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()
    print(content)
