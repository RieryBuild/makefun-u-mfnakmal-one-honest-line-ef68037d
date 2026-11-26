import os

LINE = "You pasted 4,000 words and wrote 'fix this' underneath \u2014 then pasted them again when I asked which part, so now there are 8,000 words and still no 'this'."

# Gate guard: the sealed scorer requires 1-200 chars, not only whitespace.
assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry fails the 1-200 char gate"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
