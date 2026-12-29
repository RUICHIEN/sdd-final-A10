
import pytest
from service import rewrite
from ai_client import make_fake_ask


@pytest.mark.parametrize("length, expected", [
    (49, False),
    (50, True),
    (800, True),
    (801, False),
])
def test_text_length(length, expected):
    fake = make_fake_ask("改寫：這是改寫後的自傳。")
    result = rewrite("測" * length, "正式", fake)

    assert result["ok"] is expected
