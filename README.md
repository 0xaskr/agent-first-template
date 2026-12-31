# Agent First Repository Template

一个面向人类与编码 Agent 的项目骨架：让新会话仅凭仓库本身即可定位契约、实施变更、运行验证，并把可复用知识留下。不是把每个开发步骤变成审批仪式，也不依赖特定模型、IDE、云服务或语言。

## 使用

1. GitHub 选择 **Use this template** 创建项目；保留所需文件，按项目实际情况填写 README、[ARCHITECTURE.md](ARCHITECTURE.md) 与 [docs/VALIDATION.md](docs/VALIDATION.md)。
2. 在 [AGENTS.md](AGENTS.md) 填入真实目录及最常用的运行/测试命令。入口只做导航，不复写架构和流程。
3. 编码 Agent 从 AGENTS.md 开始，再根据任务读取文档；[Claude](CLAUDE.md) / [Gemini](GEMINI.md) 入口指向同一规则。
4. 本地运行 `python3 tools/check_docs.py`，或者在 PR 使用同一检查。语言专属构建、测试、静态检查由派生项目填入验证矩阵并接入 CI。

## 体系

- [工程方法论](docs/methodology.md)：可读性、契约、最小可运行增量、反馈闭环。
- [架构契约](ARCHITECTURE.md) 与 [贡献流程](CONTRIBUTING.md)：规则归属和交付边界。
- [知识索引](docs/index.md)：设计、决策、跨会话计划、Skills。
- [多 Agent 协作](docs/multi-agent.md) 与 [工作流评测](docs/workflow-evaluation.md)：需要时启用的扩展，不是每个项目的强制流程。

模板本身只验证文档导航；不声称派生项目的业务功能已测试。示例均为通用占位，不含任何来源项目的业务代码、凭据或内部服务配置。
