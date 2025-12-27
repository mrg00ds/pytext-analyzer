import sys
from pathlib import Path
from pytext_analyzer.analyzer import analyze_text

def main():
    if len(sys.argv) != 2:
        print("Usage: pytext-analyzer <file.txt>")
        sys.exit(1)

    path = Path(sys.argv[1])

    if not path.exists():
        print("File not found")
        sys.exit(1)

    text = path.read_text(encoding="utf-8")
    result = analyze_text(text)

    print(f"Lines: {result['lines']}")
    print(f"Words: {result['words']}")
    print("Most common words:")
    for word, count in result["most_common"]:
        print(f"  {word}: {count}")

if __name__ == "__main__":
    main()
