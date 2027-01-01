# 日常 Skill 使用指南

**先选一个能完成当前任务的 Skill。** 例如，收到“这个判断漏掉了零值”的评论，先用 `review-feedback` 核实。确认需要修复并获得授权后，它就能处理采纳项，无需再发起完整代码审查。

[安装和完整目录](../README_CN.md) · [可复制的任务提示词](./prompts/README.md) · [pstack 选装指南](./pstack.md)

[默认行为](#默认会改文件或提交吗) · [组合与替代](#哪些组合可以省掉) · [评审次数](#3-选择一次审查或多轮审查) · [跨会话](#跨会话和多机协作) · [创作](#图片游戏与音乐)

## 默认会改文件或提交吗

用 `$名称` 显式选择入口，说明范围、验收条件和最后一步。下表按常规调用列出可执行的动作。已经给出的授权可以直接沿用。

| 手头的任务 | 入口 | 文件改动 | 本地提交 |
| --- | --- | --- | --- |
| 找出本次改动的缺陷，只要意见 | [只读评审模板](./prompts/review-changes.md) 或宿主的 `review-agent` | 无 | 无 |
| 复核已收到的意见 | `review-feedback` | 默认给建议，已授权时修复采纳项 | 需另有授权 |
| 处理 PR 审核意见 | `address-pr-feedback` | 修复范围内的问题，按需更新 PR 描述，回复并解决已处理的线程 | 验证后提交并推送 |
| 解决 PR 或 MR 冲突 | `resolve-pr-conflicts` | 解决冲突，按需更新描述 | 验证后提交并推送 |
| 检查测试 | `review-tests` | 默认修复测试和辅助文件，生产代码保持原样 | 无 |
| 精简文档 | `prune-docs` | 默认精简本次改动的文档，保留必要步骤、约束和设计依据 | 无 |
| 精简测试 | `prune-tests` | 默认只精简本次改动涉及的测试，保留能独立发现问题的用例 | 无 |
| 简化刚写的代码 | `code-simplifier` | 默认就地精简，保留可观察行为 | 需另有授权 |
| 精简本次代码、文档和测试 | `simplify-changes` | 精简本次改动涉及的部分 | 需另有授权 |
| 整理交付物 | `prepare-artifacts`（英文）、`prepare-artifacts-cn`（中文） | 润色指定交付物并清理制作残留 | 无 |
| 审查后修复 | `delegated-change-review`、`review-loop` | 评审者只读，主 Agent 负责修复和复验 | 默认无 |
| 分批提交 | `commit-by-intent` | 保留无关改动及其暂存状态 | 按意图提交 |
| 合并后清理 | `cleanup-merged-worktrees` | 清理已合并且无独立工作的本地工作树、分支和专属临时构建产物 | 无 |
| 分析或清理磁盘 | `disk-cleanup` | 要求清理时回收空间，涉及已合并工作树时配套使用 `cleanup-merged-worktrees` | 无 |
| 研判已有改动 | `worktree-triage` | 默认先给去留建议 | 要求整理时用 `commit-by-intent` 提交 |
| 分阶段实施 | `implement-in-stages` 或 `review-gated-implementation` | 实施已授权的变更 | 每阶段验证后提交，选用前确认允许本地提交 |
| 准备 PR | `create-github-pr` | 从已有提交起草标题、正文和验证说明 | 默认不改提交历史 |

推送、发布 Draft 或正式 PR、发送回复、解决讨论是不同动作。只允许本地处理时，在提示词里写清“只交付本地差异”或“允许本地提交，停在推送前”。

## 组合入口怎么选

| 目标 | 入口 | 默认停在哪里 |
| --- | --- | --- |
| 自己审查并精简 PR、MR 或本地改动 | `review-and-simplify` | 主 Agent 自审，验证修复，按意图提交后精简完整改动 |
| 请独立评审者审查后精简 | `delegated-change-review-and-simplify` | 独立审查一次，主 Agent 验证修复，按意图提交后精简完整改动 |
| [复盘开放的 PR](./prompts/review-changes.md#复盘开放的-pr) | `triage-open-prs` | 可自选审核技能，按授权关闭或接续原会话 |
| 从调研到贡献任务 | `plan-contributions` | 贡献索引和独立提示词。已有报告直接用 `plan-upstream-contributions` |
| 讨论设计后分阶段实施 | `grill-and-implement` | 各阶段验证通过后在本地提交，不推送 |
| 结合样图调整提示词 | `refine-image-prompt` | 修订提示词。生成或修改图片需另有授权 |
| 准备 GitHub PR | `prepare-pr` | 按意图提交本次 PR 的待提交改动，再生成本地草稿和验证摘要 |

两种审查流程都只提交修复。没有修复时直接精简。精简结果留在工作区。

## 哪些组合可以省掉

| 已选择 | 通常可以省掉 | 判断依据 |
| --- | --- | --- |
| `delegated-change-review` | 单独再跑 `review-agent` 或 `tidy` | 明确需要另一份独立意见时，说明要验证的不同问题 |
| `review-loop` | 另起一轮单次审查 | 每轮已调用一次配套的 `delegated-change-review` |
| `review-gated-grilling` | 另跑一遍 `grilling` | 沿用 `grilling` 的访谈流程，只在出现分歧时读取 `delegated-change-review` 的[分歧处理指南](../skills/engineering/delegated-change-review/references/disagreements.md) |
| `review-gated-implementation` | 手动追加每阶段审查或结尾再跑一轮 `review-loop` | 用 `implement-in-stages` 分阶段实施，用 `delegated-change-review` 审查各阶段和最终差异 |
| `review-feedback` | 收到一条评论就重审整个分支 | 想发现评论之外的问题时另选完整审查 |
| `code-simplifier` | 为同一份改动再跑 `antfu-simplify` | 要收窄 PR 时直接说明，入口会读取移除验证方法 |
| `simplify-changes` | 分别调用 `code-simplifier`、`prune-docs` 和 `prune-tests` | 组合入口已包含这三项 |
| `prepare-artifacts`、`prepare-artifacts-cn` | 对应语言的润色工具和 `sanitize-artifacts` | 英文用本仓库的 `humanizer`，中文另装 `humanizer-zh`。需要专门精简限定语时可单用 `anti-defensive-writing` |
| `suno-music-explorer` | 再用 `suno-create` 提交相同歌曲 | 需安装配套的 `suno-create`。回执不明确时先核对记录 |

**举例。** 想要一次独立审查，写“用 $delegated-change-review 检查本次改动”即可。若明确要两份独立意见，可分别指定“检查并发下的行为”和“检查测试能否检出原问题”。写清人数、各自范围和谁负责修复。

## 从开源调研到 PR 跟进

### 1. 从一批候选里选出值得做的任务

从仓库直接生成任务时，用 [`plan-contributions` 英文模板](./prompts/research.md#全面调研并生成贡献任务)。本轮只保存索引和提示词，实施和发布留给后续会话。

只需要候选清单时，用 `discover-upstream-contributions` 调研。单独评估一个想法、Issue 或 PR 时，用 `grounded-contributions`。

用 `plan-upstream-contributions` 核对认领、关联改动、当前分支和验证条件，产出推进索引及独立提示词。区分可实施、待复现、待维护者决策和受硬件限制的任务。说明所需硬件和本地可验证的范围。保留已有任务编号、会话和证据，延迟下发前重查相关条目。

> 用 $plan-upstream-contributions 把这份调研补进现有索引。

### 2. 复现、修复和简化

小修复可以直接走正常入口，记录同一输入在基线和候选上的结果，加一个不应改变的对照。比如修复“清空队列后新输入消失”，既要检查清空操作尚未完成时的新输入，也要确认另一个会话不受影响。

- 日常可读性问题用 `code-simplifier`。需要收窄 PR 或验证改动的必要性时，再逐项尝试移除新参数、包装层或依赖。测试没有覆盖失败路径时，即使都通过，也不足以证明兜底可以删。
- 综合检查可单独选用外部 `tidy`，说清只报告还是允许修正。系统清理死代码、重复逻辑或掩盖错误的兜底时，可另选外部 `ai-slop-cleaner`。同一个目标选其中一套即可。
- `review-tests` 聚焦指定范围或当前改动。若修复断言后暴露生产缺陷，保留有效的失败测试并报告。

| 直接可用的测试指令 | 执行结果 |
| --- | --- |
| 用 `$review-tests` 只读审核 tests/。 | 不修改，不精简 |
| 用 `$review-tests` 审核全套测试（exhaustive）。 | 逐项检查，修复确认的问题，只补关键覆盖缺口 |
| 用 `$prune-tests` 精简整个测试套件。 | 合并或移除冗余用例，保留能独立发现问题的测试 |

[实施与简化模板](./prompts/implement-and-verify.md) · [只读评审与反馈复核](./prompts/review-changes.md)

### 3. 选择一次审查或多轮审查

只需一次反馈时选单轮审查，重要修复需要独立复核时选循环。下表按正常完成、未豁免审查计算。

| 入口 | 默认新建的评审任务 | 影响成本的条件 |
| --- | --- | --- |
| `grilling`、`implement-in-stages`、`review-tests` | 0 | 无自动委托。全量测试和变异检查仍可能很耗时 |
| `review-gated-grilling` | 每批问题 1 名，可指定人数 | 每批独立审查，相关问题可合并提问 |
| `delegated-change-review` | 每次 1 名 | 修复后复验，不自动复审 |
| `review-loop` | 每轮 1 名，默认最多 3 轮 | 采纳了 P0–P2 级意见且未达轮次上限时才继续 |
| `review-gated-implementation` | N 个阶段共 N + 1 次 | 每阶段 1 次，最后对照完整改动检查跨阶段交互和回归 |
| `game-experience-review` | 体验评审和版本对比默认 3 名 | 单独制定试玩计划时默认不委派 |

无论审查问题还是代码，遇到实质分歧都先核实事实，再与原评审者核对证据，最多两轮。仍有重大分歧就直接请你决定。讨论不增加评审者，也不另算审查轮次。

代码审查按 `review-agent` 的 P0–P3 标准报告。未经证实的问题只列为风险，不触发修复或复审。拿不到评审结论时，明确标记审查未完成。

**怎样判断是否重复？** 主 Agent 读取配套 Skill 不会直接增加一层。主 Agent 分派两个独立视角是同级评审。子 Agent 再请评审者才是嵌套。明确安排的分工可以保留，重点看同一范围、同一目的是否被无意重复执行。

[专项测试与代码联合审查](./prompts/review-changes.md#专项测试与代码联合审查) · [分阶段实施模板](./prompts/implement-and-verify.md#复杂功能分阶段实施)

### 4. 创建 PR，或者跟进已有 PR

[准备 GitHub PR](./prompts/implement-and-verify.md#创建-github-pr) 时，有待提交改动用 `prepare-pr`，已有提交用 `create-github-pr`。已有相同来源和目标分支的 PR 时，沿用原 PR。收到反馈后，根据要做到哪一步选择入口。

| 目标 | 可直接使用的提示词 |
| --- | --- |
| 本地修复并起草回复 | 用 `$review-feedback` 复核这条评论，在本地修复采纳项，附英文回复草稿。 |
| 修复、推送、回复并解决线程 | 用 `$address-pr-feedback` 处理这个 PR 的待办审核意见。 |

给单条评论链接可限定范围，给 PR 链接可检查整份讨论。[完整流程与限定范围的模板](./prompts/pr-feedback.md) · [冲突、文案与提交整理](./prompts/pr-maintenance.md)

[独立 PR 贡献模板](./prompts/implement-and-verify.md#独立开源贡献) · [按评审意见修复模板](./prompts/review-changes.md#复核已有意见)

**批量盘点**可以直接使用下面的提示词，只对需要深入核实的 PR 再选 `review-feedback`。

```text
找出我在 <范围> 内的所有开放 PR，含 Draft，逐个检查状态。按我能处理、等待维护者、信息不足分组，列出 PR 链接和未解决的反馈。
```

## 从决策到本地交付

- **解释与决策。** 缺背景用 `wait-what`。方案有真实取舍用 `grilling`。希望提问前有人独立检查选项和建议时，用 `review-gated-grilling`。确认设计和实施授权后才动手。
- **日常实现。** 目标和边界清楚时直接用[日常开发模板](./prompts/implement-and-verify.md#日常功能实现)。要分阶段提交时，再按是否需要独立审查选择对应流程。
- **已有改动。** 来源不清用 `worktree-triage`，默认先判断意图和去留。改动范围明确时直接用 [commit-by-intent](../skills/engineering/commit-by-intent/SKILL.md)。本地提交与推送分别授权。
- **文档和交付。** `docmate` 从已配置仓库回答文档问题并按配置处理缺口。`docs-context-curator` 整理阅读入口与历史。只审查或修改注释用 `improve-code-comments`。交付前用 `sanitize-artifacts` 清除制作残留，同时保留读者需要的限制、署名和披露。

## 跨会话和多机协作

| 目的 | 入口和检查点 |
| --- | --- |
| 找回上下文 | [codex-session-recovery](../skills/productivity/codex-session-recovery/SKILL.md) 只读检索本机会话。压缩记录需要带 `compression.zstd` 的 Python 3.14+ 或 `zstd` 命令。遇到读取警告时先核对检索覆盖范围。旧版 OpenCode SQLite 用 `opencode-session-toolkit` |
| 交接结论 | 用 [交接模板](./prompts/session-handoff.md) 写明已做的工作、当前版本和待办。`codex-thread-report` 负责整理发往已有会话的简报，明确要求后才发送 |
| 下发任务 | `codex-chat-dispatch` 将已授权的消息发到指定主机的新会话或原会话，核对目标、权限和送达。收到消息不代表任务已完成 |
| 安排周期工作 | `codex-native-scheduler` 在 macOS、Linux 和 Windows 上可新建或恢复 CLI 会话。向已有聊天投递限 macOS 和 Linux |
| 维护 Skill | 外部 `writing-for-agents` 可用于改写说明。用 `skill-manual-only` 核对指定安装副本的手动调用配置，再在目标宿主验证发现情况 |

## 图片、游戏与音乐

- **图片。** `ai-image-orders` 筛选需求、准备联系草稿。`reference-image-prompt` 根据参考图写提示词。`image-quality-control` 检查已有图像的细节和风格。对照样图只改提示词用 `refine-image-prompt`。[参考图与修订模板](./prompts/image-prompts.md)
- **动画。** 用 [`procedural-animation`](../skills/creative/procedural-animation/SKILL.md) 设计动作、制作选段或复核样片。反馈时注明样片版本、时码和需要保持静止的区域。可分别指定采用、回退和重做的镜头。[提示词示例](./prompts/procedural-animation.md)
- **游戏。** `game-experience-review` 支持体验评审、试玩规划或版本对照。Godot 项目已有兼容 Web 采集脚本时，用 `godot-silent-review` 检查关键帧。截图不能证明连续动作、听感或真人首次试玩的反应。
- **音乐。** 写歌或生成前复核用 `suno-song-review`，授权提交用 `suno-create`，有实际音频或听众反馈再用 `suno-take-review`。需要在预算内多轮试听探索时用 `suno-music-explorer`，配套安装 `suno-create`。回执不明先对账。下载指定整曲 WAV 用 `suno-studio-download`。对照本地反馈和配置用 `suno-preference-analysis`，整理本地版本与文件用 `suno-archive-organizer`。[曲库示例](./prompts/music-library.md)

[更多场景模板](./prompts/README.md) · [核对外部依赖](../README_CN.md#suno-复核依赖) · [评估提示词改动](./prompts/evaluate-prompt-change.md)
