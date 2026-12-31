# 按意图提交与交付收尾

## 研判来源不明的工作区改动

```text
用 $worktree-triage 查明当前改动的用途，给出去留建议。
```

## 整理工作区并本地提交

```text
用 $worktree-triage 整理当前工作区，允许必要的小修和分批本地提交。
```

如需丢弃改动，单独指定文件或差异范围。

## 按意图分批提交

```text
用 $commit-by-intent 分批提交 <改动范围>。
```

## 提交并推送

```text
用 $commit-by-intent 提交 <改动范围>，推送到 <远端和分支>。
```

## 推送并同步已安装的 Skill

```text
用 $commit-by-intent 提交本次改动并推送，再将 <目标机器> 上来自本仓库的 Skill 更新到该提交。核对安装版本、文件内容和执行权限，无需备份。
```

## 仅提交已暂存内容

```text
用现有暂存内容创建一个本地提交。
```

## 提交后评审与清稿

```text
用 $commit-by-intent 提交 <改动范围>，再用 $delegated-change-review 对照 <验收条件> 审查这些提交。修复单独提交。
用 $sanitize-artifacts 清理 <交付文档>，有改动再单独提交。
```

准备本地草稿或发布见[创建 GitHub PR](./implement-and-verify.md#创建-github-pr)。
