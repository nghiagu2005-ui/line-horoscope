# Writes the entry line for the Funniest One-Line Programmer Horoscope
# bounty to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
import os

LINE = ("Fortune smiles this week: your code passes review untouched, "
        "your on-call stays silent, and the bug from March finally "
        "introduces itself at standup.")

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(len(LINE), "chars")
