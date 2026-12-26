import os

ENTRY = (
    "Mayo sourdough edge to edge, fill with grated sharp cheddar and "
    "Gruyère plus a pinch of salt, griddle low 3 minutes a side under a "
    "lid until deep gold and stringy; rest 1 minute, cut diagonally.\n"
)

assert ENTRY.count("\n") == 1 and ENTRY.endswith("\n")
assert len(ENTRY.strip()) <= 200, len(ENTRY.strip())
print(ENTRY, end="")
try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
except Exception:
    pass
