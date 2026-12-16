"""Lesson 1.6 补充回归用例：全部使用离线替身。"""

from types import SimpleNamespace
from unittest.mock import Mock

import openai
import pytest

import chat_cli
import client
from tests.test_chat_cli import run_cli


def status_error(error_type, status_code):
    request = Mock(headers={})
    response = Mock(
        request=request,
        headers={},
        status_code=status_code,
        history=[],
        next_request=None,
    )
    return error_type("offline simulated API failure", response=response, body=None)


@pytest.mark.parametrize("key", [None, "", "   "])
def test_invalid_key_stops_before_client_creation(monkeypatch, capsys, key):
    if key is None:
        monkeypatch.delenv("DEEPSEEK_API_KEY", raising=False)
    else:
        monkeypatch.setenv("DEEPSEEK_API_KEY", key)

    create = Mock()
    read_input = Mock()
    monkeypatch.setattr(client, "create_client", create)
    monkeypatch.setattr("builtins.input", read_input)
    chat_cli.main()

    create.assert_not_called()
    read_input.assert_not_called()
    assert "API Key 为空" in capsys.readouterr().out


def test_sdk_retry_and_timeout_configuration(monkeypatch):
    constructor = Mock()
    monkeypatch.setattr(client, "OpenAI", constructor)

    client.create_client("offline-placeholder", "https://api.deepseek.com")

    constructor.assert_called_once_with(
        api_key="offline-placeholder",
        base_url="https://api.deepseek.com",
        timeout=60.0,
        max_retries=1,
    )


def test_reset_and_exit(monkeypatch, capsys):
    requests, output = run_cli(
        monkeypatch, capsys,
        inputs=["第一问", "/reset", "第二问", "/exit"],
        outcomes=["第一答", "第二答"],
    )
    assert requests == [
        [{"role": "user", "content": "第一问"}],
        [{"role": "user", "content": "第二问"}],
    ]
    assert "对话历史已清空" in output


def test_empty_inputs_do_not_request_model(monkeypatch, capsys):
    requests, output = run_cli(
        monkeypatch, capsys,
        inputs=["", "   ", "有效问题", "/exit"],
        outcomes=["有效回复"],
    )
    assert requests == [[{"role": "user", "content": "有效问题"}]]
    assert output.count("输入为空") == 2


@pytest.mark.parametrize("reply", [None, "", "   "])
def test_empty_reply_preserves_completed_history(monkeypatch, capsys, reply):
    requests, output = run_cli(
        monkeypatch, capsys,
        inputs=["第一问", "第二问", "第二问", "/exit"],
        outcomes=["第一答", reply, "第二答"],
    )
    assert len(requests) == 3
    assert requests[1] == requests[2] == [
        {"role": "user", "content": "第一问"},
        {"role": "assistant", "content": "第一答"},
        {"role": "user", "content": "第二问"},
    ]
    assert "模型无回复" in output


def test_empty_sdk_choices_returns_none():
    sdk = Mock()
    sdk.chat.completions.create.return_value = SimpleNamespace(choices=[])

    assert client.model_call(sdk, [], "deepseek-flash", {}) is None


@pytest.mark.parametrize("kind,feedback", [
    ("connection", "连接失败"),
    ("rate_limit", "限流"),
])
def test_recoverable_api_error_preserves_history(monkeypatch, capsys, kind, feedback):
    if kind == "connection":
        fault = openai.APIConnectionError(request=Mock(headers={}))
    else:
        fault = status_error(openai.RateLimitError, 429)

    requests, output = run_cli(
        monkeypatch, capsys,
        inputs=["第一问", "第二问", "第二问", "/exit"],
        outcomes=["第一答", fault, "第二答"],
    )
    assert len(requests) == 3
    assert requests[1] == requests[2] == [
        {"role": "user", "content": "第一问"},
        {"role": "assistant", "content": "第一答"},
        {"role": "user", "content": "第二问"},
    ]
    assert feedback in output


def test_auth_error_ends_session(monkeypatch, capsys):
    monkeypatch.setenv("DEEPSEEK_API_KEY", "offline-placeholder")
    monkeypatch.setattr(client, "create_client", Mock(return_value=object()))
    call = Mock(side_effect=status_error(openai.AuthenticationError, 401))
    read_input = Mock(side_effect=["0", "测试问题"])
    monkeypatch.setattr(client, "model_call", call)
    monkeypatch.setattr("builtins.input", read_input)

    try:
        chat_cli.main()
    except SystemExit as exc:
        assert exc.code in (None, 0)

    assert read_input.call_count == 2
    assert call.call_count == 1
    assert "检查API Key" in capsys.readouterr().out


def test_interrupt_during_input(monkeypatch, capsys):
    requests, _ = run_cli(monkeypatch, capsys, [KeyboardInterrupt()], [])
    assert requests == []


def test_interrupt_during_model_call(monkeypatch, capsys):
    requests, _ = run_cli(monkeypatch, capsys, ["测试问题"], [KeyboardInterrupt()])
    assert requests == [[{"role": "user", "content": "测试问题"}]]
