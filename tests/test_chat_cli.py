"""Lesson 1.6 测试辅助：使用替身执行真实 CLI 控制流，不调用网络。"""

from copy import deepcopy
from unittest.mock import Mock

import openai

import chat_cli
import client


def simulated_timeout():
    """构造 SDK 的实际超时异常；请求对象仅是离线替身。"""
    return openai.APITimeoutError(request=Mock(headers={}))


def run_cli(monkeypatch, capsys, inputs, outcomes):
    """运行 CLI，返回每次模型调用的消息快照及终端输出。

    inputs：固定的用户输入序列（包括 /exit）。
    outcomes：模型调用预设的回复或异常对象。
    """
    snapshots = []
    remaining = list(outcomes)

    def fake_model_call(_client, context, model_name, model_extra_body):
        snapshots.append(deepcopy(context))
        outcome = remaining.pop(0)
        if isinstance(outcome, BaseException):
            raise outcome
        return outcome

    monkeypatch.setenv("DEEPSEEK_API_KEY", "offline-placeholder")
    monkeypatch.setattr(client, "create_client", Mock(return_value=object()))
    monkeypatch.setattr(client, "model_call", fake_model_call)
    monkeypatch.setattr("builtins.input", Mock(side_effect=["0", *inputs]))

    chat_cli.main()
    assert not remaining, "并未消耗所有预设模型结果"
    return snapshots, capsys.readouterr().out


def test_single_turn(monkeypatch, capsys):
    requests, output = run_cli(
        monkeypatch,
        capsys,
        inputs=["测试问题", "/exit"],
        outcomes=["测试回复"],
    )

    assert requests == [[{"role": "user", "content": "测试问题"}]]
    assert "测试回复" in output

def test_timeout_does_not_pollute_history(monkeypatch, capsys):
    requests, output = run_cli(
            monkeypatch,
            capsys,
            inputs=["第一轮提问", "第二轮提问", "第二轮提问", "第三轮提问", "/exit"],
            outcomes=["正常回复1", simulated_timeout(), "正常回复2", "正常回复3"],
        )

    assert len(requests)==4
    assert len(requests[0])==1
    assert len(requests[1])==3
    assert len(requests[2])==3
    assert len(requests[3])==5

    assert requests[1]==requests[2]

    assert requests[3]==[{"role": "user", "content": "第一轮提问"},  
                         {"role": "assistant", "content": "正常回复1"}, 
                         {"role": "user", "content": "第二轮提问"}, 
                         {"role": "assistant", "content": "正常回复2"}, 
                         {"role": "user", "content": "第三轮提问"}]

    assert "超时" in output
