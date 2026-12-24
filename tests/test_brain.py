import json

import pytest

from bot.brain import _extract_json


@pytest.mark.parametrize(
    "text",
    ['[{"a": 1}]', '```json\n[{"a": 1}]\n```', 'Here:\n[{"a": 1}]\nDone.'],
)
def test_extract_json(text):
    assert _extract_json(text) == [{"a": 1}]


def test_extract_json_rejects_text_without_json():
    with pytest.raises(json.JSONDecodeError):
        _extract_json("no data")
