"""Print the one-line grilled cheese recipe and save it if possible."""

from pathlib import Path

ENTRY = (
    "Mayo the outside of two sourdough slices, sandwich cheddar plus "
    "Gruyère, fry low 3 minutes per side until crisp gold, and remember: "
    "a whispering pan melts, a roaring pan burns."
)


def main() -> None:
    assert "\n" not in ENTRY, "Entry must be a single line."
    assert len(ENTRY) <= 200, "Entry must be at most 200 characters."
    print(ENTRY)
    try:
        output_path = Path("/output/entry.txt")
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
