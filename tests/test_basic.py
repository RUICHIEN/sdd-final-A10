
from service import rewrite
from ai_client import make_fake_ask


def test_basic_rewrite():
    fake = make_fake_ask(
        "改寫：這是一段改寫後的自傳。"
        "\n建議：補充具體經歷。"
    )

    result = rewrite("測" * 50, "正式", fake)

    assert result["ok"] is True
    assert result["rewritten"] == "這是一段改寫後的自傳。"
