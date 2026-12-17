# Agent Harness Lab

Python 软件工程与 Agent Harness Engineering 学习项目。课程路线见 [学习项目指南](Agent-Harness学习项目指南.md)，学习状态见 [进度记录](docs/PROGRESS.md)。

## 当前功能

- Lesson 1.1：使用 OpenAI SDK 发起单轮 DeepSeek 请求。
- Lesson 1.2：离线消息管理与历史隔离。
- Lesson 1.3：使用 HTTPX 直接发起 HTTP 请求、检查状态并解析 JSON。
- Lesson 1.4：多轮 CLI、消息历史、重置与退出。
- Lesson 1.5：分离 CLI、配置、通信与会话历史模块。
- Lesson 1.6：有限重试、故障提示、成功后提交历史及离线测试。

## 运行

在 WSL2 中使用 Python 3.12 和 uv，进入仓库后同步依赖：

```bash
uv sync
```

如果当前终端未配置 API Key，在本地输入并导出环境变量：

```bash
read -rsp "DeepSeek API Key: " DEEPSEEK_API_KEY
export DEEPSEEK_API_KEY
echo
```

运行两种单轮调用实现：

```bash
uv run main.py         # SDK
uv run http_client.py  # 直接 HTTP
```

运行交互式 CLI：

```bash
uv run chat_cli.py
```

启动后输入 `0` 进行普通对话，输入 `1` 逐块显示回答，输入 `2` 独立分析每句角色台词的情绪、强度和动作。

输入 `/reset` 清除会话历史，输入 `/exit` 结束程序。模式 2 每次重新添加系统指令，不保留先前台词。CLI 会打印调试消息，请仅使用虚构或适合共享的内容。

离线消息管理练习无需 API Key：

```bash
uv run message_manager.py
```

两种单轮实现均默认使用 `deepseek-flash`；SDK 版本可通过 `DEEPSEEK_MODEL` 调整。独立教学示例位于 `examples/minimal_deepseek.py`。

不要把真实密钥写入代码、版本库或共享日志。

## 离线回归测试

```bash
env -u DEEPSEEK_API_KEY uv run --no-sync pytest -q
```

测试使用虚构输入及模型替身，不需要真实密钥或模型连接。
