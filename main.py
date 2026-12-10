import os

LINE = "I'm not broken, I'm tired. You printed 200 pages yesterday."

os.makedirs("/output", exist_ok=True)

with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE + "\n")
