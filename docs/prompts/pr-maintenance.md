# 已有 PR 的维护与交付

处理收到的评论见[审核意见模板](./pr-feedback.md)。

## 只改描述草稿

```text
用 $humanizer 按项目模板重写 <PR 链接> 的英文标题和正文。对照最新差异，讲清用户影响、根因、改动和实际验证，保留必要披露。只给草稿。
```

## 润色中文 PR 或 Issue

```text
用 $humanizer-zh 和 $anti-defensive-writing 润色 <中文 PR 或 Issue>。从复现过程讲到根因，PR 再写明改动和验证。只返回改稿。
```

## 同步已发布的描述

```text
对照最新提交，直接修正 <PR 链接> 正文中过时的说明、验证结果和引用。保留项目模板、署名和他人的最新编辑。只更新能核实的内容，给出链接并标明存疑处。
```

## 判断是否整理提交

```text
只读检查 <PR 链接> 的提交历史。区分本 PR 引入的问题、历史问题和无关改动。结合已有评审和协作风险，建议哪些提交保留、合并或另开 PR，附给维护者的解释草稿。
```

## 解决合并冲突并推送

```text
用 $resolve-pr-conflicts 处理 <PR 或 MR 链接>，复用对应的分支和工作树。
推送后核对远端 head 和合并状态，保留原正文。
```

## 解决冲突并同步正文引用

```text
用 $resolve-pr-conflicts 处理 <PR 或 MR 链接>，同步更新正文里失效的提交引用、比较链接和相关说明。
```

## 由主会话审查一个 PR

```text
用 $review-and-simplify 在 <工作树> 审查并精简 <PR 或 MR 链接>。存疑项交给我。
```

## 独立审查并精简

```text
用 $delegated-change-review-and-simplify 审查并精简 <PR 或 MR 链接>。不推送。
```

## 精简代码和测试后推送

```text
用 $code-simplifier 精简 <PR 链接> 的实现，用 $prune-tests 只精简本 PR 改动的测试。有改动就提交并推送到原分支。
```

## 再做一次独立审查并推送

```text
用 $delegated-change-review 复审 <PR 链接> 的最新差异，重点检查 Scope Creep 和多余的防御性代码。用 $karpathy-guidelines 指导修复，提交并推送到原分支，不代发评论。
```

## 只审查并发表评论

```text
用 $review-agent 审核 <PR 链接>，参考 $karpathy-guidelines 和 $tidy，重点检查实现复杂度和重复测试。
审查结束后，由你对确认且未被指出的问题发表普通评论，返回链接。存疑项只告诉我，不选 Approve 或 Request changes。
```

## 批量委派审查并准备文案

```text
对 <PR 列表> 逐个在对应工作树用 $delegated-change-review 审查。跳过受阻项，继续其他 PR。逐项交付本地差异和英文正文草稿，不提交、不发布。
```

仓库提供 [code-simplifier](../../skills/engineering/code-simplifier/SKILL.md) 和 [delegated-change-review](../../skills/engineering/delegated-change-review/SKILL.md)。组合入口及依赖见[安装说明](../../README_CN.md)。
