"""Lesson 1.7 B：替换 SDK 请求，保留真实客户端解析和 CLI。"""

import json
from types import SimpleNamespace
from unittest.mock import Mock

import openai
import pytest

from tests.test_character_response import VALID


RAW = json.dumps(VALID)


def reply(content=RAW, reason="stop"):
    message = SimpleNamespace(content=content)
    return SimpleNamespace(choices=[SimpleNamespace(message=message, finish_reason=reason)])


def test_json_request():
    import client

    sdk = Mock()
    create = sdk.chat.completions.create
    create.return_value = reply()
    messages = [{"role": "user", "content": "请输出 JSON"}]
    result = client.model_call_json(sdk, messages, "offline", {})
    create.assert_called_once()
    kwargs = create.call_args.kwargs
    assert kwargs["response_format"] == {"type": "json_object"}
    assert not kwargs.get("stream", False)
    assert kwargs["messages"] == messages
    assert result == RAW


@pytest.mark.parametrize("response", [
    SimpleNamespace(choices=[]), reply(None), reply("  "), reply(RAW, "length"),
    reply(RAW, "content_filter"),
], ids=["no-choices", "none", "blank", "length", "filtered"])
def test_incomplete_json_response(response):
    import client

    sdk = Mock()
    sdk.chat.completions.create.return_value = response
    with pytest.raises((client.IncompleteResponseError, ValueError)):
        client.model_call_json(sdk, [], "offline", {})


def run_analysis(monkeypatch, capsys, outcome):
    import chat_cli
    import client

    sdk = Mock()
    create = sdk.chat.completions.create
    create.side_effect = [outcome]
    monkeypatch.setenv("DEEPSEEK_API_KEY", "offline-placeholder")
    monkeypatch.setattr(client, "create_client", Mock(return_value=sdk))
    monkeypatch.setattr("builtins.input", Mock(side_effect=["2", "谁在门外？", "/exit"]))
    chat_cli.main()
    create.assert_called_once()
    return create.call_args.kwargs, capsys.readouterr().out


def test_analysis_display(monkeypatch, capsys):
    # 结果与 system 提示中的示例不同，防止调试日志被当作分析结果。
    data = {"emotion": "sad", "intensity": 0.37, "action": "nod"}
    kwargs, output = run_analysis(monkeypatch, capsys, reply(json.dumps(data)))
    system, user = kwargs["messages"]
    assert system["role"] == "system" and "json" in system["content"].lower()
    assert user == {"role": "user", "content": "谁在门外？"}
    assert all(str(value) in output for value in data.values())


@pytest.mark.parametrize(("outcome", "feedback"), [
    (reply('{"emotion":'), ("JSON", "解析", "Expecting")),
    (reply("{}"), ("缺少", "字段", "校验")),
    (reply(json.dumps({**VALID, "intensity": 2})), ("范围", "越界", "校验")),
    (reply(json.dumps({**VALID, "intensity": True})), ("类型", "校验")),
    (reply(RAW, "length"), ("截断", "长度", "不完整", "过长")),
    (reply("  "), ("为空", "空白", "无回复", "不完整", "空响应")),
    (SimpleNamespace(choices=[]), ("为空", "无回复", "不完整", "空响应", "choices")),
    (openai.APITimeoutError(request=Mock(headers={})), ("超时",)),
], ids=["syntax", "missing", "range", "type", "length", "blank", "empty", "timeout"])
def test_analysis_error(monkeypatch, capsys, outcome, feedback):
    _, output = run_analysis(monkeypatch, capsys, outcome)
    assert "角色分析结果" not in output
    assert any(word in output.splitlines()[-1] for word in feedback), output


def test_analysis_after_reset_keeps_instructions(monkeypatch):
    import chat_cli
    import client

    sdk = Mock()
    create = sdk.chat.completions.create
    create.return_value = reply()
    monkeypatch.setenv("DEEPSEEK_API_KEY", "offline-placeholder")
    monkeypatch.setattr(client, "create_client", Mock(return_value=sdk))
    monkeypatch.setattr("builtins.input", Mock(side_effect=["2", "甲", "乙", "/reset", "丙", "/exit"]))
    chat_cli.main()

    assert create.call_count == 3
    for call, text in zip(create.call_args_list, ["甲", "乙", "丙"]):
        messages = call.kwargs["messages"]
        assert [item["role"] for item in messages] == ["system", "user"], text
        assert "json" in messages[0]["content"].lower()
        assert messages[1]["content"] == text
