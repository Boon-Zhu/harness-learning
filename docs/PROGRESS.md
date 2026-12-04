# 学习进度

## Lesson 1.1 · Python 项目结构、运行环境与最小 LLM 客户端

- 状态：已验收（2026-12-03 开课并确认）。
- 自主实现的功能与涉及文件：学习者已初始化 uv 项目，生成 `pyproject.toml`、`uv.lock`、`.python-version`、`.venv`、`.gitignore` 和入口模板；已自主编写根目录 `main.py`，修正 API 地址并报告成功运行。
- 使用过的 Codex 提示等级与协助内容：Level 0 实践目标、Level 1 API 与环境提示；按需讲解 `__name__` 与入口保护（独立离线示例）；独立教学示例 `examples/minimal_deepseek.py`（非正式练习代码）。
- 已掌握并能解释的知识：理解入口保护不会阻止导入后显式调用 `demo.main()`，理解检查回答正确；能结合实际 traceback 区分第 27 行调用位置及第 7 行异常发生位置，正确解释缺失 API Key 触发 KeyError；能解释 `pyproject.toml`、`uv.lock`、`.venv` 的职责和 Git 管理理由；补充明确锁文件用于可复现依赖，而非保证跨平台虚拟环境逐文件相同。能正确拆解 `response.choices[0].message.content`，并理解消息字典的键值结构；经两次纠正，学习者正确区分消息与对话轮次：两轮普通对话包含四条消息（两个 user、两个 assistant，不含 system 消息）。
- 实际运行的命令和结果：
  - `uv --version` → 0.12.5；`python3 --version` → 3.14.4（系统解释器）。
  - `uv --no-cache --offline python list --only-installed` → 已安装 uv 管理的 Python 3.12.14。普通查询因 agent 的 uv 缓存目录只读而失败。
  - 使用上述 Python 3.12.14 对示例执行 `compile(..., "exec")` → 通过语法检查（不执行示例）。
  - 开课时仓库无 `pyproject.toml`、`uv.lock` 或 `.venv`。
  - 任务 A 后执行 `uv --no-cache --offline run --no-sync python -c 'import sys,openai,pytest; print(sys.version); print(sys.executable); print("openai",openai.__version__); print("pytest",pytest.__version__)'`：Python 3.12.14，解释器位于项目 `.venv/bin/python3`，openai 3.63.0、pytest 9.2.0 均可导入。
  - `.gitignore` 已覆盖虚拟环境、字节码缓存和 `.env`。
  - 更正后离线 mock SDK 验证：导入模式不创建客户端；入口执行配置正确，消息和输出正确。
  - `env -u DEEPSEEK_API_KEY uv --no-cache --offline run --no-sync main.py` → `KeyError: 'DEEPSEEK_API_KEY'`，退出码 1，无真实 API 调用。
  - 起初 openai 和 pytest 均声明在 dev 依赖组；学习者已修正，重新检查 `pyproject.toml` 确认 openai 位于运行时依赖、pytest 位于 dev 依赖。
- 真实 API 验证情况：Agent 环境中存在非空 `DEEPSEEK_API_KEY`，未读取或显示密钥值；Agent 未发起真实请求；学习者报告教学示例运行成功（任务 B），并在更正 API 地址后报告 `main.py` 真实调用成功；未提供输出或请求记录，证据为学习者自述。已对照 DeepSeek 官方文档核对模型名、endpoint 和思考模式参数。
- Code Review 反馈及修改：首次运行报错；检查 `main.py` 发现 API 地址多写了一个 d。以假密钥及 mock SDK 离线执行入口，教学示例地址通过，学习者程序地址检查失败；未向错误域名发送请求，也未复现学习者实际网络异常。学习者已更正；再次 mock SDK 检查入口保护、endpoint、默认模型、消息、思考模式参数和输出，均通过。格式方面建议统一缩进、空格并删除多余空行，不影响正确性。
- 待补知识或未通过的验收项：任务 A 项目初始化、解释器/依赖导入和依赖分组已验证；B/C 学习者报告真实 API 调用成功，C 的离线行为通过。密钥缺失定位和依赖管理知识验收已通过；响应表达式与消息列表知识验收通过；本课功能与知识验收项均已满足，学习者已确认课程验收。代码格式建议非阻塞。
- Git 版本：开课基准 `62e1deb`；Lesson 1.1 项目文件、教学示例和进度记录尚未提交。
- 学习者确认：2026-12-03 确认（“好的，我们继续”）。

## Lesson 1.2 · 从 C 语言迁移至 Python

- 状态：已验收（2026-12-03 开课并确认）。
- 自主实现的功能与涉及文件：学习者已自主编写 `message_manager.py`；首次运行 AttributeError，已自主修复；保留 Lesson 1.1 单轮程序。
- 使用过的 Codex 提示等级与协助内容：Level 0 目标及验收、Level 1 Python 对象和容器知识；独立教学示例 `examples/python_objects.py`；Level 2 定位 `add_messages` 返回值及第 17–18 行调用。
- 已掌握并能解释的知识：能解释函数接收同一列表对象的引用、原地修改不需要重新赋值；联系 C 按值传递的习惯，补充 Python 中参数重新绑定不会改变调用者变量；正确预测浅复制后列表长度独立而内层字典共享，修改 B 的字典会改变 A；能解释共享历史会导致其他 Agent 的消息进入本 Agent 上下文。按需补充浅复制的结构独立、内容共享和成本取舍。
- 实际运行的命令和结果：`uv --no-cache --offline run --no-sync examples/python_objects.py` 成功，验证别名共享、独立列表、浅复制的内层对象共享及 append 返回 None。学习者报告已阅读并运行示例，暂无疑问；理解程度待自主实践和知识验收确认。
- 真实 API 验证情况：不适用，本课离线进行。
- Code Review 反馈及修改：运行 `uv --no-cache --offline run --no-sync message_manager.py` 复现 `AttributeError: 'NoneType' object has no attribute 'append'`；最小离线复现 `add_messages` 修改原列表却返回 None，第 17 行用返回值替换 A，导致第 18 行传入 None。学习者改为 append 后返回原列表，重新运行成功。离线探针确认创建空历史相互独立、添加不影响其他历史、返回的是原列表、显示空历史不报错；首次 Review 指出消息字典协议不符、assistant 拼写有误、显示函数未逐条打印且主流程未调用；学习者已修复。再次运行成功；离线断言验证独立空历史、消息协议、顺序、追加隔离、原对象返回、逐条输出与空历史均通过。
- 待补知识或未通过的验收项：独立创建及操作历史、按序显示已通过；原地修改与返回值设计知识验收通过；浅复制和上下文隔离知识验收通过；学习者能解释不同 Agent 共享历史将导致上下文串扰。所有本课验收项满足，学习者已确认。
- Git 版本：仍为 `62e1deb`，Lesson 1.1–1.2 成果尚未提交。
- 学习者确认：2026-12-03 确认（“确认，我们继续”）。

## Lesson 1.3 · HTTP、JSON 与 DeepSeek API

- 状态：已验收（2026-12-03 开课，2026-12-04 确认）。
- 自主实现的功能与涉及文件：已添加 httpx 运行时依赖并完成教学示例（任务 A）；已自主编写并修正 `http_client.py`，离线 200/401 分支验证通过；学习者已完成使用相同提示词的 SDK/HTTPX 真实调用比较。
- 使用过的 Codex 提示等级与协助内容：Level 0 实践目标、Level 1 HTTP/JSON 原理及 SDK/HTTPX 接口提示；Level 2 认证头定位、请求结构及响应解析 Review；独立离线教学示例 `examples/http_json_demo.py`。
- 已掌握并能解释的知识：能说明 SDK 封装请求构造、认证及响应解析；能解释 401 是认证失败且不可按正常模型回复结构读取；补充 HTTP 错误响应仍可能有 JSON 正文。能解释 httpx 的 json 参数自动序列化 Python 字典，以及 json.loads 将响应 JSON 字符串反序列化为 Python 字典（本课响应顶层为对象）；区分内存对象/字符串与文件。
- 实际运行的命令和结果：
  - `uv --no-cache --offline run --no-sync python -c 'import httpx'`（含解释器检查）→ ModuleNotFoundError；开课时 pyproject.toml 未声明 httpx；任务 A 后重新检查确认 `httpx>=0.29.0` 已列为运行时依赖，项目环境导入成功，版本 0.29.0。
  - `uv --no-cache --offline run --no-sync examples/http_json_demo.py` → 成功，模拟 POST 请求、脱敏认证头、JSON 序列化及响应解析；未进行网络连接。
- 真实 API 验证情况：学习者首次报告 HTTP 客户端真实调用返回 401；修正后报告两个程序运行完成；已核对两个源文件使用同一提示词，真实调用成功依据为学习者自述（无独立请求记录）。Agent 未发起真实请求。已核对 DeepSeek Chat Completions 与 HTTPX 官方文档。
- Code Review 反馈及修改：离线替换 HTTPX POST，用假密钥检查请求，确认 Authorization 缺少 Bearer 后空格；模拟 401。另有 messages 为字典而非列表、thinking.type 为 disable 而非 disabled、response.json 缺少方法调用括号、json.dumps 结果未使用。学习者已按反馈修正；再次使用假密钥构建实际 HTTPX Request，模拟 200 和 401，认证头、URL、POST、JSON 参数、回复正文及错误分支均通过；入口导入不发起请求。
- 待补知识或未通过的验收项：功能、请求格式及成功/认证失败离线分支已验证；真实调用及 SDK/HTTPX 比较由学习者报告完成；HTTP 协议字段在实际实现和离线断言中验证，JSON 序列化/反序列化与错误反馈知识验收通过；所有本课验收要求满足，学习者已确认。
- Git 版本：仍为 `62e1deb`，前三课项目成果、教学示例和文档未提交。
- 学习者确认：2026-12-04 确认（“确认，我们继续”）。

## Lesson 1.4 · Message Protocol 与多轮会话

- 状态：已验收（2026-12-04 开课并确认）。
- 自主实现的功能与涉及文件：学习者已编写 `chat_cli.py` 并复用消息管理器；首次报告 SDK 无法解析 context，已自主修复并通过离线模拟。保留先前单轮实现及离线消息练习。
- 使用过的 Codex 提示等级与协助内容：Level 0 实践目标、Level 1 消息角色、上下文归属及 CLI 控制流；Level 2 定位角色字符串和调试输出时序；独立离线教学示例 `examples/message_protocol.py`。
- 已掌握并能解释的知识：能准确解释读取用户输入、追加 user、发送完整历史、读取/显示回复、追加 assistant 的 Chat Loop；理解客户端负责 API 通信，本地 context 决定普通 Chat Completions 请求上下文，重置无需重建 SDK 客户端；补充本地重置不代表服务端记录删除。
- 实际运行的命令和结果：`uv --no-cache --offline run --no-sync examples/message_protocol.py` → 成功；三轮模拟请求分别包含 2、4、6 条消息（含一次 system 消息），无网络请求。
- 真实 API 验证情况：学习者提供真实运行完整脱敏教学日志：首轮 1 条消息，第二轮 3 条（user/assistant/user）且正确回答青竹；重置后仅 1 条新 user 消息，模型表示不知道代号；/exit 结束。Agent 未发起真实请求。已核对 DeepSeek 多轮会话官方说明。
- Code Review 反馈及修改：假密钥、mock SDK 和固定输入离线执行实际循环，捕获三次请求角色分别为 [User: ]、[User: , Assistant, User: ]、[User: ]；角色值不合协议。调试输出发生于输入之前，非本次实际请求快照；模型正文没有独立即时打印。学习者已修正。再次 mock SDK + 固定输入执行实际入口，断言三次请求（1、3、1 条消息）、完整消息内容与角色顺序、调试快照在请求前可见、回复即时输出、重置和退出不发起 API 请求均通过。未尝试复现真实 SDK/服务错误。
- 待补知识或未通过的验收项：离线多轮 CLI、退出及重置、调试快照、第二轮和重置后消息检查均通过；学习者提供真实固定代号运行日志，验收通过；Chat Loop 数据流与重置原理知识验收通过；本课全部要求满足，学习者已确认。
- Git 版本：仍为 `62e1deb`，前四课项目成果、教学示例和文档未提交。
- 学习者确认：2026-12-04 确认（“确认，我们继续”）。

## Lesson 1.5 · 函数、模块与代码重构

- 状态：学习中（2026-12-04 开课）。
- 自主实现的功能与涉及文件：待学习者提出职责划分并自主重构当前 `chat_cli.py`；目标为入口、模型请求、会话状态和配置分离，行为保持不变。
- 使用过的 Codex 提示等级与协助内容：Level 0 目标及验收、Level 1 参数/返回值、作用域、模块依赖与职责划分；独立教学示例 `examples/refactor_demo.py`。
- 已掌握并能解释的知识：待设计、实现与验收。
- 实际运行的命令和结果：
  - `uv --no-cache --offline run --no-sync examples/refactor_demo.py` 成功：重构前后应付金额均为 54.00 元，独立计算为 24.0。
  - 重构前 mock SDK + 固定输入验证现有 `chat_cli.main`：请求快照 1、3、1 条消息，回复可见、重置及退出均通过。无网络请求。
- 真实 API 验证情况：Lesson 1.4 已有学习者真实运行日志；本课重构后待回归。
- Code Review 反馈及修改：未开始。
- 待补知识或未通过的验收项：提出模块边界与依赖方向，实现在保留行为的前提下拆分职责，回归验证并追踪关键数据流。
- Git 版本：仍为 `62e1deb`，前四课成果及本课示例未提交。
- 学习者确认：待确认。
