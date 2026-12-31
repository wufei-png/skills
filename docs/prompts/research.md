# 资料调研

```text
调研 <问题、版本或时间范围>，交付 <报告或选型建议>。优先用一手资料，说明适用条件和证据缺口。比较方案时统一口径。
```

## 探索上游贡献机会

默认保留所有有充分依据的候选项。

```text
用 $discover-upstream-contributions 调研 <仓库> 的 <方向>，可在隔离副本中复现和测试。
```

## 全面调研并生成贡献任务

本轮只在工作区外保存索引和提示词。提交和发布留给后续实施会话。

```text
Use $plan-contributions for a comprehensive review of this repository.

Write the standalone prompts in English. Where permitted, end each implementation prompt with a commit and an English, ready-for-review PR via $create-github-pr.
```

## 从已有调研生成任务

```text
用 $plan-upstream-contributions 将 <调研报告> 整理成贡献索引和独立提示词。实施任务做到 <交付终点>。
```

已有索引见[刷新已有贡献索引](./project-exploration.md#刷新已有贡献索引)。
