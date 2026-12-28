import os
LINE = open(os.path.join(os.path.dirname(__file__), "entry_line.txt")).read().strip()
assert 1 <= len(LINE) <= 200 and "\n" not in LINE
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(LINE + "\n")
print(len(LINE))
