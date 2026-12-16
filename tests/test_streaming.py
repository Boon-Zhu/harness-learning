"""以终端字符串选择模式，保留真实 CLI 和 client，仅替换 SDK 与输入。"""

from copy import deepcopy
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

import chat_cli
import client
from tests.test_chat_cli import simulated_timeout


def chunk(text=None, reason=None):
    delta = SimpleNamespace(content=text)
    return SimpleNamespace(choices=[SimpleNamespace(delta=delta, finish_reason=reason)])


def run_stream(monkeypatch, questions, streams):
    requests = []
    replies = iter(streams)

    def create(**kwargs):
        assert kwargs.get("stream") is True
        requests.append(deepcopy(kwargs["messages"]))
        return iter(next(replies))

    sdk = Mock()
    sdk.chat.completions.create.side_effect = create
    monkeypatch.setenv("DEEPSEEK_API_KEY", "offline-placeholder")
    monkeypatch.setattr(client, "create_client", Mock(return_value=sdk))
    monkeypatch.setattr("builtins.input", Mock(side_effect=["1", *questions, "/exit"]))
    chat_cli.main()
    return requests


def test_stream_display_and_history(monkeypatch, capsys):
    def first_reply():
        yield SimpleNamespace(choices=[])
        yield chunk("")
        yield chunk("青")
        assert capsys.readouterr().out.endswith("青"), "下一块到达前应已打印第一块"
        yield chunk("竹", "stop")

    requests = run_stream(monkeypatch, ["代号", "继续"], [
        first_reply(), [chunk("好"), chunk(None, "stop")],
    ])
    assert requests[1] == [
        {"role": "user", "content": "代号"},
        {"role": "assistant", "content": "青竹"},
        {"role": "user", "content": "继续"},
    ]
    assert capsys.readouterr().out.lstrip().startswith("竹")


def timeout_after_text():
    yield chunk("半句")
    raise simulated_timeout()


@pytest.mark.parametrize("failure", [
    [chunk("半句"), chunk(None, "length")],
    [chunk("半句", "length")],
    [chunk("半句")],
    [chunk("   "), chunk(None, "stop")],
    timeout_after_text(),
], ids=["length", "length-with-text", "missing-stop", "blank", "timeout"])
def test_failed_turn_keeps_history(monkeypatch, failure):
    requests = run_stream(monkeypatch, ["第一问", "重试题", "重试题"], [
        [chunk("第一答"), chunk(None, "stop")],
        failure,
        [chunk("完整回答"), chunk(None, "stop")],
    ])
    assert requests[1] == requests[2] == [
        {"role": "user", "content": "第一问"},
        {"role": "assistant", "content": "第一答"},
        {"role": "user", "content": "重试题"},
    ]


def test_nonstream_mode(monkeypatch, capsys):
    sdk = Mock()
    choice = SimpleNamespace(message=SimpleNamespace(content="普通回复"))
    sdk.chat.completions.create.return_value = SimpleNamespace(choices=[choice])
    monkeypatch.setenv("DEEPSEEK_API_KEY", "offline-placeholder")
    monkeypatch.setattr(client, "create_client", Mock(return_value=sdk))
    monkeypatch.setattr("builtins.input", Mock(side_effect=["0", "普通问题", "/exit"]))
    chat_cli.main()
    create = sdk.chat.completions.create
    create.assert_called_once()
    assert not create.call_args.kwargs.get("stream", False)
    assert "普通回复" in capsys.readouterr().out


@pytest.mark.parametrize(("chunks", "expected"), [
    ([chunk("青"), chunk("竹"), chunk(None, "stop")], "青竹"),
    ([SimpleNamespace(choices=[]), chunk(""), chunk("竹", "stop")], "竹"),
    ([chunk(None, "stop")], ""),
    ([chunk(None, "length")], None),
    ([chunk("半句", "length")], None),
    ([], None),
], ids=["multi", "text-stop", "empty-stop", "empty-length", "text-length", "no-stop"])
def test_client_stream(chunks, expected):
    """只检查生成器。None 表示应抛异常，空字符串由 CLI 判断是否可提交。"""
    sdk = Mock()
    sdk.chat.completions.create.return_value = iter(chunks)
    stream = client.model_call_stream(sdk, [], "offline", {})
    if expected is None:
        with pytest.raises(client.IncompleteResponseError):
            list(stream)
    else:
        assert "".join(stream) == expected


def test_stream_prints_reply_once(monkeypatch, capsys):
    """只运行一轮，避免下一轮请求的历史调试输出重复包含正文。"""
    run_stream(monkeypatch, ["代号"], [[chunk("青"), chunk("竹"), chunk(None, "stop")]])
    output = capsys.readouterr().out
    assert output.count("青竹") == 1, "逐块显示后不应再打印完整正文"
