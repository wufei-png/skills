# 日常 Skill 使用指南

**先选一个能完成当前任务的 Skill。** 例如，收到“这个判断漏掉了零值”的评论，先用 `review-feedback` 核实。确认需要修复并获得授权后，它就能处理采纳项，无需再发起完整代码审查。

[安装和完整目录](../README_CN.md) · [可复制的任务提示词](./prompts/README.md)

## 先说清本次做到哪一步

用 `$名称` 显式选择 Skill，给出目标、范围和完成条件。尤其要区分“只看意见”“允许改文件”“本地提交”和“对外发布”。已给出的授权可以直接沿用。

| 手头的任务 | 选哪个 | 默认做到哪里 |
| --- | --- | --- |
| 收到几条评审意见 | `review-feedback` | 逐条裁决，给修复或回复建议。获准再改 |
| 想找出本次改动的缺陷，只要报告 | [只读评审模板](./prompts/review-changes.md) | 报告证据，不改文件 |
| 想要一次独立审查并修复 | `delegated-change-review` | 评审者只读，主 Agent 核实、修复采纳项并复验 |
| 刚写的代码太绕 | `code-simplifier` | 就地简化并验证，保留外部行为 |
| 测试可能没保护住真实行为 | `review-tests` | 默认修复确认的测试问题，不改生产代码。只要建议需写“只读” |
| 需要准备 PR | `create-github-pr` | 先在本地准备。发布 Draft 也需要明确要求 |

## 从开源调研到 PR 跟进

### 1. 从一批候选里选出值得做的任务

用 `plan-upstream-contributions` 核对认领、关联改动、当前分支和验证条件，产出推进索引及独立提示词。把待复现、待讨论、可实施和已有 PR 的工作分开。保留已有任务编号、会话和证据，延迟下发前重查相关条目。

> 用 $plan-upstream-contributions 整理这份调研。保留任务编号，注明在哪台机器验证。给新会话的每份任务写清目标分支、验收条件和最后一步。本轮只写索引和提示词。

### 2. 复现、修复和简化

小修复可以直接走正常入口，记录同一输入在基线和候选上的结果，加一个不应改变的对照。比如修复“清空队列后新输入消失”，既要检查清空操作尚未完成时的新输入，也要确认另一个会话不受影响。

- 日常可读性问题用 `code-simplifier`。明确提出“收窄 PR”时，才逐项尝试移除新参数、包装层或依赖，并验证保留理由。没有覆盖失败路径的绿灯不足以证明兜底可以删。
- 综合检查可单独选用外部 `tidy`，说清只报告还是允许修正。系统清理死代码、重复逻辑或掩盖错误的兜底时，可另选外部 `ai-slop-cleaner`。同一个目标选其中一套即可。
- 检查测试时给出范围。修复断言后暴露生产缺陷，`review-tests` 会保留能复现问题的测试并报告。即使审查全套，也只在已核实的行为内合并重复。明确要求精简全套且受影响测试通过后，才使用可用的外部 `prune-tests`。

[实施与简化模板](./prompts/implement-and-verify.md) · [只读评审与反馈复核](./prompts/review-changes.md)

### 3. 选择一次审查或多轮审查

| 需要 | 常规入口 | 需要评审者就争议交换证据时改用 |
| --- | --- | --- |
| 一次独立审查并修复 | `delegated-change-review` | `consensus-change-review` |
| 修复重要问题后再复审 | `review-loop` | `consensus-review-loop` |

这四个流程要求可用的全新只读评审者和 `review-agent`。可用时，`tidy` 和 `karpathy-guidelines` 只提供检查角度。正式发现按 P0–P3 分级。待证实项只列风险，不触发修复或下一轮。循环默认最多三轮，只有采纳了 P0–P2 问题且还有轮次才继续。没有拿到审查结论时应报告未完成。

### 4. 创建 PR，或者跟进已有 PR

`create-github-pr` 从已提交的改动准备标题、正文和验证证据。已有同一来源和目标分支的 PR 时，沿用原 PR。收到评论后切换至 `review-feedback`，无需再审一遍整个分支。

> 用 $review-feedback 复核这条评论。区分评论当时是否成立、当前是否仍有问题、是否由这次改动引入。可以在本地修复采纳项并复验。英文回复只给草稿，不推送、不发评论、不标记讨论已解决。

直接贴入评论或报告时使用本地材料。给出链接时，指定一条评论就查其上下文，指定整条 PR 就核对行内讨论、评审正文和普通评论。若同意问题但不同意修法，分别说明理由。

**批量盘点**可以直接使用下面的提示词，只对需要深入核实的 PR 再选 `review-feedback`。

```text
只读检查我在 <范围> 内仍打开的 PR，包含 Draft。按我能处理、等待维护者、信息不足分组。
给出 PR 链接、当前 head、冲突、CI、必要评审、未解决反馈和下一步。
区分未运行、跳过和通过。检查已经通过但还缺评审时，标明在等谁。
只做这次盘点，不改状态、不回复、不推送。
```

## 从决策到本地交付

- **解释与决策。** 缺背景用 `wait-what`。方案有真实取舍用 `grilling`。希望每轮问题先被独立检查时改用 `review-gated-grilling`，还需处理评审分歧时选 `consensus-gated-grilling`。确认设计和实施授权后才动手。
- **分阶段实现。** 允许逐阶段本地提交时用 `implement-in-stages`。需要每阶段审查及最后的整体审查时用 `review-gated-implementation`，一并安装 `delegated-change-review`。已有这些审查时，不额外安排一轮相同的检查。
- **已有改动。** 来源不清用 `worktree-triage`，默认先判断意图和去留。改动范围明确时直接使用[分批提交模板](./prompts/commit-changes.md)。本地提交与推送分别授权。
- **文档和交付。** `docmate` 从已配置仓库回答文档问题并按配置处理缺口。`docs-context-curator` 整理阅读入口与历史。只审查或修改注释用 `improve-code-comments`。交付前用 `sanitize-artifacts` 清除制作残留，同时保留读者需要的限制、署名和披露。

## 跨会话和多机协作

| 目的 | 入口和检查点 |
| --- | --- |
| 找回上下文 | `codex-session-recovery` 只读查找本机 Codex 历史，优先给 CLI 恢复命令。旧版 OpenCode SQLite 用 `opencode-session-toolkit` |
| 交接结论 | 用 [交接模板](./prompts/session-handoff.md) 写明已做的工作、当前版本和待办。`codex-thread-report` 负责整理发往已有会话的简报，明确要求后才发送 |
| 下发任务 | `codex-chat-dispatch` 将已授权的消息发到指定主机的新会话或原会话，核对目标、权限和送达。收到消息不代表任务已完成 |
| 安排周期工作 | `codex-native-scheduler` 管理原生定时任务。区分向已有会话排队、每次新建 CLI 会话和恢复固定会话 |
| 维护 Skill | 外部 `writing-for-agents` 可用于改写说明。用 `skill-manual-only` 核对指定安装副本的手动调用配置，再在目标宿主验证发现情况 |

## 图片、游戏与音乐

- **图片。** `ai-image-orders` 筛选需求、准备联系草稿。`reference-image-prompt` 根据参考图写提示词。`image-quality-control` 检查已有图像的细节和风格。审图不包含重新生成或对外交付。
- **游戏。** `game-experience-review` 支持体验评审、试玩规划或版本对照。Godot 项目已有兼容 Web 采集脚本时，用 `godot-silent-review` 检查关键帧。截图不能证明连续动作、听感或真人首次试玩的反应。
- **音乐。** 写歌或生成前复核用 `suno-song-review`，授权提交用 `suno-create`，有实际音频或听众反馈再用 `suno-take-review`。需要在预算内多轮试听探索时用 `suno-music-explorer`，配套安装 `suno-create`。回执不明先对账。下载指定整曲 WAV 用 `suno-studio-download`。

[更多场景模板](./prompts/README.md) · [核对外部依赖](../README_CN.md#suno-复核依赖) · [评估提示词改动](./prompts/evaluate-prompt-change.md)
