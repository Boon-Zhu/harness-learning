"""Lesson 1.6 独立教学示例：固定故障序列与请求快照。

运行：uv run pytest -q -s examples/reliability_demo.py
"""

from copy import deepcopy

import pytest


def fake_request(payload, outcomes, snapshots):
    # 保存调用发生时的数据，而不是保存一个以后可能被修改的引用。
    snapshots.append(deepcopy(payload))

    outcome = outcomes.pop(0)
    if isinstance(outcome, Exception):
        raise outcome
    return outcome


def test_success_timeout_success():
    outcomes = ["结果 A", TimeoutError("模拟超时"), "结果 B"]
    snapshots = []
    payload = [{"task": "A"}]

    assert fake_request(payload, outcomes, snapshots) == "结果 A"

    payload.append({"task": "B"})
    with pytest.raises(TimeoutError):
        fake_request(payload, outcomes, snapshots)

    assert fake_request(payload, outcomes, snapshots) == "结果 B"

    assert snapshots == [
        [{"task": "A"}],
        [{"task": "A"}, {"task": "B"}],
        [{"task": "A"}, {"task": "B"}],
    ]
    print("模拟请求快照:", snapshots)
