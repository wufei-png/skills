# 按意图提交与交付收尾

## 研判来源不明的工作区改动

```text
用 $worktree-triage 整理当前工作区，允许必要的小修和分批本地提交。
[可选] 我授权丢弃 <确定的文件或差异范围>。
```

工作区研判和执行流程见 [worktree-triage](../../skills/engineering/worktree-triage/SKILL.md)。

## 按意图分批提交

```text
把 <允许提交的改动> 按意图分批验证并本地提交。保留无关改动及其暂存状态。边界不清的部分留给我，继续其他批次。汇报提交哈希、验证结果和剩余改动。
```

## 仅提交已暂存内容

```text
请检查暂存差异，直接用现有暂存内容创建一个本地提交。报告提交哈希和范围。
```

## 提交后评审与清稿

评审者需能调用 `review-agent`。

```text
按意图分批验证并本地提交 <改动范围>。用 $consensus-change-review 按 <验收条件> 评审这些提交。修复另作一次提交。
用 $sanitize-artifacts 清理 <交付文档>，有改动再单独提交。汇总各批提交和验证结果。
```

仓库内的配套 Skill 为 [consensus-change-review](../../skills/engineering/consensus-change-review/SKILL.md) 和 [sanitize-artifacts](../../skills/productivity/sanitize-artifacts/SKILL.md)。
