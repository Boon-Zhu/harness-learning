# 项目架构

## Stage 01 · Lesson 1.6

当前采用同步函数式组织，正式多轮 CLI 的入口为 `chat_cli.py`。

```text
chat_cli.py
  ├── config.py          配置读取与默认配置
  ├── client.py          SDK 客户端创建、模型调用、回复正文解析
  └── message_manager.py 消息历史创建、追加与显示
```

### 模块职责

| 模块 | 职责 |
| --- | --- |
| `chat_cli.py` | 程序入口、用户输入与命令、对话循环、组织本地 context、打印调试消息和回复 |
| `config.py` | `config_switch` 读取 DeepSeek 密钥并提供服务地址、默认模型、思考模式 |
| `client.py` | `create_client` 创建 SDK 客户端；`model_call` 调用模型并返回回复正文。目前在调用时读取 DEEPSEEK_MODEL，以覆盖传入的默认模型 |
| `message_manager.py` | 管理调用者持有的消息列表，支持独立创建、添加、显示 |

### 数据流

1. 入口调用配置模块并创建 SDK 客户端。
2. 读取终端输入；`/exit` 退出，`/reset` 清空会话历史。
3. 从已完成的本地 context 浅复制出 request_context，追加本轮 user 并打印实际请求。
4. 将客户端、request_context、模型及扩展参数传入模型调用函数；SDK 配置 timeout=60.0、max_retries=1。
5. 模型调用模块解析回复正文，空 choices 返回 None；入口检查非空回复，显示正文，再将本轮 user 和 assistant 一并追加到正式 context。最终超时、连接失败、限流或空回复时不提交；认证失败结束程序。

支持输入/请求中的 Ctrl+C 正常结束；配置缺失/空白时不创建客户端，空输入不调用模型。当前无持久化或异步执行。密钥仅从环境变量读取，不写入日志。完整消息调试输出仅用于虚构教学数据。

`main.py` 与 `http_client.py` 保留 Lesson 1.1/1.3 的单轮对照实现；`examples/` 是独立教学示例，不属于正式 Chat Loop。

### 离线测试

`tests/test_chat_cli.py` 使用替身运行真实 Chat Loop，捕获请求快照与终端输出；`tests/test_reliability.py` 补充故障边界。测试无需真实 API Key。

### 后续改善点

模型环境变量覆盖目前位于 `client.py`；若将配置读取集中到 `config.py`，可使模型调用函数更严格地遵循传入参数。此项不影响当前已验证的行为。
