# 资料调研

```text
调研 <问题、版本或时间范围>，交付 <报告或选型建议>。优先用一手资料，标明适用条件和证据缺口。比较选项时统一口径，说明推荐及其成立条件。
[可选] 用 $grilling 讨论 <选型取舍>。
```

决策流程见 [grilling](../../skills/productivity/grilling/SKILL.md)。

## 探索上游贡献机会

适合还没有候选清单的仓库。已有调查报告时，直接用 [plan-upstream-contributions](../../skills/engineering/plan-upstream-contributions/SKILL.md) 规划后续工作。

```text
用 $discover-upstream-contributions 在 <上游仓库> 调查 <方向>，按影响和验证可行性推荐最多 <数量> 项贡献。可在隔离副本复现和测试，不改产品代码、不提交、不推送、不发帖。
记录基线和日期，核对贡献规则、维护者决策、认领和同题工作，说明排除依据。每项给出用户影响、根因与源码链接、复现和正常对照、预期与实测结果、最小改动、验证成本及放弃条件。证据不足可不推荐。
```

需要同时生成任务提示词时，用 `$plan-contributions`。索引和提示词默认保存在仓库工作区外的同一目录。
