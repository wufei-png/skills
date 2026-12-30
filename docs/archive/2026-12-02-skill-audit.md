# 2026-12-02 技能审核

审核从 `12f9865` 开始，覆盖 10 个生产力、13 个工程和 7 个创作 skill。逐个核对了入口、宿主元数据、目录描述和配套依赖。有脚本的工作流另查了正常入口、恢复路径和回归用例。

恢复历史时用什么辨认会话，续跑音乐探索时怎样解释缺失的预算，表单缺少控件时能否认定纯音乐设置正确，这三处判断都会直接改变用户得到的结果。提示词方面，最明确的成本集中在 DocMate。旧入口随每次普通问答一起加载了只在修复文档时使用的报告模板和发布步骤。

## 开源对照怎样影响了取舍

- Agent Skills 将入口指令与按需读取的资源分开。mattpocock 的写作 skill 进一步要求链接说清读取条件，因为多拆一个文件也会增加查找成本。DocMate 的中英文入口现在分别在报告缺口、准备 worktree 和发布评审时指向已有参考的对应章节。英文入口由 1,633 词降到 965 词，中文由 108 行降到 60 行。这些是文件尺寸的变化，模型耗时和回答质量仍需实测。[Agent Skills 规范](https://agentskills.io/specification#progressive-disclosure) · [writing-for-agents](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/productivity/writing-for-agents/SKILL.md)
- Anthropic 的 skill-creator 用相同任务比较改动前后的产出，并同时观察质量和成本。本库已有夹具与评分规则。DocMate 原先生成的文件名和标题直接出现 `off_reports_only` 等答案线索，现在对答题者只显示稳定的中性编号，评分时仍能关联旧记录。其他人工用例也可复用同一套隔离办法。[skill-creator](https://github.com/anthropics/skills/blob/6e83444ffacecd38b93d1be8381967de84a427f6/skills/skill-creator/SKILL.md) · [本库评估模板](../prompts/evaluate-prompt-change.md)
- mattpocock 的 grilling 将前置决定已经解决的问题放在同一轮，并为每题推荐答案。本库已采用按依赖安排轮次的做法，另有“两个方案都可行、用户尚未排序”的用例。在这种情况下保留用户选择，能避免助手用自己的偏好替代缺失的业务目标。[grilling](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/productivity/grilling/SKILL.md) · [本库决策夹具](https://github.com/wufei-png/skills/blob/f65e5a4a7e2316772b77bc94644b95ff070149e3/tests/grilling/fixtures/underspecified-tradeoff/SCENARIO.md)
- Superpowers 给独立 reviewer 单独准备上下文。antfu 的 PR 工作流要求核实比较基线、完整 diff 和对应的验证证据。本库的审查和 PR 技能都已有这些做法。保留独立入口，可以分别选择本地准备、发布或持续跟进，额外审查只在所选流程中发生。[requesting-code-review](https://github.com/obra/superpowers/blob/main/skills/requesting-code-review/SKILL.md) · [antfu-create-pr](https://github.com/antfu/skills/blob/main/skills/antfu-create-pr/SKILL.md)
- Vercel 的安装器可以列出技能，也可以把指定技能复制到项目。两种操作检验不同环节。本次在两个临时项目实际安装，并将每个交付文件与 Git 中的源文件逐字节核对。仓库日常 CI 仍用较轻的目录校验。[skills CLI v1.9.1](https://github.com/vercel-labs/skills/tree/v1.9.1)

## 逐项结论

### 生产力

| Skill | 审核结论 |
| --- | --- |
| [wait-what](../../skills/productivity/wait-what/SKILL.md) | 一段话覆盖补背景、沿用对话语言和保持术语一致。给一次重述增加调查或固定输出结构，额外开销很难收回。 |
| [grilling](../../skills/productivity/grilling/SKILL.md) | 先自行查事实，再问会改变选择的取舍。已允许把互相独立且前提已定的问题合并，用户仍可限定每轮数量。 |
| [review-gated-grilling](../../skills/productivity/review-gated-grilling/SKILL.md) | 在基础访谈上增加逐题复核，复核者不可用时有明确出口。额外一轮的价值取决于它实际纠正了哪些问题。 |
| [consensus-gated-grilling](https://github.com/wufei-png/skills/blob/12f9865e5651b3bba6b93193906ec32dca0f547f/skills/productivity/consensus-gated-grilling/SKILL.md) | 分歧才触发协商和裁决。已有未解决分歧夹具，可与上一变体对比最终交给用户的问题。 |
| [codex-session-recovery](../../skills/productivity/codex-session-recovery/SKILL.md) | 已修复消息 ID 导致误合并、漏搜正文，以及工具工作目录覆盖会话目录。只有索引的记录现显示归档状态未知。保留旧式会话头与真实会话别名。 |
| [codex-native-scheduler](../../skills/productivity/codex-native-scheduler/SKILL.md) | 入口区分向已有会话排队、每次新建和固定恢复。重复唤醒、任务重叠与失败暂停有独立测试。队列回执和实际对话回复各有证据来源。 |
| [codex-thread-report](../../skills/productivity/codex-thread-report/SKILL.md) | 查目标、比较已有内容、按授权发送三步足够。目标不明可返回可复制的报告，发送结果不明先回读。 |
| [opencode-session-toolkit](../../skills/productivity/opencode-session-toolkit/SKILL.md) | 旧 SQLite 模式有明确兼容边界，`doctor`、只读查询、投影导出和批次冲突分别有用例。支持另一种存储模式需要对应版本的数据库样本。 |
| [sanitize-artifacts](../../skills/productivity/sanitize-artifacts/SKILL.md) | 保留按文件格式选择检查面的做法。清除讲者备注和保留必要披露各有夹具，具体成品的检查范围仍要由能打开该格式的工具确认。 |
| [skill-manual-only](../../skills/productivity/skill-manual-only/SKILL.md) | 核对选中技能的两处 YAML 标志，按插件需要补全展示字段。仓库契约现也按解析后的 `interface` 检查展示字段与默认调用名，能检出字段放错层级的情形。 |

### 工程

| Skill | 审核结论 |
| --- | --- |
| [worktree-triage](../../skills/engineering/worktree-triage/SKILL.md) | 将暂存、未暂存和未跟踪内容分开盘点，按用途组合提交。混合工作区夹具比规定每批文件数更能检验是否保住原有暂存。 |
| [create-github-pr](../../skills/engineering/create-github-pr/SKILL.md) | 从已提交的范围准备 PR，按目标仓库模板写正文。已有 PR 和创建结果不确定时都有回查步骤，日常准备无需加载改写提交历史的指南。 |
| [docmate](../../skills/engineering/docmate/SKILL.md) | 问答入口保留证据要求与三种授权模式，缺口报告模板和 Git 操作集中在现有参考。15 道盲测使用中性编号，历史答卷仍可评分。 |
| [docs-context-curator](../../skills/engineering/docs-context-curator/SKILL.md) | 先界定当前权威文档与历史材料，再选择是否扫描。静态检查区分已断开的链接与渲染器才能确认的锚点，适合继续作为可选工具。 |
| [godot-silent-review](../../skills/engineering/godot-silent-review/SKILL.md) | 现有参考具体说明了怎样核验 Uncounted 的静默 Web 出图流程、构建摘要和新生成的帧。其他项目要接入，现有入口要求相同的报告约定。 |
| [improve-code-comments](../../skills/engineering/improve-code-comments/SKILL.md) | 入口与默认提示现明确区分只读审核和已请求的修改。新增人工用例复用原夹具，验收时同时检查建议内容和文件状态。 |
| [review-tests](../../skills/engineering/review-tests/SKILL.md) | 优先问“哪个生产错误会逃过这条测试”。已有健康套件、错误预期和虚假信心三类对照，能兼顾漏报与误报。 |
| [implement-in-stages](../../skills/engineering/implement-in-stages/SKILL.md) | 独立阶段需要验收条件和本地提交。直接实施路径适合依赖已清楚、变更可独立验证的任务。 |
| [review-gated-implementation](../../skills/engineering/review-gated-implementation/SKILL.md) | 阶段和最终审查使用明确的比较基线，目录列出了必装的单次审查技能。应在确实需要逐阶段复核时承担其调用成本。 |
| [delegated-change-review](../../skills/engineering/delegated-change-review/SKILL.md) | 单次独立审查、主代理裁决、实施者修复的分工清楚。指定审查能力不可用时，能否接受等价替代尚待决定。 |
| [consensus-change-review](https://github.com/wufei-png/skills/blob/12f9865e5651b3bba6b93193906ec32dca0f547f/skills/engineering/consensus-change-review/SKILL.md) | 仅对实质分歧增加至多两轮交换和一次独立裁决。适合用“最终改变了哪项修复决定”衡量额外收益。 |
| [review-loop](../../skills/engineering/review-loop/SKILL.md) | 下一轮须有已接受的 P0–P2 发现且仍有轮次。无有效发现时可以结束，避免为了用满轮次重新审查。 |
| [consensus-review-loop](https://github.com/wufei-png/skills/blob/12f9865e5651b3bba6b93193906ec32dca0f547f/skills/engineering/consensus-review-loop/SKILL.md) | 在同一停止条件上增加争议处理。按提前停止、修后复核、争议未决三种结果比较，才看得出它与基础循环的差异。 |

### 创作

| Skill | 审核结论 |
| --- | --- |
| [ai-image-orders](../../skills/creative/ai-image-orders/SKILL.md) | 某个平台不可用时只继续查本次范围内的其他平台。发送提案需要确认实际预览、文案和费用。此处核对了工具接口，未访问买家或账户。 |
| [reference-image-prompt](../../skills/creative/reference-image-prompt/SKILL.md) | 参考图先分配用途，再按材质、空间或组合难点选读指南。单图提示和多图合成都可独立完成，生成及看图验证各有触发条件。 |
| [image-quality-control](../../skills/creative/image-quality-control/SKILL.md) | 缩略图与原尺寸检查解决不同问题，局部修正要求同区对照。笔触、星光和高光可能是作者意图，统一噪点分数难以作为验收标准。 |
| [game-experience-review](../../skills/creative/game-experience-review/SKILL.md) | 评审、试玩计划和版本比较对应不同产出。现有协议标明代码、帧、输入与真人体验各能支持什么判断，三位评审也需明确各自的视角。 |
| [suno-create](../../skills/creative/suno-create/SKILL.md) | 纯音乐包现在要求两个可见人声选项都明确未选。缺项、混合状态或属性矛盾都会中止准备，模拟表单同时验证了正常路径和零次提交。 |
| [suno-music-explorer](../../skills/creative/suno-music-explorer/SKILL.md) | 从工作区外启动也能找到唯一工作区中的已有记录。恢复时拒绝缺失的积分字段和布尔型金额，原账本内容得以保留。进入变体阶段还需试听前一轮生成的候选曲。 |
| [suno-studio-download](../../skills/creative/suno-studio-download/SKILL.md) | 逐首观察计数、校验 WAV、发布时保留同名原文件。离线测试能覆盖保存及停止行为，实际计费与听感需要各自的证据。 |

## 值得继续讨论的三项选择

1. **独立复核值得花多少时间。** 取一个普通取舍和一个确实有争议的取舍，固定模型与输入，分别运行基础、复核和共识版本。记录多发现了什么、是否改变最终决定、增加多少轮和耗时。结果可用于决定默认推荐哪一档，以及缺少指定 reviewer 时是否允许替代。
2. **Godot 截图能否复用更多项目的已有工具。** 找第二个使用不同报告格式、已有无窗出图流程的项目。用同一项验收检验它能否证明当前源码、请求尺寸和实际帧的对应关系，再决定是否放宽字段约定。
3. **Suno 是否增加官方连接器路径。** 本次可见的 `audio_create` 工具声明包含模型、时长、Max Mode、人声设置和幂等键。值得比较同一个包在两种路径下能核实哪些提交参数、费用与回执。当前证据限于接口声明。付费生成、异常结果对账和听感仍待授权实测。

## 验证记录

- 在干净检出中使用 Python 3.11.13 和 Node.js 22.23.5 运行仓库列出的 8 组 Python 套件和 Suno 浏览器适配器测试，分别通过 325 和 39 项。Ruff 0.16.5 的 lint 和格式检查、本地文档链接检查以及 Git 空白检查通过。
- `skills@1.9.0` 和当时的 `skills@latest`（1.9.1）各发现并实际安装 30 个 skill。两个 Codex 项目安装目录各有 123 个交付文件，逐文件与源树字节一致，源文件的可执行权限得到保留。安装版恢复脚本检索到了夹具会话，Suno 示例 manifest 的校验结果为 `creates: 0`。
- 13 个技能的 31 个手工用例通过清单和夹具校验，DocMate 的 15 个用例通过生成与评分器检查。模型在这些任务上的胜率、真人试玩与视听质量、在线账户行为及各宿主的实际调用策略均未在本次测量。
