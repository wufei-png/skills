# 处理 PR 审核意见

[一起安装](../../README_CN.md#配套-skill) `address-pr-feedback`、`review-feedback` 和 `karpathy-guidelines` 后，只需调用一个入口。

```text
用 $address-pr-feedback 处理 <PR 链接> 的待办审核意见。
```

[完整流程](../../skills/engineering/address-pr-feedback/SKILL.md)默认提交并推送修复，按需更新 PR 描述，回复已修复和明确拒绝的意见，在线程内所有问题都处理完后将其标记为已解决。

只需要判断或本地修复时，用[复核已有意见](./review-changes.md#复核已有意见)。以下五个模板可单独复制，按需调整推送和回复范围。

| 场景 | 何时推送 | 如何处理原线程 |
| --- | --- | --- |
| [处理全部意见并保留线程状态](#处理全部意见并保留线程状态) | 修复通过验证后 | 采纳和拒绝都回复，不关闭线程 |
| [首次检查并修复](#首次检查并修复) | 修复后 | 只回复并解决修复项 |
| [接着查新增意见](#接着查新增意见) | 修复后 | 只回复并解决新增的修复项 |
| [继续跟进并处理拒绝项](#继续跟进并处理拒绝项) | 有改动就新增一个提交 | 修复项和明确拒绝项都回复并解决 |
| [只处理上面给出的意见](#只处理上面给出的意见) | 有改动就新增一个提交 | 不回复，不改线程状态 |

## 处理全部意见并保留线程状态

```text
用 $review-feedback 处理 <PR 链接> 的全部意见。沿用之前选定的 Skill 修复采纳项，提交并推送。
逐项回复已采纳和明确拒绝的意见，不改线程状态。存疑项只给我看。
```

## 首次检查并修复

```text
用 $review-feedback 检查 <PR 链接> 的全部意见。只修本 PR 引入的问题，用 $karpathy-guidelines 和 $code-simplifier 处理根因。
提交并推送修复，只回复并解决已修复的线程。
```

## 接着查新增意见

```text
用 $follow-up-pr 处理 <PR 链接> 自 <上次检查点> 以来的新意见。只修本 PR 引入的问题，用 $karpathy-guidelines 和 $code-simplifier 处理根因。
提交并推送修复，只回复并解决本轮修复的线程。
```

## 继续跟进并处理拒绝项

```text
用 $follow-up-pr 处理 <PR 链接> 自 <上次检查点> 以来的新意见，重点检查 Scope Creep。按 $karpathy-guidelines 只修本 PR 引入的问题，有改动就用一个新提交推送。
对已修复和明确拒绝的意见，回复并解决对应线程。存疑项只交给我。
```

## 只处理上面给出的意见

```text
用 $review-feedback 对照 <基线和当前分支> 复核上面的意见，重点检查 Scope Creep。按 $karpathy-guidelines 只修本 PR 引入的问题，有改动就用一个新提交推送到 <目标分支>。
只在这里报告，不回复远端评论，不改线程状态。
```

这五个模板中，续查需安装 `follow-up-pr`，判断意见时需要 [review-feedback](../../skills/engineering/review-feedback/SKILL.md)。简化代码用 [code-simplifier](../../skills/engineering/code-simplifier/SKILL.md)。其中显式写出的 `$karpathy-guidelines` 可按需省略。
