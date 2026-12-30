---
name: image-quality-control
description: Check artwork for distracting details and inconsistent style. Edit only on request.
disable-model-invocation: true
---

Inspect the requested image at thumbnail and original size. Match each reference to its intended role. Separate style from subject and identify intentional texture, highlights and quiet areas.

Use the [visual review guide](references/visual-review.md) as needed. Locate distracting detail or drift by region and material. Distinguish defects from expressive marks. Report visible tradeoffs and inspection limits.

Generate or edit only on request using the host image tool. For a new scene, start from the selected style reference. For a correction, use the exact target version. State what should change and what must stay fixed. Apply [material guidance](references/material-prompts.md) locally, including the [brush-width template](references/material-prompts.md#brush-width-adjustment) for stroke changes.

Compare matching regions and the full image with the original. Check for lost texture, weakened lighting and unintended changes. Stop smoothing when it weakens the style.

Preserve originals and approved versions. Keep review crops separate. Save requested outputs and record actual inputs, prompts and versions as needed. Approval of a style applies only to that direction.
