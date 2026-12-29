from ai_service import fake_ai
from service import rewrite


def test_max_length():
    text = "文" * 800
    status, result, _ = rewrite(text, "正式", fake_ai)
    assert result == text
    assert "共 800 字" in status
