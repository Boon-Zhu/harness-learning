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

- 状态：已验收（2026-12-04 开课并确认）。
- 自主实现的功能与涉及文件：学习者提出先抽取客户端创建、模型回复并追加历史、用户输入处理三部分函数；已自主重构 `chat_cli.py`，新增 `client.py`、`config.py`；目标为入口、模型请求、会话状态和配置分离，行为保持不变。
- 使用过的 Codex 提示等级与协助内容：Level 0 目标及验收、Level 1 参数/返回值、作用域、模块依赖与职责划分；独立教学示例 `examples/refactor_demo.py`。
- 已掌握并能解释的知识：能结合实际模块说明 CLI 控制、客户端创建与模型回复、模型配置选择、消息历史追加及依赖关系；能判断接入不同 API 协议时需改变通信和配置模块，当前入口 profile 参数需调整、消息管理器可保持不变。补充接口稳定时入口流程可以保持不变。
- 实际运行的命令和结果：
  - `uv --no-cache --offline run --no-sync examples/refactor_demo.py` 成功：重构前后应付金额均为 54.00 元，独立计算为 24.0。
  - 重构前 mock SDK + 固定输入验证现有 `chat_cli.main`：请求快照 1、3、1 条消息，回复可见、重置及退出均通过。无网络请求。
  - 重构后 mock SDK 验证同样的基线（1、3、1 条消息、回复、reset、exit）通过；测试 `DEEPSEEK_MODEL=offline-model-override` 时配置仍返回 deepseek-flash，发现环境变量覆盖行为回归。
  - 修改后再次 mock SDK 执行同一完整循环，默认模型及 `DEEPSEEK_MODEL=offline-model-override` 均通过；模型调用返回正文，真实 API 不使用虚构模型名。
- 真实 API 验证情况：Lesson 1.4 已有学习者真实运行日志；本课学习者明确授权真实调用。通过项目 Python 执行 `chat_cli.py`，依次发送虚构代号、询问、/reset、再次询问、/exit；模型第二次答青竹，重置后表示不知道，退出码 0。首次共三次真实请求，未输出密钥。修改后在同一授权范围再次以 DEEPSEEK_MODEL=deepseek-flash 运行三请求真实回归，第二轮答青竹，重置后表示未知，退出码 0。
- 设计 Review：认可先提取函数；建议将纯模型调用与历史更新分离，用户输入处理应体现明确业务职责而非单纯隐藏方法名，补上独立配置职责，并在函数边界清晰后拆分模块；保留入口对单轮流程的编排。
- Code Review 反馈及修改：默认模型真实回归和离线循环通过。配置模块硬编码模型导致 Lesson 1.4 的 DEEPSEEK_MODEL 覆盖失效（离线验证）；client.model_call 返回 SDK 原始对象，CLI 仍负责 SDK 特定字段解析，建议将解析一并移入模型通信模块并返回正文。config_switch 两个分支重复、base_url 重复赋值、入口/client 部分未使用 import 等可简化。学习者已自主修正并通过回归。配置覆盖读取仍位于 client.model_call，建议后续集中于 config；作为非阻塞设计改善点。已记录实际模块结构至 docs/ARCHITECTURE.md。
- 待补知识或未通过的验收项：模块初步拆分已完成、默认模型功能回归通过；默认/覆盖配置、模型回复解析边界、离线及真实回归均通过；模块职责与依赖方向知识验收通过，能结合替换模型场景解释拆分原因；本课全部验收要求满足，学习者已确认。
- Git 版本：学习者已提交前四课 `86c7f66`；Lesson 1.5 重构及进度变更尚未提交。
- 学习者确认：2026-12-04 确认（“确认，我们继续”）。

## Lesson 1.6 · 异常处理与软件可靠性

- 状态：已通过（2026-12-04 开课，2026-12-15 确认）。
- 自主实现的功能与涉及文件：学习者已将 SDK timeout=60、max_retries=1 并初步尝试 try/except；已完善 CLI 故障处理、历史一致性并自主编写超时重试测试；保留 Lesson 1.5 模块边界。
- 使用过的 Codex 提示等级与协助内容：Level 0 故障场景/验收；Level 1 异常分类、原子更新历史、超时与有限重试、pytest 和替身；独立例 `examples/reliability_demo.py`。
- 已掌握并能解释的知识：完成自主异常处理与 pytest 实践；理解断言、测试函数以及请求快照的结构，能编写精确的完整历史比较；2026-12-15 知识验收通过。学习者能解释临时网络故障和限流适合有限重试、认证失败应先检查凭据，以及每轮浅复制历史、仅在有效回复后提交本轮问答的原因。
- 实际运行的命令和结果：
  - 检查当前安装 openai 3.63.0：OpenAI 支持 timeout、max_retries（默认 2）；APITimeoutError 继承 APIConnectionError；已核对本地 SDK 异常类型和重试判定。
  - `env -u DEEPSEEK_API_KEY uv --no-cache --offline run --no-sync pytest -q -s examples/reliability_demo.py` → 1 passed；验证成功/模拟超时/再次成功以及请求深复制快照。
- 真实 API 验证情况：本课以离线故障验证为主，未发起真实请求。
- Code Review 反馈及修改：以 mock SDK 离线运行当前 client.model_call，模拟 KeyError 捕获后访问未赋值 response 导致 UnboundLocalError，模拟 AuthenticationError 因异常类型未导入而引发 NameError；缺失密钥的 KeyError 实际出现在 config.config_switch，早于 model_call。教学建议让 SDK 异常传播到能控制会话状态和用户反馈的调用层，或明确返回/抛出失败信号。2026-12-05 再检查已保存版本：client.py 已移除局部吞异常逻辑、保留 timeout=60/max_retries=1，chat_cli.py 尚未增加捕获。mock model_call 模拟成功→APITimeoutError，实测 main 异常退出，历史保留孤立的第二轮 user 消息。建议首先实现临时请求历史与成功后提交，再补齐其他错误及测试。学习者新增 request_context 和成功后追加，但第 29 行误将 context.copy() 赋给 response_content，临时列表累积仅 user 消息且重置后残留；SDK 抛 APITimeoutError，except TimeoutError 未捕获（离线复现）。以内置 TimeoutError 模拟时循环可继续，但失败输入重复进入下一请求，旧 assistant 缺失。空回复分支 context.pop() 可能删除已成功消息；学习者已修正临时列表重建、APITimeoutError 捕获和空回复时不 pop。离线 mock 测试成功→SDK 超时→手动重试→再一轮，捕获消息数 1/3/3/5，第二/第三请求完全相同，最后确认成功重试只记录一次，超时提示和继续循环均通过。学习者已补 APITimeoutError/AuthenticationError/APIConnectionError/RateLimitError 的处理；mock SDK 异常对象验证四类提示和反馈，三种可恢复错误均正常继续且重试快照一致，认证失败正常退出。调试输出恢复但第 50 行仍打印正式 context 而非 request_context，待修正；配置、空值和 Ctrl+C 边界待完成。学习者已恢复正确 request_context 调试输出、使用 strip 检查空输入并尝试配置检查。离线发现缺少 key 后捕获但未结束，访问未赋值 api_key 导致 UnboundLocalError；空白 key 提示后仍创建客户端；空 choices 在 client.model_call 访问 [0] 时抛 IndexError；None/空白回复仍被提交。建议 client 负责 SDK 响应结构解析/空 choices，CLI 处理返回正文有效性和状态。学习者再次修正，缺失/空白 Key 均直接返回、空 choices 返回 None、空白输入不调用 API；实测第 76 行条件少写第二个 not，导致非空回复被拒绝而空白回复被提交。学习者报告修复，但重新读取磁盘文件时条件仍缺少第二个 not，离线正常回复断言仍失败（下一次请求消息数 1，预期 3）。待保存/修正后重新验证。后续已保存正确的双 not 判断及外层 KeyboardInterrupt 捕获；阶段性离线验证通过。
- 测试 Review：Codex 准备 tests/test_chat_cli.py 辅助函数及单轮用例；学习者编写超时后重试测试。首次 pytest 因 Codex 提供的模拟异常请求 Mock 缺 headers 而报 TypeError，已仅修复辅助函数；再次无密钥 pytest 结果 1 passed, 1 failed，四个请求长度断言均成立，第 68 行比较第三、四次请求而非第二、三次；重试输入文本也与超时输入不同，学习者已修正，原两个测试通过。Codex 补充 tests/test_reliability.py，覆盖配置缺失/空白、SDK timeout 与 max_retries 参数、reset/exit、空输入、None/空白回复、空 choices、连接/限流/认证错误及两个 Ctrl+C 场景。执行 `env -u DEEPSEEK_API_KEY uv --no-cache --offline run --no-sync pytest -q` → 17 passed；无真实 API 调用。SDK 自动重试配置已断言，未模拟底层 HTTP 重试实际发送次数。
- 待补知识或未通过的验收项：无密钥离线 pytest、超时后完整请求快照、其余故障边界均通过；2026-12-15 复跑 `env -u DEEPSEEK_API_KEY uv --no-cache --offline run --no-sync pytest -q`，17 passed。功能与知识验收均通过，学习者已确认。
- Git 版本：学习者已提交 Lesson 1.5 代码 `faf282d`；Lesson 1.6 改动、架构与进度文档及本课示例尚未提交。
- 学习者确认：2026-12-15 确认 Lesson 1.6 学习成果，进入 Lesson 1.7。

## Lesson 1.7 · Streaming 与结构化输出

- 状态：离线功能与知识验收通过，待学习者确认（2026-12-15 开课）。
- 教学协助：Level 1 讲解同步迭代、生成器、逐块显示与整轮提交、JSON 解析与业务校验。提供独立示例 `examples/streaming_demo.py`。
- 离线验证：`env -u DEEPSEEK_API_KEY uv --no-cache --offline run --no-sync python examples/streaming_demo.py` 运行成功。正常台词完整记录，模拟断线时只显示片段，历史保持原样。示例分别展示合法动作、未知动作与残缺 JSON，仅示范动作校验。
- 待自主实践及验收：先实现同步流式模式并验证中断后历史一致性，再完成一次 JSON 请求及字段、类型、允许值、范围、空白和截断检查。尚未进行本课真实 API 调用、代码审查或知识验收。
- Git 基线：HEAD 为 `faf282d`，工作区包含尚未提交的 Lesson 1.6 成果。
- 2026-12-15 Streaming 第一版 Review（Git 基线已更新为 Lesson 1.6 提交 `68f6f6b`）。学习者已尝试用生成器解析片段、由 CLI 捕获异常。Level 2–3 提示模式类型、生成器返回值、结束信号与正文独立判断、统一提交路径。尚未验收。
- 离线执行 `env -u DEEPSEEK_API_KEY uv --no-cache --offline run --no-sync pytest -q`，原测试 5 passed、12 failed。调整旧测试的模式输入并新增 tests/test_streaming.py 后 16 passed、8 failed。两种终端模式均在请求前对生成器调用 strip 失败。单独模拟进入流式分支，复现累计列表重复显示、正常和截断路径访问未赋值变量，模拟 SDK 超时被捕获。单独迭代 client 复现空片段提前结束、同块 stop 丢正文、带正文的 length 和缺 stop 未报错。未发起真实请求，待学习者修正后复测。
- 2026-12-16 前三项复查（Level 2–3）。模式字符串判断、普通调用和生成器拆分已修正。无密钥离线运行 `env -u DEEPSEEK_API_KEY uv --no-cache --offline run --no-sync pytest -q --tb=line`，原有 24 项中 18 passed、6 failed，流式 CLI 仍在第 108 行访问未赋值变量。新增生成器独立测试后，`env -u DEEPSEEK_API_KEY uv --no-cache --offline run --no-sync pytest -q tests/test_streaming.py -k client_stream --tb=line` 为 3 passed、3 failed，普通中间块误抛异常、无正文 length 被跳过、空流无 stop 未报错。全套加 --tb=no 后 21 passed、9 failed。未调用真实 API，待学习者修正。
- 2026-12-16 再次复查（Level 2）。学习者已分开判断正文和结束原因。执行 `env -u DEEPSEEK_API_KEY uv --no-cache --offline run --no-sync pytest -q tests/test_streaming.py -k client_stream`，6 passed、7 deselected。生成器六项通过，可简化退出标志。全套 `env -u DEEPSEEK_API_KEY uv --no-cache --offline run --no-sync pytest -q --tb=line` 为 24 passed、6 failed。CLI 仍打印列表，五个故障用例在首轮正常回答后即因 response_content 未赋值中止，尚未验证后续失败轮次。未调用真实 API。
- 2026-12-16 CLI 复查（Level 2）。执行 `env -u DEEPSEEK_API_KEY uv --no-cache --offline run --no-sync pytest -q --tb=short`，原 30 项通过，含五种故障后的完整重试请求快照。原显示断言只检查前缀，补充单轮 test_stream_prints_reply_once 后复跑为 30 passed、1 failed，实际输出“青竹青竹”。离线模拟 length 和缺 stop 均显示“半句error”。待区分两种模式的打印、明确失败提示、合并重复异常处理并清理未读取的标志。未调用真实 API。
- 2026-12-16 学习者修正重复打印后，复跑 `env -u DEEPSEEK_API_KEY uv --no-cache --offline run --no-sync pytest -q`，31 passed。无真实 API 调用。单轮模拟显示“青竹”仅一次但末尾未换行，截断及缺 stop 均显示“半句error”，超时显示“半句超时”。普通模式在校验前打印正文，可能显示 None。建议改善提示、移除未读取标志、合并重复捕获。进入 Streaming 知识验收，尚未完成 Lesson 1.7。
- 2026-12-16 Streaming 三道知识题通过。学习者能解释生成器延迟执行与异常捕获范围、正文和结束信号的独立性、失败片段与正式历史的隔离。补充说明 pieces 的分块形式及 list 中字典之间的逗号。用 run_stream 离线模拟“小明”四轮案例，第二轮发送两段正文后模拟 SDK 超时，第二与第三次请求快照完全相同，第四次为五条按角色交替的消息。未调用真实 API。进入 JSON 解析与业务校验，Streaming 提示改善仍待处理。
- 2026-12-16 结构化输出任务 A 第一版 Review（基线 `b6113ea`，Lesson 1.7 上半部分已提交）。学习者独立编写 parse_character_response.py。Level 2 提示类型判断方向、排除 bool、顶层对象检查、保留解析异常和成功返回。新增 tests/test_character_response.py。执行 `env -u DEEPSEEK_API_KEY uv --no-cache --offline run --no-sync pytest -q --tb=line`，45 passed、9 failed。单独运行 `env -u DEEPSEEK_API_KEY uv --no-cache --offline run --no-sync pytest -q tests/test_character_response.py --tb=no`，14 passed、9 failed。部分拒绝用例因无关字段报错而通过，例如 action 为 fly 时误报 intensity 类型错误。待学习者修正，未调用真实 API。
- 2026-12-16 任务 A 离线验收通过。学习者自主修正顶层类型错误提示、严格数值类型检查、解析异常传播与成功返回。执行 `env -u DEEPSEEK_API_KEY uv --no-cache --offline run --no-sync pytest -q --lf tests/test_character_response.py --tb=short`，23 passed；同环境 `pytest -q --tb=short` 全套 54 passed。另用离线脚本核对 20 个非法输入的异常类型或原因，均符合预期。尚未接入任务 B 的 JSON 请求，未调用真实 API。
- 2026-12-16 任务 B 第一版 Review（Level 2–3）。新增 tests/test_json_mode.py，单独 --collect-only 收集 15 项，尚未通过真实 client 执行。无密钥执行 `env -u DEEPSEEK_API_KEY uv --no-cache --offline run --no-sync pytest -q --tb=short`，client.py:56 空分支引发 IndentationError，原有三个测试模块收集失败。单独运行 tests/test_character_response.py 为 23 passed。离线检查 SDK 签名拒绝 response_formate。临时替换整个 client 模块后实测 CLI 能提示超时，成功展示后访问未赋值变量，非法 JSON 和缺字段异常未捕获，流式空白进入下一请求。待学习者修正后再测完整链路。未调用真实 API。
- 2026-12-16 任务 B 报错定位（Level 2）。`env -u DEEPSEEK_API_KEY uv --no-cache --offline run --no-sync pytest -q --tb=line` 为 60 passed、9 failed，失败集中在 tests/test_json_mode.py。离线验证 client.py:60 检查了整个 response，合法正文也被拒绝。单独替换 model_call_json 返回值后，CLI 在第 111 行提前提取 emotion，下一行对字符串按字段索引报 TypeError；范围和类型错误均误报缺字段。待修正正文检查、字典取值和异常反馈。未调用真实 API。
- 2026-12-16 任务 B 再次定位（Level 2）。执行 `env -u DEEPSEEK_API_KEY uv --no-cache --offline run --no-sync pytest -q --tb=short`，62 passed、7 failed。离线单测 client.py:60 的正文判断，非空 JSON 被误报为空，None 调用 strip 抛 AttributeError，空字符串反而被返回，纯空白被拒绝。待学习者修正短路条件。未调用真实 API。
- 2026-12-16 任务 B 再验。执行 `env -u DEEPSEEK_API_KEY uv --no-cache --offline run --no-sync pytest -q`，已有 69 项全部通过。离线验证 None、空串及纯空白被拒绝，合法正文原样返回。模拟模式 2 输入甲、乙、/reset、丙，三次请求角色分别为 system+user、system+user、user。新增 test_analysis_after_reset_keeps_instructions 后同命令附加 --tb=short 得 69 passed、1 failed。Level 2 提示检查系统指令的生命周期。未调用真实 API。
- 2026-12-17 任务 B 离线回归通过。执行 `env -u DEEPSEEK_API_KEY uv --no-cache --offline run --no-sync pytest -q --tb=short`，70 passed。独立捕获 SDK 替身收到的消息，甲、乙、/reset、丙共发出三次请求，每次均为同一 system 与当次 user。模式 2 调试打印早于 system 拼接。未调用真实模型或测量缓存命中率。待结构化输出知识验收与学习者确认，HEAD 为 b6113ea，后半课尚未提交。
- 2026-12-17 结构化输出三道知识题通过。学习者能解释 JSON 格式与业务约束、bool 与 int 的关系，经提示修正短路表达式并解释 None 的保护机制；能按任务选择提示词与解析器，分离固定指令和可清空历史。补充区分 CLI 调度与解析器校验，以及消息结构相同与输入前缀相同。复跑 `env -u DEEPSEEK_API_KEY uv --no-cache --offline run --no-sync pytest -q --tb=short`，70 passed。未调用真实 API，未实测缓存。待学习者确认后进入 Lesson 1.8。
