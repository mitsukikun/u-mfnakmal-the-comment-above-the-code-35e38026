import os

line = (
    "The sleep(1) below is load-bearing. "
    "Remove it and payments fail in a way no log has ever explained. "
    "I have tried. Twice."
)

# entry must be at most 200 characters
assert len(line) <= 200

os.makedirs("/output", exist_ok=True)

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
