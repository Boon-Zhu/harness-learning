"""Lesson 1.4 教学示例：三轮会话的请求消息快照，无真实 API 调用。"""

import json


def show_request(turn, messages):
    print(f"\n第 {turn} 轮请求：{len(messages)} 条消息")
    print(json.dumps(messages, ensure_ascii=False, indent=2))


def main():
    messages = [{"role": "system", "content": "请简洁地回答问题。"}]

    # 第一轮：只知道本次用户输入和系统提示。
    messages.append({"role": "user", "content": "我的代号是青竹。"})
    show_request(1, messages)
    messages.append({"role": "assistant", "content": "你好，青竹。"})

    # 第二轮：第一轮问答与本次用户输入都进入请求。
    messages.append({"role": "user", "content": "我的代号是什么？"})
    show_request(2, messages)
    messages.append({"role": "assistant", "content": "你的代号是青竹。"})

    # 第三轮：前两轮问答与本次用户输入。
    messages.append({"role": "user", "content": "用我的代号写一句问候。"})
    show_request(3, messages)
    messages.append({"role": "assistant", "content": "青竹，今天也请加油！"})


if __name__ == "__main__":
    main()
