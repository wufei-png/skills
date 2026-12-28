# 任务提示词模板 / Task Prompt Templates

复制模板，填写尖括号里的内容。保留需要的 `[可选]` 指令并去掉标记，其余可选行整行删除。

Copy a Chinese prompt and fill in the angle-bracket placeholders. Remove the `[可选]` markers from the lines you keep and delete the other optional lines.

[按场景选择 Skill / Choose by task (Chinese)](../usage-guide.md)

## 协作与交付 / Collaboration and delivery

- [设计决策 / Design decisions](./design-decision.md)
- [只读评审与意见核实 / Read-only review and finding verification](./review-changes.md)
- [复核与修复已有意见 / Assess feedback and fix accepted issues](./review-changes.md#复核已有意见)
- [跨仓库只读审核 / Review across repositories](./review-changes.md#跨仓库只读审核)
- [已有 PR 的文案、提交、冲突与审查 / Maintain existing PRs](./pr-maintenance.md)
  - [只解决冲突并推送](./pr-maintenance.md#解决合并冲突并推送) · [一并更新正文引用](./pr-maintenance.md#解决冲突并同步正文引用)
  - [精简代码和测试](./pr-maintenance.md#精简代码和测试后推送) · [独立复审并推送](./pr-maintenance.md#再做一次独立审查并推送) · [只审查并发表评论](./pr-maintenance.md#只审查并发表评论)
- [复盘开放的 PR / Reassess open PRs](./review-changes.md#复盘开放的-pr)
- [处理 PR 意见与限定授权范围 / Address PR feedback and control scope](./pr-feedback.md)
  - [继续查新意见并回复、解决线程](./pr-feedback.md#继续跟进并处理拒绝项)
  - [只根据已给意见修复推送，不回复](./pr-feedback.md#只处理上面给出的意见)
- [提交前检查测试与代码 / Check tests and code before committing](./review-changes.md#提交前检查测试与代码)
- [日常功能实现 / Implement a feature](./implement-and-verify.md#日常功能实现) · [按复杂度选择审查方式](./implement-and-verify.md#按改动复杂度选择审查方式)
- [复杂功能分阶段实施 / Implement in stages](./implement-and-verify.md#复杂功能分阶段实施)
- [项目探索、限轮实验与索引续查 / Project exploration and experiments](./project-exploration.md)
  - 同步上游后[补充贡献索引](./project-exploration.md#同步上游后补充贡献索引)或[只写探索提示词](./project-exploration.md#同步上游后只写探索提示词)
- [探索上游贡献机会 / Research upstream opportunities](./research.md#探索上游贡献机会)
- [独立开源贡献 / Prepare an upstream PR](./implement-and-verify.md#独立开源贡献)
- [仅简化本次改动 / Simplify a change](./implement-and-verify.md#仅简化本次改动)
- [研判来源不明的工作区改动 / Triage unexplained Git changes](./commit-changes.md#研判来源不明的工作区改动)
- [按意图提交与交付收尾 / Grouped commits and delivery review](./commit-changes.md)
- [跨会话交接与接手 / Session handoff and resumption](./session-handoff.md)
  - [并行下发](./session-handoff.md#并行下发到新会话) · [限时探测](./session-handoff.md#单次探测最多等十分钟) · [异常续跑](./session-handoff.md#检查状态异常时修复并续跑)
- [资料调研 / Research](./research.md)
- [技术文档修订与交付清稿 / Technical editing and delivery cleanup](./revise-technical-writing.md)
- [归并项目文档](./revise-technical-writing.md#盘点和归并项目文档) · [补齐部署指南](./revise-technical-writing.md#根据部署记录补齐新环境步骤)
- [配置与实验记录交付 MR / Document an experiment in an MR](./revise-technical-writing.md#用实验记录交付配置-mr)
- [提示词改动评估 / Prompt change evaluation](./evaluate-prompt-change.md) · [重审方向](./evaluate-prompt-change.md#重审任务方向与遗漏) · [只精简措辞](./evaluate-prompt-change.md#只精简措辞)

## 图片与动画 / Images and animation

- [图片委托与回复跟进 / Image commissions and replies](./ai-image-orders.md)
- [插画动画与样片修订 / Animate illustrations and revise previews](./procedural-animation.md)

## 游戏 / Games

- [从研究报告启动游戏项目 / Start a game from a research report](./implement-and-verify.md#从研究报告启动游戏项目)
- [游戏体验评审 / Game experience review](./game-experience-review.md)
  - [分阶段优化并本地提交](./game-experience-review.md#分阶段优化并本地提交) · [自主优化](./game-experience-review.md#自主优化只讨论不确定的方向)
- [游戏美术与交互排查 / Game art and interaction review](./game-art-interaction.md)
- [游戏对白与叙事修订 / Game dialogue and narrative revision](./game-dialogue-and-narrative.md)

## 音乐 / Music

- [曲库偏好与作品归档 / Music preferences and archiving](./music-library.md)
- [歌曲构思与批次配置 / Song concepts and batch planning](./music-brief.md)
- [歌词与配置复核 / Lyrics and configuration review](./music-review.md)
- [Suno 授权生成与续跑 / Authorized Suno creation and resumption](./suno-create.md)

## 填写示例 / Filled example

```text
用 $review-tests 只读检查 tests/test_cache.py。按 docs/cache.md 的超时约定，现有测试能否发现刷新失败后丢失上次成功结果的回归？
```

## 维护 / Maintenance

- 授权范围内有把握的直接完成。只把拿不准的取舍交给用户，继续其他独立工作。
- 调用 Skill 时只补充任务参数、授权和特殊要求。保留场景差异，用占位符替换私有资料。
- 用同一组用例核验行为变化。 [提示词改动评估](./evaluate-prompt-change.md)
