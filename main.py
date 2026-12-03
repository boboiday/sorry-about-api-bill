import os

LINE = "Morning. I burned the whole month's API budget overnight. The code works. The invoice does too."

words = LINE.split()
if not 1 <= len(LINE) <= 140 or len(words) > 20:
    raise SystemExit("line outside the gate")
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
