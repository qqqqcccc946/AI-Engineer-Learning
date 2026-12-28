# 就业路线与项目选题

[返回档案](README.md) · [当前课程](PROGRESS.md)

## 选题决定

**核心求职项目待定。** Model Manager 是当前教学项目。通信运维 Agent、代码库问答、文档检索评测等均为候选，也可以提出全新场景。专业背景是可用资源，不能据此默认选题。本人明确选择后，再记录选题与投入计划。

| 候选方向 | 先做的最小实验 | 用什么判断是否继续 |
|---|---|---|
| 通信告警分析 | 用少量可公开的仿真案例，对比规则查询与辅助诊断 | 能否找到证据，信息不足时能否避免误判 |
| 代码库问答 | 用自己的仓库设计函数迁移、调用链定位题 | 正确定位文件和函数的比例、时间成本 |
| 文档检索评测 | 对同一批资料比较关键词和向量检索 | 正确资料进入前 3 条的比例、退步案例、引用是否准确 |
| 其他真实需求 | 先找到使用者和现有做法，完成一个高频任务 | 是否有人愿意试用，能否重复测量改进 |

第一次只选 1～2 个方向做小实验。在完成基本模型与工具调用后，结合本人兴趣、目标岗位描述、数据可用性、可测收益、工作量和可展示性讨论。保留简单方案作为对照。若没有足够证据，保持待定。以上方向无优先级。

## 分阶段目标

| 计划时间 | 优先能力 | 可检查的成果 |
|---|---|---|
| 2026 年 12 月至 2027 年 1 月 | Python、FastAPI、Pydantic、SQL、测试 | 新增与查询可复现，非法输入不会写入 |
| 2027 年 1～2 月 | 模型 API、结构化输出、只读工具 | 真实模型完成一次查询，超时和非法参数可控，可用固定问题复测。仅模拟时明确标注 |
| 2027 年 2～3 月 | 选题试验、检索和 Agent 基础 | 比较候选任务与基线，整理演示和初版简历。选题未定时可用现有项目练习 |
| 2027 年 3～5 月 | 实习投递、工程交付 | 结合真实岗位补 SQL、Linux、Docker、CI，交付说明、失败案例和可核验评测 |
| 2027 年 6～8 月 | 实习或真实用户试用、秋招准备 | 记录能公开讲述的技术取舍和改进证据，按需学习框架与 MCP |
| 2027 年 9 月至 2028 年 6 月 | 秋招、面试复盘、论文与毕业 | 按反馈补计算机基础和算法，兼顾后续投递与入职准备 |

这是学习和投递目标，具体日期按学校安排和企业当届公告调整。时间不足时先保留能运行、能测试、能解释的最小功能。

## 按需查阅

- [Pydantic 模型](https://docs.pydantic.dev/latest/concepts/models/) · [FastAPI 请求体](https://fastapi.tiangolo.com/zh/tutorial/body/) · [SQLite](https://docs.python.org/zh-cn/3/library/sqlite3.html)
- [教材 00-04 API 与密钥](https://github.com/rohitg00/ai-engineering-from-scratch/tree/main/phases/00-setup-and-tooling/04-apis-and-keys) · [11-03 结构化输出](https://github.com/rohitg00/ai-engineering-from-scratch/tree/main/phases/11-llm-engineering/03-structured-outputs) · [11-09 工具调用](https://github.com/rohitg00/ai-engineering-from-scratch/tree/main/phases/11-llm-engineering/09-function-calling)
- [14-01 Agent 循环](https://aiengineeringfromscratch.com/learn/agent-engineering/the-agent-loop) · [11-06 RAG](https://github.com/rohitg00/ai-engineering-from-scratch/tree/main/phases/11-llm-engineering/06-rag) · [11-10 评测](https://github.com/rohitg00/ai-engineering-from-scratch/tree/main/phases/11-llm-engineering/10-evaluation)
