请在 <仓库和目标分支> 解决 <一个可观察的问题>。本次做到 <已获授权的最后一步>。

## 复现与验收

基于 <已核对的版本、运行环境及必要输入> 复现 <现象>。已有证据覆盖 <范围>，还需验证 <缺口>。
用相同输入对比基线与候选，确认 <预期结果>，并验证 <不应改变的行为>。保留 <实现边界和上游约定>。

实现时遵循 $karpathy-guidelines，用 $code-simplifier 精简代码。参考 $prune-docs 和 $prune-tests，只保留本次改动所需的文档和关键回归测试。

## 审查与交付

按授权选用并填入范围。可用 $simplify-changes 替代上面的四个 Skill。简单改动自审，复杂改动独立审查，二选一。新增大量测试时用 `$review-tests` 检查受影响的测试，未授权修改时注明只读。需要交付 PR 时只选一种方式。

- 用 $review-agent 自审 <关键路径>。
- 用 $delegated-change-review 审查 <改动范围>。
- 用 $review-tests 检查 <测试范围>。
- 用 $create-github-pr 准备本地草稿。
- 用 $create-github-pr 推送到 <来源仓库和分支>，向 <上游仓库和目标分支> 创建 <Draft 或正式 PR>。
