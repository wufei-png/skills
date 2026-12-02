---
name: suno-take-review
description: Compare generated Suno takes against their source package and listening notes. Preserve the strongest performance, diagnose a specific passage and prepare a testable next revision.
disable-model-invocation: true
---

# Suno 试听迭代

用 `比较 <歌曲的候选或试听记录>` 开始。也可只给一条成品和一个想解决的听感。手动调用本入口时，按本轮问题打开下列技能的 `SKILL.md`。沿用项目指定的版本或宿主已发现的安装路径，Codex 用户安装可在 `~/.agents/skills/<name>/` 和 `~/.codex/skills/<name>/` 找到。

1. **对齐版本。** 找到曲目、实际生成时的配置、候选 ID 或音频文件、当前配置和上轮试听记录。标出候选各自的母版、相同条件和已改字段。用户指出的保留点、淘汰理由及已失败的尝试带入下一轮。
2. **定位听感。** 用 `suno-feedback-elicitor` 将用户原话对应到候选、时间点或歌词段落。区分用户实听、可用工具对音频的实际观察、客观测量和配置推测。没有试听证据时给出最短的 A/B 试听问题，拿到反馈再判断。只有链接、波形或响度时，保留尚待人耳判断的部分。
3. **作出取舍。** 写出每条候选最值得保留的具体表现，圈定本轮最影响歌曲的一处。局部破音、剪断尾字等偶发问题，优先保留好表演并评估局部修复；相同音乐问题在多个候选或多轮中重现时，再查生成配置。按现有模型和账户实际可用功能决定是否建议局部替换、续接或重生成。成品已达到目标时可以直接收下。
4. **只动相关的东西。** 主唱位置、音色、配器描述或控制项由 `suno-style-prompt-builder` 接收 Feedback 的调整建议并验证。副歌推不起来时用 `mc-arrangement-arch` 或 `mc-melody` 检查进退和乐句。歌词挤拍时，用 `lw-mandarin`、`lw-cantonese` 或 `lw-english` 对照真实唱法。需要重写一段制作提示或 hook 时可用 `suno-songwriter`。涉及新唱词或写回项目时沿用 `suno-song-review` 的“写回和送审”约定与项目生成器。
5. **准备下一次比较。** 记下保留的候选、具体问题、改动前后、预期听点和取舍。每次优先检验一个主要改动，必要的联动项一起说明。下轮把新候选与本轮保留版的同一段比较，记录改善、退步或听不出差异。最终选择沿用用户的试听决定。

用 Feedback 的 `--headless:adjustments --no-write` 取得建议，由本入口按项目约定统一记录。只读时直接在回复里给出比较结果。实际 Create、局部编辑或上传只在本轮明确授权的范围内执行。
