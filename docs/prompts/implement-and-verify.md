# 实施与验证

## 日常功能实现

```text
根据 <已确认的目标> 完成 <实施范围>，以 <用户可观察的结果> 为准。先核对工作区和现有行为，保留范围外改动。续跑时从最近可核实的检查点继续。新证据推翻已确认决定或需要扩大授权时，说明冲突并确认后再继续。
[可选] 参考 $karpathy-guidelines 控制改动范围。
[可选] 功能通过后，用 $code-simplifier 精简本次改动，保留已有行为并复验。
从正常入口验证新行为和 <不应改变的对照>。交付本地差异、检查命令、结果和未验证项，不提交、不推送。
```

## 复杂功能分阶段实施

选用前确认允许逐阶段本地提交。如需独立评审，保留下方示例并安装配套的 [delegated-change-review](../../skills/engineering/delegated-change-review/SKILL.md)。不需要评审时，将第一句换成“用 $implement-in-stages 实施已确认的 <计划>，每阶段检查通过后提交到本地。”

```text
用 $review-gated-implementation 实施已确认的 <计划>，每阶段检查和独立审查通过后提交到本地。
本次允许改动和提交的范围是 <范围>，工作区里的其他改动保持原状。每个阶段交付可独立验证的结果，按依赖顺序推进。
最后给出各阶段提交、整体检查和剩余风险。停在本地，不推送。
```

## 独立开源贡献

默认只准备本地提交和 PR 文案。任务只需复现或讨论时，使用[贡献规划](../../skills/engineering/plan-upstream-contributions/SKILL.md)明确前置条件。

```text
在 <仓库、目标分支、Issue> 修复 <一个问题>。先核对贡献规则、认领状态和同题 PR，发现已有实现或需要维护者先确认时，报告证据并停在相应步骤。
用 <输入> 在基线复现，修复后用同一输入验证，并确认 <正常路径> 保持不变。
[可选] 用 $code-simplifier 收窄本次 PR，保留有证据支撑的兼容和错误处理。
用 $delegated-change-review 独立审核一次，核实并修复采纳项，复验后按意图提交到本地。
用 $create-github-pr 在本地准备标题、正文和验证证据，不推送、不创建 PR。
```

仅在已决定发布时替换最后一句。

> 用 $create-github-pr 将已核验提交推送到 <我的 fork 和分支>，向 <上游仓库和目标分支> 创建 <Draft 或正式 PR>，核对实际发布的 head 和正文。

## 仅简化本次改动

```text
用 $code-simplifier 简化 <文件或差异范围>，保持已有行为、公开接口和错误处理不变。只交付本地差异和验证结果。
[可选] 进一步收窄 PR。对新增抽象、选项或依赖逐项尝试移除，说明哪些改动有必要保留以及验证依据。
```

[简化改动](../../skills/engineering/code-simplifier/SKILL.md) · [分阶段提交](../../skills/engineering/implement-in-stages/SKILL.md) · [分阶段审查与提交](../../skills/engineering/review-gated-implementation/SKILL.md) · [准备或发布 PR](../../skills/engineering/create-github-pr/SKILL.md)
