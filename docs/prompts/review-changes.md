# 代码审查与意见核实

## 只读评审

```text
用 $review-agent 只读审查 <差异范围>，对照 <验收条件> 重点检查 <调用路径或边界>。
```

### 只读检查测试

`review-tests` 默认修复测试。只要意见时，写明只读。

```text
用 $review-tests 只读检查 <测试范围> 能否发现 <具体回归>。
```

## 独立审查并修复

```text
用 $delegated-change-review 审查 <改动范围>，重点检查 <风险>。
```

### 多轮审查

```text
用 $review-loop 审查 <改动范围>，最多 <轮数> 轮。
```

## 专项测试与代码联合审查

```text
先用 $review-tests 检查并修复 <相关测试>。通过后用 $delegated-change-review 对照 <验收条件> 审查 <改动范围>。只交付本地差异。
```

## 复核已有意见

```text
用 $review-feedback 复核 <意见、报告或链接>。
```

### 本地修复并起草回复

```text
用 $review-feedback 复核 <意见或链接>，在 <工作树> 修复采纳项，附英文回复草稿。
```

推送、回复和解决线程见 [PR 意见处理](./pr-feedback.md)。

## 跨仓库只读审核

```text
只读审核 <仓库清单> 的 <目标与判断标准>，按 <已有记录> 去重。区分 fork 自有改动和上游行为、源码推断和实际复现。
按仓库列出基线、覆盖范围、发现和续查入口。遇到访问阻塞时继续其他仓库。
```

## 复盘开放的 PR

### 按时间审核并处理

```text
用 $triage-open-prs 审核我过去 24 小时创建的 PR。明确应撤回的直接关闭，其余需要修改的接续原会话推进。
```

### 只读审核与自定义技能

```text
用 $triage-open-prs 只读审核 <作者> 在 <仓库> 的开放 PR。单列低频高损失风险。
```

```text
用 $triage-open-prs 只读审核 <PR 链接列表>，加用 $review-tests 检查测试能否捕获原缺陷。
```

要替换默认组合，写「只用 $grounded-contributions 和 $prune-docs」。
