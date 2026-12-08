"""Count words in a UTF-8 document or a line of typed text."""
import argparse
from collections import Counter
from pathlib import Path
import re


def summarize(text):
    words = re.findall(r"[^\W\d_]+(?:['’][^\W\d_]+)*", text.casefold())
    counts = Counter(word.replace("’", "'") for word in words)
    print(f"Words: {len(words)} | Unique: {len(counts)}")
    for word, count in counts.most_common(5):
        print(f"{word}: {count}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path)
    args = parser.parse_args()
    try:
        summarize(args.file.read_text(encoding="utf-8") if args.file else input("Text: "))
    except (OSError, ValueError, EOFError) as exc:
        parser.exit(2, f"Could not read text: {exc}\n")
