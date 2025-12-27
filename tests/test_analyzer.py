from pytext_analyzer.analyzer import analyze_text

def test_analyze_text_basic():
    text = "hello world\nhello"
    result = analyze_text(text)

    assert result["lines"] == 2
    assert result["words"] == 3
    assert ("hello", 2) in result["most_common"]
