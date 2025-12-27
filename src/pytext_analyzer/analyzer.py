from collections import Counter

def analyze_text(text: str) -> dict:
    lines = text.splitlines()
    words = text.split()

    return {
        "lines": len(lines),
        "words": len(words),
        "most_common": Counter(words).most_common(5)
    }
