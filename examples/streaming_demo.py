"""Lesson 1.7 离线示例。用固定片段模拟角色台词和动作数据。"""

import json
from time import sleep


def dialogue(interrupted):
    for piece in ("我", "听见", "脚步声", "了。"):
        sleep(0.25)  # 模拟等待下一块数据
        yield piece
        if interrupted and piece == "听见":
            raise ConnectionError("连接中断")


def show_dialogue(interrupted):
    history = ["上一句台词"]
    pieces = []
    print("屏幕 → ", end="")
    try:
        for piece in dialogue(interrupted):
            print(piece, end="", flush=True)
            pieces.append(piece)
    except ConnectionError as error:
        print(f" [{error}]")
    else:
        print()
        history.append("".join(pieces))
    print("历史 →", history)


def inspect_action(raw):
    # 这里只演示一条业务规则，完整字段校验留给练习。
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        print("JSON 解析失败 →", raw)
        return

    if not isinstance(data, dict) or data.get("action") not in ("look_away", "nod"):
        print("JSON 可解析，但动作无效 →", data)
        return
    print("动作通过校验 →", data["action"])


if __name__ == "__main__":
    show_dialogue(interrupted=False)
    show_dialogue(interrupted=True)
    inspect_action('{"emotion":"anxiety","intensity":0.6,"action":"look_away"}')
    inspect_action('{"emotion":"anxiety","intensity":0.6,"action":"fly"}')
    inspect_action('{"emotion":"anxiety",')
