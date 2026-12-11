import os

ENTRY_TEXT = (
    "Your session expired and took your unsaved work with it — "
    "but relax, we kept every ad you scrolled past. "
    "Those are forever. Please log in again."
)

assert "\n" not in ENTRY_TEXT
assert len(ENTRY_TEXT) <= 199

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY_TEXT)
