from ai_service import fake_ai
from service import rewrite


def test_smoke():
    status, result, tips = rewrite("甲" * 50, "正式", fake_ai)
    assert status == "改寫完成，共 50 字。送出前請再自己讀一遍。"
    assert result == "甲" * 50
    assert len(tips.splitlines()) == 3
