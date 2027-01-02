<p align="right"><a href="./README.md">English</a> · <strong>中文</strong></p>

# Skills

一组小而可组合的 Agent Skills，用于决策、审查、验证交付、本地会话恢复及创作工作流。

本仓库采用了 [mattpocock/skills](https://github.com/mattpocock/skills) 中适合当前规模的结构：按用途组织 skill、保持每个 skill 可单独发现、明确说明必要的配套 skill，并由根目录文档提供完整索引。包发布、插件元数据、ADR 等基础设施会等到确有需要时再引入。

## 安装

浏览并选择要安装的 skill：

```bash
npx skills@latest add wufei-png/skills
```

非交互式安装单个 skill：

```bash
npx skills@latest add wufei-png/skills --skill grilling -g -y --agent codex
```

Codex 定时任务的安装与已有任务升级见[安装指南](./skills/productivity/codex-native-scheduler/references/setup.md)。

## 提示词模板

按任务查找[提示词模板](./docs/prompts/README.md)，或直接复制[上游贡献规划英文模板](./docs/prompts/research.md#全面调研并生成贡献任务)。

## 选择工作流

[中文使用指南](./docs/usage-guide.md) 按日常任务说明如何选用、组合以及何时停止。全部可安装项见 [Skill 索引](#skill-索引)。

需要追溯设计动机、检查重试行为或润色英文 PR 时，见 [pstack 选装指南](./docs/pstack.md)。

| 任务 | 从这里开始 |
| --- | --- |
| 决策和实施 | 真实取舍用 `grilling`。已授权分阶段本地提交时用 `implement-in-stages`。每阶段和最终整体都需要审查时用 `review-gated-implementation`。 |
| 质疑需求或设计 | 用 `first-principles` 判断需求必要性、共同根因及满足需求的最简设计。 |
| 精简或审查改动 | `code-simplifier` 保持行为不变。需要一次独立审查并修复采纳项时用 `delegated-change-review`，需要复审时用 `review-loop`。 |
| 精简本次改动 | `simplify-changes` 组合代码、文档和测试精简。 |
| 整理交付物 | 英文用 `prepare-artifacts`，中文用 `prepare-artifacts-cn`。 |
| 复核收到的意见 | `review-feedback` 逐条核实评论或报告，获准后才改文件。 |
| 处理 PR 审核意见 | `address-pr-feedback` 修复范围内的问题，提交并推送，按需更新 PR 描述，回复并解决已处理的线程。 |
| 解决合并冲突 | `resolve-pr-conflicts` 解决 PR 或 MR 冲突，验证后推送。 |
| 检查测试 | `review-tests` 默认修复已确认的问题。只要意见时写明只读。 |
| 贡献开源项目 | 用 `discover-upstream-contributions` 发现机会，`grounded-contributions` 评估单项贡献，`plan-upstream-contributions` 规划任务，`create-github-pr` 准备 PR 并按要求发布。 |
| 分批提交 | 改动目的明确时用 `commit-by-intent`。来源不明时先用 `worktree-triage` 判断去留。 |
| 清理磁盘 | 合并后用 `cleanup-merged-worktrees` 清理本地工作树。分析磁盘占用或回收空间用 `disk-cleanup`。 |
| 整理和交接工作 | `codex-session-recovery` 找回历史，`codex-thread-report` 整理交接内容，`codex-chat-dispatch` 下发并核验。 |
| 评审创作 | 游戏体验用 `game-experience-review`，图片用 `image-quality-control`，歌曲生成前用 `suno-song-review`，试听后用 `suno-take-review`。 |

### 配套 Skill

整理工作区并提交时，为 `worktree-triage` 配套安装 `commit-by-intent`。用 `disk-cleanup` 清理已合并的工作树时，另装 `cleanup-merged-worktrees`。

安装以下三个 skill 后，调用 `$address-pr-feedback` 即可处理 PR 审核意见。

```bash
npx skills@latest add wufei-png/skills \
  --skill address-pr-feedback \
  --skill review-feedback \
  --skill karpathy-guidelines \
  -g -y --agent codex
```

探索贡献机会时需同时安装以下两个 skill。单独评估想法或 PR 时只需 `grounded-contributions`。

```bash
npx skills@latest add wufei-png/skills \
  --skill discover-upstream-contributions \
  --skill grounded-contributions \
  -g -y --agent codex
```

按需选一条命令，安装或更新整组 skill。使用时只需调用第一个。代码审查还需要宿主提供 `review-agent`。

```bash
npx skills@latest add wufei-png/skills \
  --skill review-loop --skill delegated-change-review \
  -g -y --agent codex

npx skills@latest add wufei-png/skills \
  --skill review-gated-grilling --skill grilling --skill delegated-change-review \
  -g -y --agent codex

npx skills@latest add wufei-png/skills \
  --skill review-gated-implementation \
  --skill implement-in-stages --skill delegated-change-review \
  -g -y --agent codex
```

`grilling`、`implement-in-stages` 和 `review-feedback` 均可独立使用。需要检验工程假设、改动范围或修复方案时，可在安装命令中加上 `--skill first-principles`。

一起安装精简入口及三个配套 skill：

```bash
npx skills@latest add wufei-png/skills \
  --skill simplify-changes \
  --skill code-simplifier --skill prune-docs --skill prune-tests \
  -g -y --agent codex
```

按场景安装组合入口及其依赖。两个审查入口都需要宿主提供 `review-agent`。

```bash
npx skills@latest add wufei-png/skills \
  --skill review-and-simplify --skill delegated-change-review-and-simplify \
  --skill delegated-change-review --skill commit-by-intent --skill simplify-changes \
  --skill code-simplifier --skill prune-docs --skill prune-tests \
  -g -y --agent codex

npx skills@latest add wufei-png/skills \
  --skill prepare-pr --skill commit-by-intent --skill create-github-pr \
  -g -y --agent codex

npx skills@latest add wufei-png/skills \
  --skill plan-contributions --skill discover-upstream-contributions --skill grounded-contributions \
  --skill plan-upstream-contributions \
  -g -y --agent codex

npx skills@latest add wufei-png/skills \
  --skill triage-open-prs --skill grounded-contributions --skill code-simplifier \
  --skill prune-docs --skill prune-tests --skill codex-chat-dispatch \
  -g -y --agent codex

npx skills@latest add wufei-png/skills \
  --skill grill-and-implement --skill grilling --skill implement-in-stages \
  -g -y --agent codex

npx skills@latest add wufei-png/skills \
  --skill refine-image-prompt --skill reference-image-prompt --skill image-quality-control \
  -g -y --agent codex
```

中文入口需另装 [humanizer-zh](https://github.com/op7418/Humanizer-zh)。英文入口使用本仓库的精简版。已有同名 Skill 时，安装前先选择要保留的版本。

```bash
npx skills@latest add wufei-png/skills \
  --skill prepare-artifacts --skill humanizer --skill sanitize-artifacts \
  -g -y --agent codex

npx skills@latest add wufei-png/skills \
  --skill prepare-artifacts-cn --skill sanitize-artifacts \
  -g -y --agent codex
```

`suno-music-explorer` 会将每次提交交给 `suno-create`，因此应一起安装：

```bash
npx skills@latest add wufei-png/skills \
  --skill suno-music-explorer \
  --skill suno-create \
  -g -y --agent codex
```

使用 `suno-create` 时可在客户端连接 [Suno 官方 MCP](https://suno.com/mcp)。本地批次台账需要 Node.js 22+。

`suno-studio-download` 需要 Python 3.11+ 和已登录的 [paperfoot/suno-cli](https://github.com/paperfoot/suno-cli)。

`suno-preference-analysis` 和 `suno-archive-organizer` 用 Python 3.11+ 在本地处理已有文件。[示例](./docs/prompts/music-library.md)

### Suno 复核依赖

按要做的工作安装对应技能。

| 用途 | 外部技能 |
| --- | --- |
| 复核编曲 | 用 `mc-melody` 和 `mc-arrangement-arch`。需要调唱法时用 `mc-vocal-direction`，需要编写详细编曲规格并转成 Suno 配置时用 `mc-workflow` 和 `mc-render-compile`。[编曲技能库](https://github.com/jtydhr88/music-composition-skills) |
| 复核歌词 | 按演唱语言选用已有指引，包括 `lw-mandarin`、`lw-cantonese`、`lw-english`、`lw-japanese` 和 `lw-korean`。专审韵式时用 `lw-rhyme`，起稿时可用 `lw-song-intent`。[作词技能库](https://github.com/jtydhr88/lyric-writing-skills) |
| 起稿或重写 hook | [`suno-songwriter`](https://github.com/regiellis/suno-songwriter-agent-skill) |
| 复核 Suno 配置 | [`suno-style-prompt-builder`](https://github.com/zarlor/suno-band-manager/tree/v5.0.0/src/skills/suno-style-prompt-builder) |
| 试听已生成的候选 | 用 [`suno-feedback-elicitor`](https://github.com/zarlor/suno-band-manager/tree/v5.0.0/src/skills/suno-feedback-elicitor) 诊断听感。需要改提示词或控件时用 Builder，问题落在编曲或歌词时用本仓库的 `suno-song-review` 复核相应段落。 |

Feedback Elicitor v5.0.0 的安装清单列出了 `suno-style-prompt-builder` 和 `suno-band-profile-manager` 两项依赖。试听诊断使用 `--no-write` 调用 Feedback。[上游安装清单](https://github.com/zarlor/suno-band-manager/blob/v5.0.0/src/skills/suno-feedback-elicitor/bmod.toml)

批量修订歌词和配置、仅对存疑项生成差异报告时，可用[项目提示词模板](./docs/prompts/music-review.md)。

## 校验

测试依赖和完整校验步骤见 [开发与校验命令](./AGENTS.md#build-test-and-development-commands)。

保持 `disable-model-invocation: true` 与 `policy.allow_implicit_invocation: false` 成对存在。前者是 Agent Skills 基础规范之外的宿主扩展；OpenAI 的 `quick_validate.py` 和 Agent Skills 的[参考校验器](https://github.com/agentskills/agentskills/tree/main/skills-ref)都不接受它，因此不作为这个跨宿主目录的通过门禁。

## Skill 索引

### Workflows

- [`prepare-artifacts`](./skills/workflows/prepare-artifacts/SKILL.md) — 组合 `humanizer` 和 `sanitize-artifacts`，整理英文交付物。
- [`prepare-artifacts-cn`](./skills/workflows/prepare-artifacts-cn/SKILL.md) — 组合 `humanizer-zh` 和 `sanitize-artifacts`，整理中文交付物。
- [`simplify-changes`](./skills/workflows/simplify-changes/SKILL.md) — 精简本次代码、文档和测试。依赖 `code-simplifier`、`prune-docs` 和 `prune-tests`。
- [`review-and-simplify`](./skills/workflows/review-and-simplify/SKILL.md) — 主 Agent 审查 PR、MR 或本地改动，按意图提交已验证的修复，再精简。
- [`delegated-change-review-and-simplify`](./skills/workflows/delegated-change-review-and-simplify/SKILL.md) — 委派一次独立审查，按意图提交已验证的修复，再精简 PR、MR 或本地改动。
- [`triage-open-prs`](./skills/workflows/triage-open-prs/SKILL.md) — 按时间或清单审核开放 PR，经授权关闭或接续原会话。
- [`plan-contributions`](./skills/workflows/plan-contributions/SKILL.md) — 调研仓库并生成排序后的贡献任务和独立提示词。
- [`grill-and-implement`](./skills/workflows/grill-and-implement/SKILL.md) — 厘清设计取舍，再分阶段实施、验证并在本地提交。
- [`refine-image-prompt`](./skills/workflows/refine-image-prompt/SKILL.md) — 对照参考图和实际样图，定位偏差并修改提示词。
- [`prepare-pr`](./skills/workflows/prepare-pr/SKILL.md) — 按意图提交待交付的改动，起草 GitHub PR。

### Productivity

- [`humanizer`](./skills/productivity/humanizer/SKILL.md) — 润色英文，保留原意和作者的表达习惯。
- [`anti-defensive-writing`](./skills/productivity/anti-defensive-writing/SKILL.md) — 删去多余的辩解和限定，保留证据边界。
- [`wait-what`](./skills/productivity/wait-what/SKILL.md) — 沿用当前对话的主要语言，补上背景，重新解释没看懂的内容。
- [`grilling`](./skills/productivity/grilling/SKILL.md) — 先理清前提，只问需要你权衡的问题。
- [`review-gated-grilling`](./skills/productivity/review-gated-grilling/SKILL.md) — 提问前，请独立评审者检查问题、选项和建议。
- [`codex-memory-curator`](./skills/productivity/codex-memory-curator/SKILL.md) — 审计本地 Codex 记忆，建议保留、合并或移除的内容。
- [`codex-session-recovery`](./skills/productivity/codex-session-recovery/SKILL.md) — 只读查找本地 Codex 会话，并生成 CLI 优先的恢复步骤。检索 `.jsonl.zst` 需要带 `compression.zstd` 的 Python 3.14+ 或 `zstd` 命令。
- [`codex-native-scheduler`](./skills/productivity/codex-native-scheduler/SKILL.md) — 在 macOS、Linux 或 Windows 上调度 CLI 任务。macOS 和 Linux 还支持向已有会话投递提示词，会话可按条件自行暂停任务。
- [`codex-chat-dispatch`](./skills/productivity/codex-chat-dispatch/SKILL.md) — 向 Codex Desktop 下发消息，核验目标、送达状态和实际生效的设置。
- [`codex-thread-report`](./skills/productivity/codex-thread-report/SKILL.md) — 为现有 Codex 会话整理相关结论，并在明确要求时发送。
- [`opencode-session-toolkit`](./skills/productivity/opencode-session-toolkit/SKILL.md) — 检查、搜索、诊断及导出旧版 OpenCode SQLite 结构中的本地会话。
- [`disk-cleanup`](./skills/productivity/disk-cleanup/SKILL.md) — 分析磁盘占用，按需回收空间。清理已合并的工作树时使用 `cleanup-merged-worktrees`。
- [`sanitize-artifacts`](./skills/productivity/sanitize-artifacts/SKILL.md) — 清除已选交付物中的提示词、对话和生产过程残留，同时保留受众需要的实质信息。
- [`skill-manual-only`](./skills/productivity/skill-manual-only/SKILL.md) — 设置并核验指定 skill 的宿主手动调用配置，报告冲突，并在需要时补齐 OpenAI 插件界面字段。

### Engineering

- [`commit-by-intent`](./skills/engineering/commit-by-intent/SKILL.md) — 按修改意图分批提交，保留无关改动及其暂存状态。
- [`cleanup-merged-worktrees`](./skills/engineering/cleanup-merged-worktrees/SKILL.md) — 清理已合并 PR 或 MR 对应的本地工作树、分支和专属临时构建产物。
- [`worktree-triage`](./skills/engineering/worktree-triage/SKILL.md) — 研判来源不明的改动，整理时使用 `commit-by-intent` 提交。
- [`discover-upstream-contributions`](./skills/engineering/discover-upstream-contributions/SKILL.md) — 发现、验证并排序贡献机会，生成 Markdown 清单。依赖 `grounded-contributions`。
- [`grounded-contributions`](./skills/engineering/grounded-contributions/SKILL.md) — 评估想法、Issue 或 PR 是否值得贡献给上游，指导实施与审查。
- [`plan-upstream-contributions`](./skills/engineering/plan-upstream-contributions/SKILL.md) — 对照上游进展核对候选贡献，排出推进顺序，并为后续会话编写提示词。
- [`create-github-pr`](./skills/engineering/create-github-pr/SKILL.md) — 按目标仓库规范从已提交改动准备 GitHub PR 和验证证据，并在明确要求时发布。
- [`godot-silent-review`](./skills/engineering/godot-silent-review/SKILL.md) — 静默检查 Godot Web 截图和动作关键帧；需要项目已有兼容的后台脚本，附 Uncounted 参考配置。
- [`docmate`](./skills/engineering/docmate/SKILL.md) — 基于已配置的仓库回答文档问题，核对实现细节，并按授权修复文档。[安装与升级](./skills/engineering/docmate/references/setup.md)。
- [`docs-context-curator`](./skills/engineering/docs-context-curator/SKILL.md) — 整理当前文档与可检索历史，按需使用只读检查，保留现行规则并修复必要的迁移引用。
- [`improve-code-comments`](./skills/engineering/improve-code-comments/SKILL.md) — 在不修改可执行代码的前提下审查和改进注释与 docstring。
- [`karpathy-guidelines`](./skills/engineering/karpathy-guidelines/SKILL.md) — 编码前明确假设，保持方案简单，只修改必要内容，并定义可验证的目标。
- [`first-principles`](./skills/engineering/first-principles/SKILL.md) — 质疑需求，识别共同根因，推导满足需求的最简设计。
- [`code-simplifier`](./skills/engineering/code-simplifier/SKILL.md) — 简化本次代码，保留可观察行为。明确要求收窄 PR 时再逐项验证能否移除。
- [`review-feedback`](./skills/engineering/review-feedback/SKILL.md) — 核实已有评审意见、报告或 GitHub 反馈。默认给出逐项裁决和建议，有授权时再修复采纳项。
- [`address-pr-feedback`](./skills/engineering/address-pr-feedback/SKILL.md) — 处理待办审核意见，推送修复并回复审核者。依赖 `review-feedback` 和 `karpathy-guidelines`。
- [`resolve-pr-conflicts`](./skills/engineering/resolve-pr-conflicts/SKILL.md) — 解决 GitHub PR 或 GitLab MR 的合并冲突，验证并推送，按需更新描述。
- [`review-tests`](./skills/engineering/review-tests/SKILL.md) — 修复指定范围或当前改动涉及的测试缺陷，只补关键覆盖缺口。
- [`prune-docs`](./skills/engineering/prune-docs/SKILL.md) — 精简本次改动涉及的文档，保留必要步骤、约束和设计依据。
- [`prune-tests`](./skills/engineering/prune-tests/SKILL.md) — 精简本次改动涉及的测试，保留能独立发现问题的用例。精简全套需明确指定。
- [`review-loop`](./skills/engineering/review-loop/SKILL.md) — 循环审查和修复，每轮由新的评审者独立检查。
- [`delegated-change-review`](./skills/engineering/delegated-change-review/SKILL.md) — 独立审查一次改动，核实意见后逐项修复并验证。
- [`review-gated-implementation`](./skills/engineering/review-gated-implementation/SKILL.md) — 逐阶段验证、独立审查并提交已授权的改动，最后复核整体。
- [`implement-in-stages`](./skills/engineering/implement-in-stages/SKILL.md) — 按依赖关系分阶段实施已授权的改动，每阶段检查通过后提交。

### Creative

- [`ai-image-orders`](./skills/creative/ai-image-orders/SKILL.md) — 筛选 Upwork 和小红书的 AI 生图需求，处理用户提供的闲鱼求购和会话，起草联系文案并跟进回复。
- [`reference-image-prompt`](./skills/creative/reference-image-prompt/SKILL.md) — 根据参考图片编写提示词，并可按需使用生成或已有的图片验证和迭代。需要详细视觉质检时可单独使用 `image-quality-control`。
- [`image-quality-control`](./skills/creative/image-quality-control/SKILL.md) — 检查生成或编辑后的位图作品，处理干扰细节和视觉漂移，同时保留预期风格。可独立于 `reference-image-prompt` 使用。
- [`procedural-animation`](./skills/creative/procedural-animation/SKILL.md) — 用代码让插画动起来，按音乐节拍编排动作，逐镜比较和修订样片。[试做与修订提示词](./docs/prompts/procedural-animation.md)
- [`game-experience-review`](./skills/creative/game-experience-review/SKILL.md) — 体验评审和版本比较默认使用三名独立评审者。单独制定试玩计划时直接完成。
- [`suno-preference-analysis`](./skills/creative/suno-preference-analysis/SKILL.md) — 按 Clip ID 对照本地点赞、试听反馈和提交参数，区分已知偏好与待验证的创作方向。
- [`suno-music-explorer`](./skills/creative/suno-music-explorer/SKILL.md) — 通过有上限的假设、实际试听及用户最终选择，探索空白或带边界的 Suno 音乐方向；需要 `suno-create`。
- [`suno-song-review`](./skills/creative/suno-song-review/SKILL.md) 在生成前起草或复核编曲、歌词和 Suno 配置。[外部依赖](#suno-复核依赖)
- [`suno-take-review`](./skills/creative/suno-take-review/SKILL.md) 按试听反馈比较候选，保留好表演，确定下一轮要改的地方。[外部依赖](#suno-复核依赖)
- [`suno-create`](./skills/creative/suno-create/SKILL.md) — 优先通过官方 Suno MCP 提交已授权的歌曲，控制批次预算、记录回执并核对中断的提交。缺少必要参数时转到网页核验或交给用户操作。
- [`suno-studio-download`](./skills/creative/suno-studio-download/SKILL.md) — 逐首下载选定的 Studio WAV 并核对账户计数，支持按批次续跑和复用已校验文件。
- [`suno-archive-organizer`](./skills/creative/suno-archive-organizer/SKILL.md) — 按专辑和作品归组本地音频、封面、歌词和元数据，保留不同版本，去重并校验文件。

### 上游 Skill 精简版

独立维护的 Lark 和 Meegle 官方 Skill 精简版，兼容性和同步方式见 [维护说明](./skills/upstream/README.md)。

- [`lark-contact`](./skills/upstream/lark-contact/SKILL.md) — 人员和机器人查询
- [`lark-doc`](./skills/upstream/lark-doc/SKILL.md) — 云文档读写
- [`lark-drive`](./skills/upstream/lark-drive/SKILL.md) — 云盘文件搜索与管理
- [`lark-im`](./skills/upstream/lark-im/SKILL.md) — 消息查询、搜索与管理
- [`lark-openapi-explorer`](./skills/upstream/lark-openapi-explorer/SKILL.md) — 原生 OpenAPI 探索与调用
- [`lark-shared`](./skills/upstream/lark-shared/SKILL.md) — 认证、身份与权限
- [`lark-wiki`](./skills/upstream/lark-wiki/SKILL.md) — 知识库节点管理
- [`meegle`](./skills/upstream/meegle/SKILL.md) — 飞书项目工作项查询与管理

## 审查流程

| 入口 | 配套 skill | 何时审查 |
| --- | --- | --- |
| `review-loop` | `delegated-change-review` | 每轮一次。只有采纳了 P0–P2 级意见且未达轮次上限，才继续复审。 |
| `review-gated-grilling` | `grilling`、`delegated-change-review` | 每次提问前。仅参考后者的[分歧处理指南](./skills/engineering/delegated-change-review/references/disagreements.md)，不启动代码审查。 |
| `review-gated-implementation` | `implement-in-stages`、`delegated-change-review` | 每阶段提交前一次，最后再审查整体改动。 |

出现影响决策的分歧时，先核实事实，再与原评审者核对证据，最多两轮。若仍有重大分歧，主 Agent 会说明各选项的影响，直接请你决定。

评审者只读。代码审查使用 `$review-agent`。未经证实的问题只列为风险，不触发修复或复审。

## 手动调用

目录中的 skill 均为支持的宿主配置了手动调用：`disable-model-invocation: true` 适用于 Claude Code、Pi、VS Code Copilot、Cursor 和 OpenCode 2，`policy.allow_implicit_invocation: false` 适用于 Codex。两处字段必须保持同步。其他宿主可能忽略这些扩展；例如 [OpenCode 1](https://opencode.ai/v1/docs/skills/) 不使用它们控制自动选择。宿主设置也可能发生冲突，需要时应在目标宿主中验证实际行为。

## 外部项目

以下由 skill 驱动的项目继续在各自仓库维护，因为其 skill 需要与专用 CLI、安装器、服务、测试或运行时资产原子演进。这里仅提供发现入口，不将代码复制进这个轻量目录。

### 独立 Skill 产品

- [`AgentRepoRouter`](https://github.com/wufei-png/AgentRepoRouter) — 在仓库、项目级 skill/agent 与原生 coding CLI 之间路由任务，并将仓库扫描、映射配置生成、多 host 安装及软链接管理保留为一个完整产品。
- [`animated-sticker-maker`](https://github.com/wufei-png/animated-sticker-maker) — 将静态参考图与动作提示转换为经过验证的透明动态贴纸。

### Skill 驱动系统

- [`obsidian-vault-pr`](https://github.com/wufei-png/obsidian-vault-pr) — 通过专用 CLI 与审查流程，为已有 Git 管理的 Obsidian vault 提供安全的 Agent 驱动变更管理。
- [`reviewworthy`](https://github.com/wufei-png/reviewworthy) — 为人类主导、AI 辅助的开源贡献提供策略感知、维护者优先的工作流。
- [`git-evidence`](https://github.com/wufei-png/git-evidence) — 跨 GitHub、GitLab 与 Gitee 生成证据优先的工程活动报告。
- [`review-agent-flow`](https://github.com/wufei-png/review-agent-flow) — 结合本地 Agent 支持和独立的持久化执行流程，编排 GitLab 人工与 AI 审查。
- [`AI-Codereview-Gitlab-Opencode`](https://github.com/wufei-png/AI-Codereview-Gitlab-Opencode) — 以 OpenCode Agent Review 为后端运行多平台 AI 代码审查。

## 来源

`first-principles` 参考 [danyuchn/first-principles-skill](https://github.com/danyuchn/first-principles-skill) 的需求删除思路、[mattpocock/codebase-design](https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/SKILL.md) 的模块设计原则及 [YAGNI](https://martinfowler.com/bliki/Yagni.html)。指令为原创编写。

`code-simplifier` 沿用本地的代码简化流程（原 SKILL.md 的 SHA-256 为 `9b44a0a8fd01e4e25283122306e9cf158f8dbfd5e0536bcd10dc7d767a32761d`）。可选的移除验证参考 [antfu-simplify](https://github.com/antfu/skills/blob/4d26183aa3b91563455ad335ddaecd110711b59c/skills/antfu-simplify/SKILL.md)，对兜底路径的判断参考 [ai-slop-cleaner](https://github.com/Yeachan-Heo/oh-my-codex/blob/604c4b879656e0e3227ee4a5d03ac3bff5c930cb/skills/ai-slop-cleaner/SKILL.md)。

`review-feedback` 参考 [review-triage](https://github.com/alannkl/skills/blob/db21686870aa8c375e42ccdca81f5e2055750cac/review-triage/SKILL.md) 分开判断意见是否成立、是否需要处理，参考 [pr-address-feedback](https://github.com/github/awesome-copilot/blob/661f6a79af554bc8dde726805b757a35b3a6224a/skills/pr-address-feedback/SKILL.md) 核对不同来源的 GitHub 反馈。两项均重新编写，未复制上游文件。

| 迁移内容                      | 来源快照                                                                                                                                                                                                          |
| ----------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `humanizer` | 精简改编自 [blader/humanizer@a7d8ee0](https://github.com/blader/humanizer/blob/a7d8ee075f06e624024beac0d4485b179a5e16ab/SKILL.md) · [MIT](./LICENSES/humanizer-MIT.txt) |
| `anti-defensive-writing` | 精简改编自 [Kiterlin/anti-defensive-writing@f516147](https://github.com/Kiterlin/anti-defensive-writing/blob/f516147d017a3fe43ae99192cb89d8261b0c8679/SKILL.md) · [MIT](./LICENSES/anti-defensive-writing-MIT.txt) |
| `prune-tests` | 借鉴 [sorrycc/skills@de5ab15](https://github.com/sorrycc/skills/tree/de5ab15197014935539a1a4229f5add2625315eb/skills/prune-tests) 的独立缺陷检测标准，按指定范围精简，按需使用变异测试。[MIT 声明](./LICENSES/sorrycc-skills-MIT.txt) |
| `worktree-triage` | 沿用 `git-intent-audit` 按意图整理改动的思路，补充原会话缺失时的去留判断。上游 MIT 声明随 Skill 分发。 [`async/auto-git@0f11d52`](https://github.com/async/auto-git/tree/0f11d52b4a91ea504f07a19a957d4b18f3a9c227/skills/git-intent-audit) · [MIT 声明](./LICENSES/auto-git-MIT.txt) |
| `create-github-pr` | 从 `antfu-create-pr` 改编 PR 准备和评审证据流程，从 `pr-polish.md` 引入提交树一致性检查。两份上游 MIT 声明均随 skill 分发。 [`antfu/skills@0ecc25a`](https://github.com/antfu/skills/tree/0ecc25a6dcc805074133f7315fb6965450c70990/skills/antfu-create-pr) · [`mblode/agent-skills@d548dde`](https://github.com/mblode/agent-skills/blob/d548dde71e28e06857f555d3d4bbb6c1d0322869/skills/pr-creator/references/pr-polish.md) · [Anthony Fu 的 MIT 声明](./LICENSES/antfu-skills-MIT.txt) · [Matthew Blode 的 MIT 声明](./LICENSES/mblode-agent-skills-MIT.txt) |
| `reference-image-prompt` | 将六份 Unimage 指南精简为视觉还原和空间布局两份参考资料。上游 MIT 声明随 Skill 分发。 [`huanmu-team/unimage@db916e7`](https://github.com/huanmu-team/unimage/tree/db916e7ea2764e99e8c379adcb63a8c32f06e7ee) · [来源归档](./docs/archive/reference-image-prompt/VENDOR.md) · [MIT 声明](./LICENSES/unimage-MIT.txt) |
| `image-quality-control` | 基于 `ai_images` 项目中的 `b039f14` 版本适配（原入口 SHA-256 `4c7efabb6349ac0ccd89c8217b28e355f707e378b5d611e41ac1967b28d883ee`），增加仅手动调用配置，并将材质与审核指导通用化。 |
| `karpathy-guidelines` | 改编自 [`multica-ai/andrej-karpathy-skills@2c60614`](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/skills/karpathy-guidelines/SKILL.md)，源于 [Karpathy 的原始帖文](https://x.com/karpathy/status/2015883857489522876)。保留四项原则，精简了编码前的提问要求。只有在核对现有信息后仍有影响做法的疑问时才询问用户。[MIT 声明](./LICENSES/andrej-karpathy-skills-MIT.txt) |
| `wait-what`                   | 改编自 [`mattpocock/skills@6fd9479`：`skills/productivity/wait-what/SKILL.md`](https://github.com/mattpocock/skills/blob/6fd947921b935b7e1e69293a200400f0fdd5c15f/skills/productivity/wait-what/SKILL.md)。将使用 Simplified Technical English 的要求改为沿用当前对话的主要语言，并直接写入从 [ASD-STE100](https://www.asd-ste100.org/STE_faq.html) 提炼的表达原则；此适配不宣称完全符合 STE 标准。上游 MIT 声明保存在 `LICENSES/mattpocock-skills-MIT.txt`。 |
| `grilling`                    | [`wufei-png/grilling@64853fe`](https://github.com/wufei-png/grilling/tree/64853fedfc2d02f53013bb8c1666c6316760d289)                                                                                               |
| `review-loop`                 | 基于 [`wufei-png/agent-review-skills@df3a8e6`](https://github.com/wufei-png/agent-review-skills/tree/df3a8e6c76cab0433d10529b50cc6dae573eb9c0)，并恢复了仅手动调用字段                                            |
| `delegated-change-review`     | `SKILL.md` 来自本地用户 skill 快照，SHA-256 `e6266516eacc80eb6fdd1859a0d52e457edb2fa3f2c499655a713fd2e92fea44`；UI 元数据已移除独立提交请求                                                                       |
| `review-gated-implementation` | 本地用户 skill 快照，SHA-256 `3e9f33b12e135d8491a0d31b70413c576f4ba0582c90713894e646c89d31608a`                                                                                                                   |
| `improve-code-comments`       | [`wufei-png/improve-code-comments@f8d0199`](https://github.com/wufei-png/improve-code-comments/tree/f8d019954c05b458c2fef11b3f6e555f5af733ed)；直接复制可安装文件，并增加仅手动调用 metadata。其纯文本清理规则改编自 [`vintasoftware/vinta-ai-workflows@f80a8e0`：`skills/vinta-derive-skills/resources/foundation-skills/deslop-comments/SKILL.md`](https://github.com/vintasoftware/vinta-ai-workflows/blob/f80a8e08f3df73ac6ecbae747733b95f440d94a5/skills/vinta-derive-skills/resources/foundation-skills/deslop-comments/SKILL.md)，上游 MIT 声明保存在 `LICENSES/`。 |
| `sanitize-artifacts`          | 基于 [`kotek-7/dotfiles@bdad3ce`：`dot_agents/skills/sanitize-artifacts/SKILL.md`](https://github.com/kotek-7/dotfiles/blob/bdad3cefc3fb96842ecb4c6b4ae77d2f40ae1c0b/dot_agents/skills/sanitize-artifacts/SKILL.md) 大幅修订；补充了成品范围、隐藏内容检查、保留规则和当前仅手动调用 metadata。该版本的来源仓库中未发现许可证文件。 |
| `codex-native-scheduler`     | 运行代码和测试来自 [`wufei-png/codex-native-scheduler`](https://github.com/wufei-png/codex-native-scheduler)。原 MIT 许可证保存在 `LICENSES/` 和安装目录中。 |
| `docmate`                    | Skill、安装器和测试来自 [`wufei-png/DocMate@b22b125`](https://github.com/wufei-png/DocMate/tree/b22b125269713cd69100e959f9a2cd25cdfc420d)。原 [MIT 声明](./LICENSES/docmate-MIT.txt) 随 skill 分发。 |
| `codex-session-recovery`      | [`wufei-png/codex-session-recovery@17fb753`](https://github.com/wufei-png/codex-session-recovery/tree/17fb75369d51173279989b9d0a0d6779a954ac71)，本仓库增加了压缩会话检索。 |
| `opencode-session-toolkit`    | 英文运行包和测试来自 [`wufei-png/opencode-session-toolkit@6fb12aa`](https://github.com/wufei-png/opencode-session-toolkit/tree/6fb12aa0a25667964ce1b1090e872194f9bb88c9)；中文包及独立发布机制不迁入              |
| `suno-music-explorer`         | 从 [`wufei-png/suno-band-manager-lab@d4e985c`](https://github.com/wufei-png/suno-band-manager-lab/tree/d4e985c1bb55c85f4b61e6fc7ccb95db3f0b7a60/.agents/skills/autonomous-music-explorer) 通用化，增加有上限授权、持久恢复和用户最终选择 |
| `suno-create`                 | 从 [`wufei-png/suno-band-manager-lab@d4e985c`](https://github.com/wufei-png/suno-band-manager-lab/tree/d4e985c1bb55c85f4b61e6fc7ccb95db3f0b7a60/.agents/skills/suno-create) 通用化，支持官方 MCP、批次限额和提交对账 |

`reference-image-prompt` 由 `ai_images` 项目内的工作流通用化。相关的 [`image-quality-control`](./skills/creative/image-quality-control/SKILL.md) 可单独安装，两个 skill 不互为依赖。原工作流还使用宿主提供的 `imagegen` 技能（本机 `SKILL.md` 的 SHA-256 为 `681ddb4ad6d06a2acc78a3535b583f8d0c1ea800ecda3d56370d3310fd2cd4ba`）。[OpenAI 公开的 imagegen 技能](https://github.com/openai/skills/blob/main/skills/.system/imagegen/SKILL.md)是相关的公开参考；核对时本机快照与该文件并非逐字节相同。实际可用的生成与质检工作流取决于宿主和目标项目。

来源仓库的原始文档保存在 [`docs/archive`](./docs/archive/) 中，作为历史来源材料；当前策略以上文为准。上表保留了公开来源仓库及其 Git 历史链接。合并完成后，`improve-code-comments`、`codex-session-recovery` 和 `opencode-session-toolkit` 的旧仓库只作为冻结分发源；后续开发和安装统一使用本仓库，本仓库不再维护它们的独立 installer、版本、Release 压缩包或 ClawHub 发布流程。

`review-tests` 是原创综合设计，参考了 [OpenAI Codex `review-agent@83a4187`](https://github.com/openai/codex/blob/83a418783707f4446aa832b2799d6cacfef75011/codex-rs/skills/src/assets/samples/review-agent/SKILL.md) 的 defect-first 合同、[levnikolaevich/claude-code-skills@ac4f240](https://github.com/levnikolaevich/claude-code-skills/blob/ac4f240070065a8fcebb8ada19a93e07cdd12266/plugins/codebase-audit-suite/skills/ln-23-test-suite-auditor/SKILL.md) 的证据规则、[posit-dev/skills@6d48d6b](https://github.com/posit-dev/skills/blob/6d48d6bef92ff3f2194d5b00e61974e61125711e/posit-dev/review-testing/SKILL.md) 的测试设计审查维度，以及 [obra/superpowers@caa1826](https://github.com/obra/superpowers/blob/caa1826cbadeb88f88c7ad7b3f66178cba01e57d/skills/test-driven-development/writing-good-tests.md) 的独立 oracle 指导。未直接迁入上游文件。

`review-gated-grilling` 的“先独立判断、再基于证据有限讨论、按材料性自适应停止”的审查门参考了 [Liang 等人的多 Agent 辩论研究](https://aclanthology.org/2024.emnlp-main.992/)、[Zhu 等人对置信度与多样性的分析](https://aclanthology.org/2026.findings-acl.1694/)、[Baltaji 等人的从众效应研究](https://aclanthology.org/2024.c3nlp-1.2/) 及 [gstack 的全新上下文 second-opinion 工作流](https://github.com/garrytan/gstack/blob/main/office-hours/SKILL.md)。未直接迁入上游文件。

`implement-in-stages` 的阶段规划和执行步骤最初来自 `review-gated-implementation`。

`docs-context-curator` 是原创综合设计，参考了 [daymade 的文档治理](https://github.com/daymade/claude-code-skills/blob/48a374e9d810960f76c690b6e17aa5bdfe016f7e/daymade-docs/docs-cleaner/SKILL.md)、[渐进式披露](https://github.com/daymade/claude-code-skills/blob/48a374e9d810960f76c690b6e17aa5bdfe016f7e/daymade-claude-code/claude-md-progressive-disclosurer/SKILL.md)及 [Driftlock 的归档边界](https://github.com/KairosSignal/driftlock-agent-docs/tree/c51bca5c0904e0b0f8bd38e86430f4c9214e3678)。它使用可选的有界检查，不引入持久文档依赖图或锁文件。未直接迁入上游文件；人工阅读路径用例需实际执行和测量后，才能作为 token 收益的证据。

`godot-silent-review` 改编自 Uncounted 项目内的 skill。项目专属命令和检查点放在按需读取的参考文件中；出图脚本、引擎、浏览器、字体、游戏素材和运行证据继续保存在项目或本机，不迁入本仓库。

`game-experience-review` 是原创综合设计，参考了 [AlterLab 的结构化试玩流程](https://github.com/AlterLab-IEU/AlterLab_GameForge/blob/5f5148d61986b32299070e87fcd4a1ab3718eacf/skills/workflows/game-playtest/SKILL.md)与 [Yuki001 的设计评审方法](https://github.com/Yuki001/game-dev-skills/blob/f0885d41a2db45e2a97eede248f6e94a0f786a8b/skills/game-design-review/SKILL.md)。未直接迁入上游文件。取证工具与游戏专属命令保留在目标项目中，合成评估用例不代表真实玩家体验。

## 许可证

本仓库及上述合并后的 `wufei-png` skill 均采用 [MIT License](./LICENSE)。迁入内容对应的 MIT-0 及上游 MIT 声明保存在 [`LICENSES`](./LICENSES/) 中。
