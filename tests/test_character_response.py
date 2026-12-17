"""Lesson 1.7 任务 A。直接测试解析函数，不调用模型。"""

import json

import pytest

from parse_character_response import parse_character_response


VALID = {"emotion": "anxiety", "intensity": 0.6, "action": "look_away"}


@pytest.mark.parametrize("expected", [
    VALID,
    {"emotion": "happy", "intensity": 0, "action": "smile"},
    {"emotion": "sad", "intensity": 1, "action": "nod"},
])
def test_valid_response(expected):
    result = parse_character_response(json.dumps(expected))
    assert isinstance(result, dict)
    assert result == expected


def check_rejected(raw):
    with pytest.raises(ValueError) as error:
        parse_character_response(raw)
    assert str(error.value).strip(), "调用方需要具体的错误原因"


@pytest.mark.parametrize("field", ["intensity", "emotion", "action"])
def test_missing_field(field):
    data = VALID.copy()
    del data[field]
    check_rejected(json.dumps(data))


@pytest.mark.parametrize(("field", "value"), [
    ("intensity", 1.5), ("intensity", -0.1), ("intensity", "0.5"),
    ("intensity", True), ("intensity", False), ("intensity", None),
    ("emotion", "unknown"), ("action", "fly"),
    ("emotion", []), ("action", {}),
])
def test_invalid_field(field, value):
    check_rejected(json.dumps({**VALID, field: value}))


@pytest.mark.parametrize("raw", ["", "   ", '{"emotion":', "[]", "null", '42',
                                 '["emotion", "action", "intensity"]'])
def test_invalid_document(raw):
    check_rejected(raw)
