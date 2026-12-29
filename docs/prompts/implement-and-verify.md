# 实施与验证

## 日常功能实现

```text
在 <范围> 实现 <目标>，保留无关改动。有把握的直接做，只有需求冲突或范围不清时再问我，继续其余工作。
[可选] 参考 $karpathy-guidelines 控制改动范围。
[可选] 功能通过后用 $code-simplifier 精简实现。
从正常入口验证 <预期结果> 和 <不应改变的行为>。报告验证结果与缺口，不提交、不推送。
```

## 复杂功能分阶段实施

使用门控流程时，一起安装 [implement-in-stages](../../skills/engineering/implement-in-stages/SKILL.md) 和 [delegated-change-review](../../skills/engineering/delegated-change-review/SKILL.md)。无需独立评审时，把 `$review-gated-implementation` 换成 `$implement-in-stages`。

```text
用 $review-gated-implementation 在 <范围> 内实施 <计划>，允许本地提交，不推送。遇到阻塞时继续可独立完成的阶段。
```

## 独立开源贡献

默认只准备本地提交和 PR 文案。任务只需复现或讨论时，使用[贡献规划](../../skills/engineering/plan-upstream-contributions/SKILL.md)明确前置条件。

```text
在 <仓库、目标分支、Issue> 修复 <问题>。先查贡献规则、认领情况和同题 PR。已有人处理或需维护者先决策时，列明依据，暂停该项。
用 <输入> 对比修复前后，确认 <正常路径> 不受影响。
[可选] 用 $code-simplifier 收窄本次 PR。
用 $delegated-change-review 审查后按意图本地提交。
用 $create-github-pr 准备本地草稿。
```

仅在已决定发布时替换最后一句。

> 用 $create-github-pr 将已核验提交推送到 <我的 fork 和分支>，向 <上游仓库和目标分支> 创建 <Draft 或正式 PR>。

## 仅简化本次改动

```text
用 $code-simplifier 精简 <差异范围>，只交付本地差异。
[可选] 收窄 PR，重点检查 <新增抽象、选项或依赖>。
```

[简化改动](../../skills/engineering/code-simplifier/SKILL.md) · [分阶段提交](../../skills/engineering/implement-in-stages/SKILL.md) · [分阶段审查与提交](../../skills/engineering/review-gated-implementation/SKILL.md) · [准备或发布 PR](../../skills/engineering/create-github-pr/SKILL.md)

## 从研究报告启动游戏项目

```text
根据 <研究报告> 在 <项目目录> 搭建并验证能启动的工程骨架。核心玩法和平台选型有分歧时用 $grilling。
按玩家能完成的操作拆分计划。首阶段覆盖进入场景、操作、反馈和重试。给后续会话留下依赖、验收步骤、运行命令和计划入口。本轮不实现玩法、不提交、不推送。
[可选] 若目录尚未纳入版本控制，在该目录初始化 Git 仓库。
```

后续按[复杂功能分阶段实施](#复杂功能分阶段实施)推进。设计取舍见 [grilling](../../skills/productivity/grilling/SKILL.md)。

## 按改动复杂度选择审查方式

```text
按 $karpathy-guidelines 实现 <目标>，验证 <关键行为>。简单改动按 $review-agent 自审，跨模块或高风险改动用 $delegated-change-review。按需选用 $tidy 或 $ai-slop-cleaner。
自审后直接修复明确的问题，做到 <允许的最后一步>。
```
