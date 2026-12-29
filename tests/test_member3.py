from ai_client import make_fake_ask
from service import rewrite


def test_rewrite_success_with_fake_ai():
    text = "我" * 60
    reply = (
        "改寫：" + "學" * 60 + "\n"
        "建議：補充具體專案成果\n"
        "建議：加強動機連結\n"
        "建議：精簡冗字\n"
        "建議：第四條不該出現"
    )
    res = rewrite(text, "正式", make_fake_ask(reply))
    assert res["ok"] is True
    assert len(res["suggestions"]) == 3
    assert "改寫完成，共 60 字。" in res["message"]


def test_rewrite_invalid_format_with_fake_ai():
    text = "我" * 60
    res = rewrite(text, "正式", make_fake_ask("沒有正確前綴的回覆"))
    assert res["ok"] is False
    assert res["message"] == "AI 回覆格式不正確，請再試一次。"


def test_rewrite_length_ratio_warning():
    text = "我" * 60
    reply = "改寫：" + "學" * 120 + "\n建議：控制篇幅"
    res = rewrite(text, "正式", make_fake_ask(reply))
    assert res["ok"] is True
    assert "改寫後比原文長很多，請確認內容。" in res["message"]
