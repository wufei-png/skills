# 只读评审与意见核实

```text
请只读评审 <差异、测试范围或文档>，以 <目标和已确认契约> 为准。
[可选] 用 $review-tests 审查 <测试范围>。
[可选] 用 $improve-code-comments 审查 <注释范围>。
沿受影响的调用或使用路径核对 <关注点>。
[可选] 对新增 API、配置、导出或依赖，核对实际使用者、长期维护成本和现有替代方案。
将发现按影响排序，每条给出位置、触发条件、影响和修复方向。无已确认问题时，报告实际覆盖范围和待验证项。
```

## 提交前检查测试与代码

已有同范围独立审查时，只用第一步。

```text
先用 $review-tests 检查 <相关测试>。通过后用 $delegated-change-review 按 <验收条件> 审查 <改动范围>，重点看 <调用路径和边界>。
只交付本地差异。
```

## 复核已有意见

需要在 GitHub 回复、解决线程，或只跟进新增评论时，选择 [PR 意见处理场景](./pr-feedback.md)。

只要判断时，用 `$review-feedback 只读复核 <意见或链接>。`

```text
用 $review-feedback 复核 <意见、报告或链接>，在 <工作树和分支> 修复采纳项。
只交付本地差异，按需附英文回复草稿。
```

允许推送时，把最后一行换成“提交并正常推送到原 PR 分支，核对 head 和 CI。回复只给英文草稿。”

已有意见用 [review-feedback](../../skills/engineering/review-feedback/SKILL.md)。专项审查的 Skill 说明见 [review-tests](../../skills/engineering/review-tests/SKILL.md) 和 [improve-code-comments](../../skills/engineering/improve-code-comments/SKILL.md)。

## 跨仓库只读审核

```text
只读审核 <仓库清单> 的 <目标与判断标准>，按 <已有记录> 去重。区分 fork 自有改动和上游行为、源码推断和实际复现。
[可选] 检查模型自报置信度时，追踪提示词、解析和决策分支，排除检索相似度和校准概率。
按仓库列出基线、覆盖范围、发现和续查入口。遇到访问阻塞就继续其他仓库。
```

## 复盘开放的 PR

```text
用 $review-agent 复盘 <作者> 在 <仓库> 的全部开放 PR，含草稿。参考 $karpathy-guidelines、$tidy 和 $prune-tests 检查 scope creep、过度防御和重复测试。
结合触发条件和实际影响，逐项建议保留、收窄或撤回。单列低频高损失的风险、未验证项和无法读取的 PR。
```
