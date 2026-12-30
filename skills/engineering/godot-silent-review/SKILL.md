---
name: godot-silent-review
description: Review Godot screenshots and keyframes without opening desktop windows. Requires a Web capture runner.
disable-model-invocation: true
---

Find `project.godot` from the user's path or working directory. Check the project's capture instructions and runner. For Uncounted, read `references/uncounted.md`.

Require an existing runner with headless Godot import/export and an independent headless `chrome-headless-shell` for every launch. Reject fallbacks to system Chrome, native windows or offscreen windows. Keep tools and assets in the project and captures in its ignored output directory.

Run the documented command against current sources in a fresh result directory. Use requested sizes or project defaults. On incompatible tooling, missing dependencies or capture failure, stop and report the gap and available logs. Leave dependencies unchanged.

Check diagnostics and the report from this run. Require `status: passed`, `fresh_export: true`, a matching export SHA-256, all requested sizes and stages, and existing `frames[].file` images.

Inspect the relevant images, pairing keyframes for motion or contact. Link screenshots and the report. Name the actual Web renderer and review font. Distinguish visual observations from script assertions and flag coverage gaps. Native performance, font equivalence, continuous motion and playthrough claims need separate evidence.
