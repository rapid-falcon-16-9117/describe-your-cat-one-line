import os

LINE = "Vet note: 'Milo, 6, orange, 14 lb — ate a rubber band, a shoelace, and the vet's pen, in that order, while being examined.' The vet billed me for the pen."

assert 1 <= len(LINE) <= 200, f"entry must be 1-200 chars, got {len(LINE)}"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
