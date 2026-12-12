---
name: suno-take-review
description: Assess or compare generated Suno takes using audio or listener feedback. Recommend what to keep and what to change.
disable-model-invocation: true
---

# Suno take review

Start with the audio or listener's notes and the intended sound. Identify the take and passage behind a finding. Use the settings that produced the take when available. If only prompts or measurements are available, identify what to listen for and leave the performance judgment open.

Use [`suno-feedback-elicitor`](https://github.com/zarlor/suno-band-manager/tree/v5.0.0/src/skills/suno-feedback-elicitor) with `--headless:adjustments --no-write` for diagnosis. An isolated defect in a strong take may suit a section repair. If the same problem recurs, inspect the arrangement or generation settings.

- For Styles, Exclude or sliders, pass the current package and `adjustment_recommendations` to [`suno-style-prompt-builder`](https://github.com/zarlor/suno-band-manager/tree/v5.0.0/src/skills/suno-style-prompt-builder) in `--headless:refine` mode and validate the revision.
- For a change to the underlying music or lyrics, use this collection's `suno-song-review` on the affected passage.

Compare the passages that matter to the listener. Identify what is worth keeping and what a proposed revision should improve. Execute a live edit, upload or Create only when authorized.
