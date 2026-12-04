"""Lesson 1.3 教学示例：HTTP 与 JSON 数据流（模拟，无网络调用）。"""

import json


def main():
    body = {
        "model": "deepseek-flash",
        "messages": [{"role": "user", "content": "推荐一个零食。"}],
        "thinking": {"type": "disabled"},
    }

    request_text = json.dumps(body, ensure_ascii=False, indent=2)

    print("[模拟 HTTP 请求（认证头已脱敏）]")
    print("POST /chat/completions HTTP/1.1")
    print("Host: api.deepseek.com")
    print("Content-Type: application/json")
    print("Authorization: Bearer <REDACTED>")
    print()
    print(request_text)
    print("请求正文的 Python 类型:", type(request_text).__name__)

    response_text = '''
{
    "choices": [
        {
            "message": {
                "role": "assistant",
                "content": "推荐烤海苔。"
            }
        }
    ]
}
'''
    print("\n[模拟 HTTP 响应（简化字段）]")
    print("HTTP/1.1 200 OK")
    print("Content-Type: application/json")
    print(response_text.strip())

    data = json.loads(response_text)
    print("\n解析后的 Python 类型:", type(data).__name__)
    print("回复正文:", data["choices"][0]["message"]["content"])


if __name__ == "__main__":
    main()
