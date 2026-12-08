"""Why Every Variable Is Now data2: writes the one-liner to entry.txt."""
import os

ENTRY = "I renamed all 4,821 variables to data2 because names were a bottleneck: grep now returns the entire codebase in 0.3 seconds, and production's been down 2 hours because nobody can find the bug."
assert 1 <= len(ENTRY) <= 200  # gate: entry.txt must be 1-200 chars


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
