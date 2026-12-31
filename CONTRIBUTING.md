# Contributing

## Workflow

1. Intake：确认目标、范围、现状、验收条件和最危险的边界。先查相关代码/测试，不重做已有设计。
2. Design：已批准 Issue/RFC 内的工作直接推进；复杂工作建立 [执行计划](docs/exec-plans/README.md)。仅未知且难反转的架构决定进入 [决策门](docs/decisions/README.md)，其他独立工作继续。
3. Implement：用最小完整可运行切片推进，明确模块所有权与输入输出。风险高时先验证关键假设。保留失败与边界用例。
4. Validate：执行 [验证矩阵](docs/VALIDATION.md)，失败修复后再继续；记录版本、环境、命令和证据。高风险改动由独立角色从真实入口验收。
5. Review：以实际 diff 和准确的 head SHA 审查需求、契约、证据及缺口。head 变更即需要重新验证相关边界。CI 通过不等于设计正确。
6. Deliver：仅在明确授权下 commit/push/merge；部署的目标和权限需另行明确，记录 smoke/观察/回滚。更新事实源，关闭对应任务并沉淀真实可复用知识。

## 不增加流程负担
普通修复不强制设计文档、决策 Note 或多角色审批。小任务可以只使用 Issue/PR + 测试。一条规则只有能在实际工作中防止缺陷时才值得加入。
