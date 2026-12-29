from ai_client import make_fake_ask
from service import rewrite


def test_member2_success_message_and_suggestions():
    fake = make_fake_ask(
        "改寫：具備資料分析與跨團隊溝通經驗，能快速融入專案並穩定產出。\n"
        "建議：補充量化成果。\n"
        "建議：精簡開場敘述。\n"
        "建議：強化動機連結。\n"
        "建議：這第 4 條應該被截斷。"
    )

    result = rewrite("測" * 60, "親切", fake)

    assert result["ok"] is True
    assert result["rewritten"] == "具備資料分析與跨團隊溝通經驗，能快速融入專案並穩定產出。"
    assert result["message"].startswith("改寫完成，共 ")
    assert result["message"].endswith("送出前請再自己讀一遍。")
    assert len(result["suggestions"]) == 3