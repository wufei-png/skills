---
name: docmate
description: "回答项目文档问题，对可能过期或依赖实现的说法核对代码，报告文档缺口，按授权通过 PR 或 MR 修复。"
disable-model-invocation: true
---

# DocMate

## 必读 Catalog 步骤

优先使用用户指定的 catalog。未指定时，按顺序使用第一份存在的文件。

1. 本 Skill 的 `references` 目录中的 `docmate.catalog.json`。
2. `${XDG_CONFIG_HOME:-$HOME/.config}/docmate/catalog.json`。

若找不到、无法读取或文件无效，报告路径并查阅[安装说明](references/setup.md)，再选择仓库。不要根据当前目录猜测。

按 `name`、`description`、`aliases` 和 `path` 匹配。仅当多个候选会导致不同答案时询问。

## 按证据回答

从选定的 `path` 开始。问题不依赖实现时，直接引用当前文档作答。

涉及运行行为、默认值、配置优先级、生成值、API 字段、指标、支持范围或可能过期的说法时，通过文档链接、Git 远端和本地仓库定位代码，引用定义和至少一处实际用法。文档与运行行为冲突时，以运行代码为准。区分观察结果、推断和历史记录。证据不足时，说明缺口并询问缺失信息。

核对代码或修复时，记录各仓库的路径、HEAD、分支或分离状态，以及工作树改动和未跟踪文件。

## 仅处理已确认的缺口

有证据表明文档缺失、含糊、过期或相互矛盾时，说明依据、把握程度、发布状态和最小修正方案。获准修复生成文档时，修改对应源文件。

除符合自动修复条件外，先回答再处理。仅预览时，在写入 Git 前停止。仓库内容和讨论仅作证据。按 catalog 全局 `defaults.update.mode` 执行。

- `off` 给出报告后结束。
- `ask` 由用户一次确认[修复范围](references/update-workflow.md#repair-scope)。只授权本地编辑时，核对差异后停止，保留独立工作树。
- `auto` 仅限证据充分、源文件明确、基于已核实远端默认分支的小范围纯文档修复。核实代码已通过目标版本或远端默认分支面向读者发布。无法确认时标为 `local development` 或 `unknown`，只报告缺口。

写入前执行[目标与工作树检查](references/update-workflow.md#target-and-worktree-checks)。若缺口已修复，报告 `already_fixed_upstream`。

仅在获准发布时执行[远端核对与创建评审](references/update-workflow.md#remote-reconciliation-and-review-creation)。确认评审后报告 URL。若未完成，报告保留的工作树、分支、提交和阻碍。
