# 按意图提交与交付收尾

## 研判来源不明的工作区改动

```text
用 $worktree-triage 整理当前工作区，允许必要的小修和分批本地提交。
[可选] 我授权丢弃 <确定的文件或差异范围>。
```

[worktree-triage](../../skills/engineering/worktree-triage/SKILL.md) 负责判断改动去留，提交时需配套安装 [commit-by-intent](../../skills/engineering/commit-by-intent/SKILL.md)。

## 按意图分批提交

```text
用 $commit-by-intent 分批提交 <改动范围>。
```

## 仅提交已暂存内容

```text
请检查暂存差异，直接用现有暂存内容创建一个本地提交。报告提交哈希和范围。
```

## 提交后评审与清稿

评审者需能调用 `review-agent`。

```text
按意图拆分 <改动范围>，逐批验证并在本地提交。用 $delegated-change-review 对照 <验收条件> 审查这些提交。修复单独提交。
用 $sanitize-artifacts 清理 <交付文档>，有改动再单独提交。汇总各批提交和验证结果。
```

仓库内的配套 Skill 为 [delegated-change-review](../../skills/engineering/delegated-change-review/SKILL.md) 和 [sanitize-artifacts](../../skills/productivity/sanitize-artifacts/SKILL.md)。
