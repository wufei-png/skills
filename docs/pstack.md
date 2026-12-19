# 在 Codex 里选用 pstack

**只装一个就选 `why`。** 接手陌生仓库、精简 PR 或判断能否删除兼容逻辑时，先查清当初的取舍。日常实施和审查继续用[现有工作流](./usage-guide.md)。

## 哪些可以原样安装

以下三项来自 Lauren Tan 的 [pstack](https://github.com/cursor/plugins/tree/37a77f767cd0a409a746e00bff005f6a9166d218/pstack)（[MIT](https://github.com/cursor/plugins/blob/37a77f767cd0a409a746e00bff005f6a9166d218/pstack/LICENSE)）。它们都能单独阅读和使用，无需配置 Cursor 专用代理或模型。按项目选装即可。

| 什么时候用 | 推荐项 | 可以直接用的提示词 |
| --- | --- | --- |
| 改上游代码前，确认一个看似多余的分支能否删掉 | [`why`](https://github.com/cursor/plugins/blob/main/pstack/skills/why/SKILL.md) | 用 $why 只读追溯这个回退分支。找出引入和后来修改它的提交、PR 讨论，分开写作者原意、你的推断和查不到的部分。 |
| 写定时任务、批量下载或断点续跑逻辑时，检查重复执行的后果 | [`principle-make-operations-idempotent`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-make-operations-idempotent/SKILL.md) | 用 $principle-make-operations-idempotent 只读检查下载流程。文件已经落盘、台账还没更新时中断，下一次如何避免重复下载或误报完成？只给本地测试方案。 |
| 英文 PR 正文或维护者回复已有草稿，想删掉套话 | [`unslop`](https://github.com/cursor/plugins/blob/main/pstack/skills/unslop/SKILL.md) | 用 $unslop 精简下面的英文回复。保留命令、数字、引用、未验证项和项目要求的披露。只返回草稿。 |

`unslop` 处理文字。要减少代码抽象、判断某段改动能否移出 PR，用 [`code-simplifier`](../skills/engineering/code-simplifier/SKILL.md)。

### 安装到目标项目

在目标项目根目录运行。下面固定了核对过的 CLI 版本和上游提交，仅安装 `why`。需要另外两项时，把 `--skill why` 换成 `--skill why unslop principle-make-operations-idempotent`。

```bash
npx --yes skills@1.11.0 add \
  https://github.com/cursor/plugins/tree/37a77f767cd0a409a746e00bff005f6a9166d218/pstack \
  --skill why --agent codex -y
```

安装器会写入项目的 `.agents/skills/` 和 `skills-lock.json`。这三项未附带本仓库用于 Codex 手动调用的 `agents/openai.yaml`，需要严格限制自动调用时先核对宿主配置。本仓库只提供链接，安装本仓库不会带入它们。

## 哪些做法已融入现有工作流

下面的入口无需安装 pstack。

| 上游思路 | 在本仓库怎么用 |
| --- | --- |
| [`blast-radius`](https://github.com/cursor/plugins/blob/main/pstack/skills/blast-radius/SKILL.md) 和 [`interrogate`](https://github.com/cursor/plugins/blob/main/pstack/skills/interrogate/SKILL.md) | [一次审查](../skills/engineering/delegated-change-review/SKILL.md)、[多轮审查](../skills/engineering/review-loop/SKILL.md)及各自的共识版会追查间接使用者，用具体输入检验兼容性。例如导出端省略零值后，旧版读取器还能否恢复任务？保留只读审查和原有轮数限制。 |
| [`principle-prove-it-works`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-prove-it-works/SKILL.md) | [分阶段实施](../skills/engineering/implement-in-stages/SKILL.md)和[带审查的实施](../skills/engineering/review-gated-implementation/SKILL.md)按每阶段承诺的结果验收。修复前后用同一输入复验，另查一个应保持不变的相邻场景。 |
| [`correct`](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md) | [`review-feedback`](../skills/engineering/review-feedback/SKILL.md) 区分重复评论与缺陷复发。获准修复时，用能检出原问题的检查验证修复，有覆盖缺口且在授权范围内才补回归测试。 |

## 哪些暂时跳过

- [pstack 的 `how`](https://github.com/cursor/plugins/blob/main/pstack/skills/how/SKILL.md) 和[独立版 `poteto/how`](https://github.com/poteto/how/blob/main/skills/how/SKILL.md) 都指定了 Cursor 的 `Task` 和 `generalPurpose` 接口。在 Codex 里读代码时，可直接要求“从入口跟到最终写入，标出沿途的数据变化、失败路径和文件位置”。
- [`no-comments`](https://github.com/cursor/plugins/blob/main/pstack/skills/no-comments/SKILL.md) 依赖专用代理，还可能修改实现。只想检查注释时用 [`improve-code-comments`](../skills/engineering/improve-code-comments/SKILL.md)。
- [`poteto-mode`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md) 和 [`swarm`](https://github.com/cursor/plugins/blob/main/pstack/skills/swarm/SKILL.md) 涉及成套技能、模型路由或云端任务，单独安装无法提供这些能力。
- [verification-skill-example](https://github.com/poteto/verification-skill-example) 适合参考如何按功能组织验收，示例产品是虚构的，驱动程序未提供。[noodle](https://github.com/poteto/noodle) 是代理编排工具，[brainmaxxing](https://github.com/poteto/brainmaxxing) 引入持久化记忆，两者都需要另行决定是否接入项目。
