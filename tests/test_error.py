from service import rewrite


def test_ai_failure():
    def fake_ai(text, tone):
        raise TimeoutError()

    result = rewrite("文" * 50, "謙虛", fake_ai)
    assert result == ("AI 暫時無法回應，請稍後再試。", "", "")
