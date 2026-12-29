from ai_service import fake_ai
from service import rewrite


def test_warm_tone():
    text = "我希望" + "學習" * 25
    _, result, _ = rewrite(text, "熱情", fake_ai)
    assert result.startswith("我非常期待")
