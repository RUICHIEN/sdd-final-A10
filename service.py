"""應用邏輯層：檢查輸入、計算字數、解析 AI 回覆。"""
from config import MIN_CHARS, MAX_CHARS, TONES, SUGGESTION_COUNT, LENGTH_RATIO

def count_chars(text):
    return sum(not char.isspace() for char in text)

def parse_reply(reply):
    if not isinstance(reply, str) or "改寫：" not in reply:
        return None, []
    body = reply.split("改寫：", 1)[1]
    lines, suggestions = [], []
    reading_suggestions = False
    for line in body.splitlines():
        stripped = line.strip()
        if stripped.startswith("建議："):
            reading_suggestions = True
            suggestion = stripped[len("建議："):].strip()
            if suggestion:
                suggestions.append(suggestion)
        elif not reading_suggestions:
            lines.append(line)
    return "\n".join(lines).strip(), suggestions[:SUGGESTION_COUNT]

def _result(ok, message, rewritten="", suggestions=None):
    return {"ok": ok, "message": message, "rewritten": rewritten,
            "suggestions": suggestions or []}

def rewrite(text, tone, ask):
    if not text or not text.strip():
        return _result(False, "請先貼上自傳內容。")
    original_count = count_chars(text)
    if original_count < MIN_CHARS:
        return _result(False, f"內容太短，請至少寫 {MIN_CHARS} 字。")
    if original_count > MAX_CHARS:
        return _result(False, f"內容太長，請在 {MAX_CHARS} 字以內。")
    if tone not in TONES:
        return _result(False, "請選擇語氣。")
    try:
        reply = ask(text, tone)
    except Exception:
        return _result(False, "AI 暫時無法回應，請稍後再試。")
    rewritten, suggestions = parse_reply(reply)
    if not rewritten:
        return _result(False, "AI 回覆格式不正確，請再試一次。")
    n = count_chars(rewritten)
    message = f"改寫完成，共 {n} 字。"
    if n > original_count * LENGTH_RATIO:
        message += "改寫後比原文長很多，請確認內容。"
    message += "送出前請再自己讀一遍。"
    return _result(True, message, rewritten, suggestions)
