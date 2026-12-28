# 早期学习记录（归档）

> 继续学习请打开[统一学习档案](learning/README.md)。以下内容保留原始进度、旧计划与历史证据。当前求职项目待定，选题见[新版路线](learning/ROADMAP.md)。

---

# AI Engineer Learning — 统一进度档案

> **更新日期：2026-10-29（Asia/Singapore）**
> **文档版本：V3.1（跨聊天记录 + GitHub 实际核查）**
> **正式存放位置：** `AI-Engineer-Learning/progress.md`（本文件供下载、检查后放入仓库；**尚未自动写入本地仓库或推送 GitHub**）
> **当前阶段：** Python 工程化、自动化测试与 Git/Codex 协作
> **证据说明：** 汇总了当前能检索到的项目内多聊天记录、项目提供的代码文件，并于 2026-10-29 查询 GitHub `master` 分支和 PR。无法保证读取了每个聊天框的完整历史；未核实的结论均明确写为“待核验”。

## 0. 统一管理与状态定义

- **唯一总控：**「每日任务派发」负责跨模块计划、优先级及阶段调整；专业聊天框只负责教学、执行、批改与验收。
- **正式证据优先级：** 可复现的代码 / 测试 / GitHub 提交与 PR ＞ 本文件中经过核验的记录 ＞ 已确认的课堂验收 ＞ 未核验的聊天总结或计划。
- **只使用四种任务状态：**
  - **已验收**：某项明确界定的作业、测试或实操已通过，并有相应证据；不代表整个模块都精通。
  - **已完成待验收**：已有代码/实践/完成报告，但缺少正式验收或无法核实当前版本。
  - **进行中**：正在学习、调试、开发或排查。
  - **未开始**：未找到相应实践成果（不代表现实中绝对从未接触）。
- **严禁**把“教程看过”“Codex 自述成功”“一次示例运行”“本地 Commit”“PR 已合并”视为同一层级的成果。
- **修改规则：** 每完成一个真实任务，只更新对应状态并追加实际证据，不删除历史记录，不虚构通过数量。

## 1. 职业目标及关键时间点

- **毕业时间：** 2028 年 6 月，2028 届。
- **每周学习：** 15–20 小时。
- **目标岗位：** 初级 AI 应用开发工程师、LLM Application Engineer、Agent Engineer、Python AI 后端工程师。
- **目标地域：** 北京、上海、深圳、杭州优先，其他符合条件的岗位亦可考虑。
- **主教材：** https://github.com/rohitg00/ai-engineering-from-scratch
- **个人仓库：** https://github.com/qqqqcccc946/AI-Engineer-Learning
- **计划节点（目标，不是招聘公告保证）：**
  - 2027-02 前：争取交付首个可测试、可演示的 AI 应用后端项目。
  - 2027-03～05：争取开始投递符合条件的 2028 届暑期/日常实习。
  - 2027-05 前：形成有工程证据支撑的初版技术简历。
  - 2027-07 前：完成秋招准备；2027-08 起关注 2028 届秋招公告。
  - 2027-12：继续争取实习、秋招后续机会及补录；**不是首次开始准备实习的时间**。
  - 2028-06 前：争取具备岗位能力、完成求职与毕业。
- **就业原则：** 不保证一定录用；以真实岗位要求、技术测试、项目交付和面试反馈校准学习。

## 2. 总览：目前学到哪里

| 模块                      | 已确认的近期进展                                                 | 当前状态                           | 下一个验收重点                           |
| ------------------------- | ---------------------------------------------------------------- | ---------------------------------- | ---------------------------------------- |
| Python 基础               | Day 1–5 等基础作业、模型管理器、函数/JSON 实践                  | **已完成待验收**（综合能力） | 独立函数边界题、模块导入与异常测试       |
| Python pytest             | 平均分练习有 3 项测试通过的课堂截图/反馈                         | **已验收**（仅该练习）       | 模型管理器回归及失败场景                 |
| JSON 安全保存             | 已有 `test_json_safety.py` 测试文件；主分支仍直接以 `w` 写入 | **进行中**                   | 修复、运行全部测试、证明失败时旧数据不变 |
| Git/GitHub                | PR #1 和 PR #2 均已合并；Git 实战 05 的 PR 交付可核实            | **已验收**（对应 PR 交付）   | 本地工作区同步与独立综合考核             |
| Codex                     | 真实仓库检查、精准暂存协助、测试设计与代码审查                   | **进行中**（工程开发能力）   | 修复问题、验证测试、人工审查 diff        |
| AI 理论/数学              | 主教材 Phase 0 环境检查 2/2；Phase 1 向量示例运行                | **已完成待验收**（理解程度） | 独立向量/矩阵小题与 PyTorch 前置训练     |
| FastAPI/SQL/Linux/LLM API | 尚未发现完整项目或考核证据                                       | **未开始**（系统课程）       | 后续就业补充课程                         |
| RAG/Agent/MCP/Docker/CI   | 尚未发现可验收工程交付                                           | **未开始**                   | 按总控路线逐步开展                       |

> **重要区别：** 主教材示例运行、三项平均分测试通过、PR 合并，分别属于不同范围的“已验收”，不表示 Python、Git 或 AI 理论整个模块全部毕业。

## 3. Python 学习区：分项进度

| 任务                                    | 状态                               | 已知证据 / 尚缺内容                                                                                                                                     |
| --------------------------------------- | ---------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Windows Python 环境                     | **已验收**                   | 课堂记录：Python 3.13.15，教材初学者路线环境检查通过。                                                                                                  |
| Day 1–4 变量/输入输出/条件/列表/字典等 | **已完成待验收**             | 练习代码与终端输出记录；曾有基础提交 `5f77eb8`，尚缺统一独立综合测评。                                                                                |
| 函数、参数、`return`、列表修改        | **已完成待验收**             | 模型管理器练习、课堂理解题与纠错；仍需验证循环内外 `return` 和空列表处理是否能独立解决。                                                              |
| AI 模型管理器 V3                        | **已完成待验收**             | 远程代码 `week01/model_manager_v3.py` 可读取；整体需求、异常分支和代码质量尚未正式验收。                                                              |
| `load_models()` 与 JSON 基础实践      | **已完成待验收**             | 代码已处理文件不存在与 JSON 解码错误；需要复核默认数据、重启读取、文件损坏等真实行为。                                                                  |
| 评分小数输入                            | **已验收**（对应 PR 交付）   | PR #2 修改 `input_score()`：`float()`、0–100 范围、整数/小数结果处理；不等于完整输入验证测试已覆盖。                                               |
| 平均分 pytest 三种场景                  | **已验收**（限当次测试练习） | 2026-10-26 Python 课堂有 3/3 passed 的截图/反馈，覆盖普通列表 90、空列表 0、单模型 95；仓库主分支尚无对应测试文件，因此当前版本需再次复现。             |
| `test_json_safety.py` 测试设计        | **已完成待验收**             | 项目提供的文件包含正常写入、中文、序列化失败、`fsync`/`replace` 失败及同目录临时替换的检查；未见真实通过输出。                                      |
| 安全 JSON 保存实现                      | **进行中**                   | 2026-10-29 GitHub `master` 上 `save_models()` 仍为 `open("models.json", "w", ...)` + `json.dump()`，没有临时文件与 `os.replace()`；需要修复。 |
| JSON 安全测试运行                       | **进行中**                   | 最近 Python 聊天反馈运行报错，但完整 traceback / 实际 pytest 输出尚未取得，不能写“通过”。                                                             |
| 模块化、导入无副作用、异常综合验收      | **未开始**（整体考核）       | 远程 `model_manager_v3.py` 仍包含模块顶层的 `load_models()` 调用和打印；需将运行入口与可测试函数分离。                                              |

### 已确认文件位置与差异

- **远程存在：** [`week01/model_manager_v3.py`](https://github.com/qqqqcccc946/AI-Engineer-Learning/blob/master/week01/model_manager_v3.py)；2026-10-29 已查看。
- **项目对话中提供：** `test_json_safety.py`，测试引用路径 `week01/model_manager_v3.py`。根据聊天推测可能放在 `week02/pytest_practice/`，但实际本地完整路径待核对。
- **远程未发现：** `week02/pytest_practice/test_json_safety.py`、`week02/pytest_practice/test_calculator.py`（2026-10-29 主分支检查）。**只说明未推送到主分支，不能断言本地不存在。**
- **安全注意：** 测试应使用 `tmp_path`，不要覆盖真实 `models.json`；先检查测试 fixture 中切换工作目录与导入模块的先后顺序，避免导入时产生文件副作用。

## 4. GitHub / Codex 实战区：分项进度

| 任务                                   | 状态                                   | 证据 / 限制                                                                                                                                                                                                                                                                                                                                                                           |
| -------------------------------------- | -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Git 环境及基础提交                     | **已验收**                       | Git 2.56.0.windows.2；首次基础练习提交 [`5f77eb8`](https://github.com/qqqqcccc946/AI-Engineer-Learning/commit/5f77eb86852c29b18c042641ae54a26ee42356db)。                                                                                                                                                                                                                            |
| 分支、合并、冲突处理、stash            | **已完成待验收**（独立综合能力） | 在 Git 专业课堂进行过多轮演练；仍需脱离提示独立完成综合题。                                                                                                                                                                                                                                                                                                                           |
| README 功能分支与 PR #1                | **已验收**                       | [PR #1](https://github.com/qqqqcccc946/AI-Engineer-Learning/pull/1) `docs: add project README`，2026-10-20 已合并（GitHub 已核实）。                                                                                                                                                                                                                                                 |
| Git 实战 05：精准暂存、功能分支、PR #2 | **已验收**（GitHub 交付范围）    | 分支 `feature/model-manager-review`；功能提交 [`8d56140`](https://github.com/qqqqcccc946/AI-Engineer-Learning/commit/8d5614083dbb43d0c892660a83dc1f6f0acb393b)；[PR #2](https://github.com/qqqqcccc946/AI-Engineer-Learning/pull/2) 2026-10-26 已合并；合并提交 [`53bda02`](https://github.com/qqqqcccc946/AI-Engineer-Learning/commit/53bda0299420a6641dd500ffe423941986b948dd)。 |
| Git 实战 05 测试检查                   | **已完成待验收**（测试覆盖范围） | 聊天记录报告“现有 3 项测试通过、额外 15 项隔离检查通过”，但测试命令、运行环境、代码覆盖和当前版本复现结果未完整记录；不应直接视为模型管理器全面通过。                                                                                                                                                                                                                               |
| 本地 `master` 与远程同步 / 分支清理  | **已完成待验收**                 | 2026-10-26 课堂有同步完成的反馈；本次只能查看远程 GitHub，不能实时读取本地工作区。                                                                                                                                                                                                                                                                                                    |
| 完全独立的 Git 综合考核                | **未开始**                       | 需要独立完成分支 → 修改 → 测试 → 精准暂存 → Commit → PR → 合并后同步。                                                                                                                                                                                                                                                                                                          |
| 开源项目陌生仓库复现与 CI              | **未开始**                       | 后续与工程部署课程关联。                                                                                                                                                                                                                                                                                                                                                              |

### Git 实战 05 关键证据

- PR #2 标题：`feat: move model manager to week01 and support decimal scores`。
- GitHub 核实的 PR #2 变更文件：`week01/model_manager_v3.py`。
- 合并 diff 的核心是评分使用 `float()`，范围判断采用 `0 <= score <= 100`，整数评分保持整数形式。
- **遗留问题并没有因为 PR #2 合并而自动消失：** JSON 直接覆盖仍有风险。
- **2026-10-29 GitHub `master` 下未找到 `progress.md`。** 之前聊天可能有未跟踪本地版本；保存本文档时应先备份并比较，避免丢失旧记录。

## 5. Codex 实战与 AI 理论

### Codex

| 任务                                                  | 状态                               | 说明                                                             |
| ----------------------------------------------------- | ---------------------------------- | ---------------------------------------------------------------- |
| 代码解释、审查、Git diff 检查                         | **已完成待验收**（工程能力） | 有真实模型管理器与 PR 练习记录；独立解释所有变更的能力仍需考核。 |
| 生成 JSON 安全测试用例                                | **已完成待验收**             | 已有 `test_json_safety.py`，尚未通过完整运行验收。             |
| 由 Codex 实际修改功能、编写测试、展示 diff 并人工验证 | **进行中**                   | 未确认已实施安全保存改动；下一任务为最小修复并留真实证据。       |
| Codex 主导完整项目、Skills/MCP                        | **未开始**                   | 保留为后续阶段。                                                 |

### 数学 / PyTorch / LLM

| 任务                                    | 状态                         | 说明                                         |
| --------------------------------------- | ---------------------------- | -------------------------------------------- |
| 主教材 Phase 0 初学者环境验证           | **已验收**             | Python 与 Git 检查 2/2 通过。                |
| 主教材 Phase 1 `vectors.py` 运行      | **已验收**（示例执行） | 曾输出向量、矩阵、夹角、投影等示例结果。     |
| 向量/矩阵核心原理独立考核               | **已完成待验收**       | 已讲解，尚需独立编程与理解题结果。           |
| PyTorch 张量/自动微分、Transformer、LLM | **未开始**（系统学习） | 在工程主线之外安排适量理论学习，不无限推迟。 |
| LLM API、RAG、Agent、MCP、部署          | **未开始**（项目验收） | 后续就业核心课程。                           |

## 6. 就业技能差距（对应招聘方向）

**P0 必修：** Python 工程、Git/PR、pytest、Linux、HTTP/REST、SQL、FastAPI、Pydantic、LLM API、结构化输出、Embedding/RAG/评测、Agent/工具调用/MCP、Docker/CI/CD、日志与安全、Codex 交付。

**P1 理解与面试：** 线性代数、概率统计、PyTorch、Attention/Transformer、LLM 原理、常见算法与数据结构、性能和成本。

**P2 后续选修：** LoRA/PEFT、vLLM/SGLang、分布式训练、CUDA/GPU 优化、复杂多 Agent。

> 目前还没有经过验收的完整 FastAPI + LLM、RAG 或 Agent 作品，不能称为已达到招聘岗位的综合上岗能力。

## 7. 作品集路线与交付门槛

| 项目                                         | 状态             | 交付标准                                                                   |
| -------------------------------------------- | ---------------- | -------------------------------------------------------------------------- |
| **A. Python 工程基础项目**：模型管理器 | **进行中** | 模块化、异常处理、安全 JSON、自动测试、README、Git 提交与 PR、可复现运行。 |
| **B. AI 后端 API**                     | **未开始** | FastAPI + LLM API + Pydantic + DB + 错误重试/超时 + 日志 + 测试 + 部署。   |
| **C. RAG 知识库**                      | **未开始** | 解析、分块、Embedding、索引、检索、引用、可量化评测与优化。                |
| **D. Agent / MCP 系统**                | **未开始** | 工具调用、工作流、状态、失败恢复、权限控制、测试与演示。                   |

完整项目尽量有：需求文档、README、配置示例、测试命令与输出、架构、Git 历史、Docker/部署、故障处理、评测及面试讲解材料。调用一次模型 API 的 Demo 不算完整求职项目。

## 8. 当前阻塞项与下次优先级（由「每日任务派发」统一安排）

| 事项                                              | 优先级       | 当前状态                           | 最小验收证据                                                     | 执行聊天框                           |
| ------------------------------------------------- | ------------ | ---------------------------------- | ---------------------------------------------------------------- | ------------------------------------ |
| 查清 `test_json_safety.py` 报错                 | **P0** | **进行中**                   | 原始 traceback、测试命令、修复后测试输出                         | Python 学习区                        |
| 将 `save_models()` 改为同目录临时写入与安全替换 | **P0** | **进行中**                   | 代码 diff；成功与异常场景自动测试；原数据未损坏                  | GitHub / Codex 实战区                |
| 保证模型管理器可导入、可测试                      | **P0** | **已完成待验收**（现有实践） | 不触发交互或真实文件副作用的导入测试                             | Python 学习区                        |
| 合并本地历史 `progress.md` 并纳入版本控制       | **P0** | **进行中**                   | `git diff`、提交 SHA、GitHub 上的文件链接                      | 每日任务派发 + GitHub / Codex 实战区 |
| Python 独立编程及边界条件小测                     | **P1** | **已完成待验收**             | 不用 Codex 的代码、测试结果、解释                                | Python 学习区                        |
| Git 本地状态与远程同步复核                        | **P1** | **已完成待验收**             | `git status -sb`、`git branch -vv`、`git log -5 --oneline` | GitHub / Codex 实战区                |
| Linux + SQL + HTTP / FastAPI 基础                 | **P1** | **未开始**                   | 最小 API 工程、数据库操作与单元测试                              | 待总控派发专业课堂                   |
| 适量向量/矩阵 + PyTorch 前置练习                  | **P1** | **已完成待验收**（数学基础） | 独立小练习与解释                                                 | AI 理论课堂                          |

**下次总控建议时间预算：** Python 排错与测试 45 分钟；Codex 受控修复 45 分钟；Git 与进度更新 25 分钟；数学复习 20 分钟。仅为候选方案，正式当天任务由「每日任务派发」决定。

## 9. 最近实际记录与证据索引

### 2026-10-20 — GitHub / Codex

- **已验收：** PR #1 `docs: add project README` 合并。
  证据：https://github.com/qqqqcccc946/AI-Engineer-Learning/pull/1

### 2026-10-26 — Python / GitHub

- **已验收（限平均分测试练习）：** Python 课堂记录 pytest 3/3 passed，案例为正常平均分 90、空列表 0、单模型 95。测试文件完整路径和当前复现结果待补齐。
- **已验收（GitHub PR 交付）：** Git 实战 05 PR #2 合并。证据：https://github.com/qqqqcccc946/AI-Engineer-Learning/pull/2功能提交：https://github.com/qqqqcccc946/AI-Engineer-Learning/commit/8d5614083dbb43d0c892660a83dc1f6f0acb393b合并提交：https://github.com/qqqqcccc946/AI-Engineer-Learning/commit/53bda0299420a6641dd500ffe423941986b948dd
- **已完成待验收（测试覆盖范围）：** 聊天报告原有 3 项测试与额外 15 项隔离检查通过，缺正式的测试命令、输出与覆盖范围。

### 2026-10-27 — 每日任务派发

- **已完成待验收：** 制作了 `progress.md V2` 文本和 JSON 安全写入 / Git 状态核验计划。尚未确认将该版本保存并提交到 GitHub。

### 2026-10-29 — Python / Codex / 项目总控

- **进行中：** `test_json_safety.py` 的测试用例已经提供；用户报告终端运行出错，完整错误输出尚未收集。
- **进行中：** GitHub 主分支的 `save_models()` 仍直接覆盖 JSON 文件；修复和测试未完成。
- **已验收（GitHub 状态核验）：** PR #1、PR #2 均为 `merged`；`master` 中 `progress.md` 当前为 404 未找到。
- **已完成待验收：** 生成本份跨聊天进度整合稿；尚未确认复制到本地仓库与提交远程。

### 2026-11-03 — Python 工程化 / JSON 安全保存 / GitHub 协作

**状态：已验收（本次核心任务范围）**

**执行聊天框：**

- Python 学习区
- GitHub / Codex 实战区
- 每日任务派发

**文件路径：**

- `week01/model_manager_v3.py`
- `week02/pytest_practice/test_json_safety.py`
- `week02/pytest_practice/average_assessment.py`

**实际完成内容：**

- 独立实现 `calculate_average(models)`，通过 `return`、循环执行顺序和空列表边界条件考核。
- 平均分计算器 3 项 pytest 测试通过。
- 使用 Codex 协助实现 JSON 安全保存，完成代码修复与审查。
- 使用同目录临时文件、`flush()`、`os.fsync()`、`os.replace()` 及异常清理机制，降低保存失败导致原文件损坏的风险。
- JSON 安全保存 7 项 pytest 测试通过。
- 独立解释 `"w"` 文件截断风险及临时文件保护原理，通过基础理解验收。
- 完成 Commit `b91b8fd`，创建并合并 PR #3。
- 完成合并后本地代码同步及 7 项回归测试。

**测试命令：**

```powershell
pytest week02/pytest_practice/average_assessment.py
py -m pytest week02/pytest_practice/test_json_safety.py -v
```

第二条为已确认可复现的测试命令，原始终端截图未显示完整输入命令。

**真实测试输出：**

```text
平均分独立考核：
3 passed in 0.02s

JSON 安全保存首次测试：
7 passed in 0.13s（本人报告）

合并后本地回归测试：
7 passed in 0.15s（终端截图确认）
```

**Git Commit：**

- 功能提交：`b91b8fd`
- PR #3 合并提交：`8ae2d3a`

**Pull Request：**

- PR #3：https://github.com/qqqqcccc946/AI-Engineer-Learning/pull/3
- 状态：已合并至 `master`，GitHub 已核验。
- 历史 PR #1、PR #2：均已合并。

**本次验证范围：**

- Python 函数返回值、循环执行顺序、空列表边界条件。
- 平均分计算器的空列表、单模型和多模型测试。
- JSON 正常保存、中文数据保存。
- JSON 序列化失败时保护已有文件。
- `fsync()` 和 `os.replace()` 失败时保护已有文件。
- 临时文件清理及同目录替换。
- Codex 辅助开发、代码审查和 GitHub PR 工作流。
- PR 合并后的本地回归测试。

**遗留问题：**

- 本地 `master` 显示 `[ahead 1]`，领先 `origin/master` 的 Commit 内容尚未核实。
- 以下 4 个文件仍为未跟踪状态：
  - `week01/git_practice.txt`
  - `week02/pytest_practice/average_assessment.py`
  - `week02/pytest_practice/calculator.py`
  - `week02/pytest_practice/test_calculator.py`
- `progress.md` 尚无确认已提交、推送至 GitHub 的证据。
- `load_models()` 在 JSON 文件损坏时返回空列表，仍可能造成后续误覆盖。
- Python 模块化、复杂异常处理及完整工程测试尚未验收。
- AI 理论 Phase 1 的示例运行不能替代独立理解考核。

**下一步（交总控决定）：**

1. 核查本地领先的 Commit，整理未跟踪文件。
2. 提交并推送最新 `progress.md`。
3. 进入 Python 模块化、异常处理及测试设计。
4. 解决损坏 JSON 文件的加载与恢复风险。
5. 按统一学习路线安排 HTTP、SQL、FastAPI 及 AI 理论后续考核。

**当日最终结论：**
2026-11-03 的 Python 独立考核、JSON 安全保存开发、Codex 协作及 GitHub PR #3 工程交付已完成验收。Git 仓库整理及进度文件推送转入下一学习日。已验收的基础内容不再重复安排。

### 2026-11-07 — Python / JSON 安全加载最终验收

状态：已验收（当前功能与测试范围）
执行聊天框：Python 学习区、GitHub / Codex 实战区

文件路径：

- week01/model_manager_v3.py
- week02/pytest_practice/test_json_safety.py

实际完成内容：

- 修复损坏 JSON 被错误识别为空列表的问题
- 损坏 JSON 时抛出 JSONDecodeError
- 启动加载失败时通过 SystemExit 停止程序
- 保证损坏文件内容不被修改
- 增加正常加载、文件缺失、损坏加载及启动保护测试
- 修改后的代码已提交至 GitHub master

测试命令：
py -m pytest week02/pytest_practice/test_json_safety.py week02/pytest_practice/test_calculator.py -q

真实测试输出：
15 passed in 0.49s（Python 课堂验收记录）
本次未重新运行，暂无 CI 通过证据。

Git Commit：
f262c0e

Pull Request：
本次修改为直接提交，未确认新 PR。

本次验证范围：

- 正常加载
- 缺失文件处理
- 损坏 JSON 抛出异常
- 启动失败保护
- 原有安全保存测试不回归

遗留问题：

- 本地 Git 工作区状态待最终确认
- progress.md 需更新为最新验收状态
- Python 模块化和 AI 理论独立考核尚未完成

下一步（交总控决定）：
开始 Python 模块化、异常处理深化及工程测试设计。

## 10. **每次更新时填写的模板**

```text
### YYYY-MM-DD — 模块 / 任务
状态：已验收 / 已完成待验收 / 进行中 / 未开始
执行聊天框：
文件路径：
实际完成内容：
测试命令：
真实测试输出：
Git Commit：
Pull Request：
本次验证范围：
遗留问题：
下一步（交总控决定）：
```

### 建议 Git 提交步骤（仅在人工检查后执行）

1. 将本文件保存到你电脑中的 `AI-Engineer-Learning/progress.md`。**若已有同名文件，先与原文件比对并保留新增的有效记录，切勿直接盲目覆盖。**
2. 在仓库根目录检查 `git status -sb`，确认当前分支与所有未提交修改。
3. 使用 `git add progress.md`，然后 `git diff --cached -- progress.md` 检查即将提交的内容。
4. 确认无误后 `git commit -m "docs: sync AI engineer learning progress"`。
5. 核对 `git status -sb`、`git remote -v` 与当前分支的 upstream；再决定是否执行 `git push`。不要未经确认地推送至错误分支或覆盖历史。



### 2026-12-18｜Model Manager FastAPI 真实集成测试

模块：Python 后端 / FastAPI / pytest

任务：test_list_models_from_json

状态：已验收

文件：

- tests/test_api.py
- week01/model_manager/api.py
- week01/model_manager/service.py
- week01/model_manager/storage.py

完成内容：

- 独立编写真实 JSON 集成测试
- 使用 tmp_path 创建临时测试目录
- 使用 json.dumps() 写入真实 JSON 测试数据
- 使用 monkeypatch.chdir() 切换工作目录
- 使用 TestClient 请求 GET /api/models
- 验证 API → Service → Storage 完整调用链
- 验证 HTTP 200 和 JSON 响应内容

真实测试命令：
python -m pytest tests/test_api.py -v

真实测试结果：
3 passed in 0.55s

验证范围：

- 正常模型列表 Mock 测试
- 空模型列表 Mock 测试
- 真实 JSON 文件读取集成测试

未验证：

- JSON 文件损坏时的 API 行为
- 文件不存在时的真实集成测试
- 不同工作目录下的数据路径稳定性
- 整个项目的完整 pytest 回归

遗留问题：

- 完善 Storage 文件路径管理
- 补充异常与边界测试
- 执行完整项目回归

---

**本文件为进度管理基线，不是自动生成的课程完成证明。任何一项状态变更都应附上真实作业、测试或 Git 证据。**
