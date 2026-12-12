# 只读评审与意见核实

```text
请只读评审 <差异、测试范围或文档>，以 <目标和已确认契约> 为准。
[可选] 用 $review-tests 检查上述范围的测试能否发现实际缺陷。
[可选] 用 $improve-code-comments 审查上述范围的注释和 docstring。
沿受影响的调用或使用路径核对 <关注点>。
[可选] 对新增 API、配置、导出或依赖，核对实际使用者、长期维护成本和现有替代方案。
将发现按影响排序，每条给出位置、触发条件、影响和修复方向。无已确认问题时，报告实际覆盖范围和待验证项。
```

## 复核已有意见

```text
用 $review-feedback 复核 <粘贴的意见、报告路径、PR 或评论链接>，以 <需求和当前版本> 为准。
拆开一条评论中的不同主张，核对它当时是否成立、现在是否仍存在、是否由本次改动引入。分别判断问题和建议的修法。
给出逐项结论、证据和下一步。需要对外说明时给英文草稿，不发送回复、不标记讨论已解决。
[可选] 直接修复已采纳且属于本次范围的问题，运行相关验证。只交付本地差异。
```

已有意见用 [review-feedback](../../skills/engineering/review-feedback/SKILL.md)。专项审查的 Skill 说明见 [review-tests](../../skills/engineering/review-tests/SKILL.md) 和 [improve-code-comments](../../skills/engineering/improve-code-comments/SKILL.md)。
