"""Lesson 1.1 教学示例：发起一次 DeepSeek Chat Completions 调用。"""

import os

from openai import OpenAI


def main():
    client = OpenAI(
        api_key=os.environ["DEEPSEEK_API_KEY"],
        base_url="https://api.deepseek.com",
    )

    response = client.chat.completions.create(
        model=os.getenv("DEEPSEEK_MODEL", "deepseek-flash"),
        messages=[
            {"role": "user", "content": "请用一句话介绍 Agent Harness。"}
        ],
        extra_body={"thinking": {"type": "disabled"}},
    )

    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
