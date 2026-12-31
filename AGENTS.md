# AGENTS.md

这是项目的入口地图，不是手册。优先读取与任务有关的章节，不必全量加载。

## 入口

- [README](README.md)：产品范围、安装、运行入口。
- [ARCHITECTURE](ARCHITECTURE.md)：模块职责、依赖、契约与不变量。
- [CONTRIBUTING](CONTRIBUTING.md)：实施、审查与交付流程。
- [文档索引](docs/index.md)：设计、长期决策、执行计划与技能。
- [验证指南](docs/VALIDATION.md)：风险对应的实际检查。

## 工作规则

- 开始时检查工作树、相关实现和测试；保护他人未提交改动。先利用现有证据消除不确定性。
- 事实与猜测分开；未知 API、参数或能力查实现/权威资料，未经验证不宣称通过。
- 保持改动聚焦，复用现有模式。先完成最小可运行切片；复杂任务分步、有必要才留持久计划。
- 公共边界明确输入、输出、错误和不变量；可机械检查的规则优先进入测试、lint 或脚本。
- 每步按风险验证，失败先修复再做依赖步骤；同时报告命令、环境、结果和未覆盖范围。
- 跨会话的关键结论归入唯一文档所有者；短期任务留 Issue/PR 或执行计划，不在入口堆日志。
- 未授权不提交、推送、合并、部署或改动其他仓库。尤其禁止 force push、隐蔽破坏用户改动、泄露凭据。高风险另确认。

## 常用命令

```bash
git status --short --branch
python3 tools/check_docs.py
git diff --check
```

项目初始化时在 [验证矩阵](docs/VALIDATION.md) 填入真实 build/lint/test/smoke 入口。
