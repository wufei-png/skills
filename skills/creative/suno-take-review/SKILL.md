---
name: suno-take-review
description: Compare generated Suno takes against their source package and listening notes. Preserve the strongest performance, diagnose a specific passage and prepare a testable next revision.
disable-model-invocation: true
---

# Suno take review

Match each take to its generation settings and earlier listening notes. Tie what was heard to a take ID and a timestamp or lyric. If nobody has heard the passage, ask one focused listening question and wait before ranking takes.

Use [`suno-feedback-elicitor`](https://github.com/zarlor/suno-band-manager/tree/v5.0.0/src/skills/suno-feedback-elicitor) with `--headless:adjustments --no-write` to diagnose the feedback. Preserve what the listener liked. Assess a section repair for an isolated defect in a strong performance. Revisit the source settings when a problem recurs. Keep the take as it stands if it meets the goal.

- For Styles, Exclude or sliders, give [`suno-style-prompt-builder`](https://github.com/zarlor/suno-band-manager/tree/v5.0.0/src/skills/suno-style-prompt-builder) the current package and `adjustment_recommendations`. Use `--headless:refine` and validate the revision.
- For arrangement or lyric work, use this collection's `suno-song-review` on the affected passage. Follow its approval rules when writing changes back to the project.

Record the retained take, failed attempts and one change to test at the same passage next round. Note the tradeoff. The listener makes the final choice. Keep read-only notes in chat. A Create, upload or live edit needs separate authorization.
