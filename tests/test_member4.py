from service import rewrite


def long_fake_ai(text: str, tone: str) -> str:
    return (
        "改寫：" + "字" * 100 + "\n"
        "建議：開頭可以直接點出申請動機。\n"
        "建議：補充具體的專案成果。"
    )


def test_rewrite_too_long_warning():
    sample = "測" * 60
    result = rewrite(sample, "正式", long_fake_ai)
    assert result["ok"] is True
    assert "改寫完成，共 100 字。" in result["message"]
    assert "改寫後比原文長很多，請確認內容。" in result["message"]
    assert result["rewritten"] == "字" * 100
    assert len(result["suggestions"]) == 2
