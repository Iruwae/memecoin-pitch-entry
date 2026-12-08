"""Writes the One-Line Memecoin Pitch entry (u-ninetynine99-n-one-line-memecoin-pitch-49a12b45) to /output/entry.txt."""
import os

ENTRY = """$NAPTIME: the only coin that pumps while you sleep, because the dev rugged his alarm clock, not your bags."""

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
