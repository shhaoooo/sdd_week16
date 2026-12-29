"""輸入檢查、回覆解析與結果訊息。"""
from collections.abc import Callable

from config import MAX_CHARS, MAX_TIPS, MIN_CHARS, TONES


def count_chars(text: str) -> int:
    return sum(not char.isspace() for char in text)


def parse_reply(raw: str) -> tuple[str, list[str]]:
    if not isinstance(raw, str):
        return "", []
    _, marker, rest = raw.partition("改寫：")
    if not marker:
        return "", []
    paragraphs, tips = [], []
    in_tips = False
    for line in rest.splitlines():
        stripped = line.strip()
        if stripped.startswith("建議："):
            in_tips = True
            tip = stripped.removeprefix("建議：").strip()
            if tip and len(tips) < MAX_TIPS:
                tips.append(tip)
        elif not in_tips:
            paragraphs.append(line)
    return "\n".join(paragraphs).strip(), tips


def rewrite(text: str, tone: str, ai: Callable[[str, str], str]) -> tuple[str, str, str]:
    """依序回傳狀態、改寫全文、建議。失敗時清掉上一次的結果。"""
    text = (text or "").strip()
    size = count_chars(text)
    if size == 0:
        return "請先貼上自傳內容。", "", ""
    if size < MIN_CHARS:
        return f"內容太短，請至少寫 {MIN_CHARS} 字。", "", ""
    if size > MAX_CHARS:
        return f"內容太長，請在 {MAX_CHARS} 字以內。", "", ""
    if tone not in TONES:
        return "請選擇語氣。", "", ""
    try:
        raw = ai(text, tone)
    except Exception:
        # 不把第三方錯誤或可能含敏感資訊的請求內容傳回畫面。
        return "AI 暫時無法回應，請稍後再試。", "", ""
    article, tips = parse_reply(raw)
    if not article:
        return "AI 回覆格式不正確，請再試一次。", "", ""
    n = count_chars(article)
    message = f"改寫完成，共 {n} 字。"
    if n > size * 1.5:
        message += "改寫後比原文長很多，請確認內容。"
    message += "送出前請再自己讀一遍。"
    return message, article, "\n".join(f"{i}. {tip}" for i, tip in enumerate(tips, 1))
