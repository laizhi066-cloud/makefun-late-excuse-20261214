"""Late excuse entry: one single-sentence excuse, to /output/entry.txt."""
from pathlib import Path

ENTRY = "I rehearsed being on time for 20 minutes in the mirror, then the bus left while I was applauding my outfit."

# 107 chars; the bounty caps entries at 160 characters, one sentence only.
def main():
    line = ENTRY.strip()
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
