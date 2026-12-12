---
name: suno-archive-organizer
description: Plan, build or verify an offline Suno archive with album and take groups, deduplicated assets and SHA-256 checks.
disable-model-invocation: true
---

# Suno archive organizer

Use the [local archive helper](references/layout.md) with Python 3.11+. Keep creative material and manifests in private storage.

1. Identify the supplied staging folder or legacy archive. Inspect an example and check which metadata, alternate recordings and artwork the layout includes. Plan first. Report clips, groups, duplicate audio, alternate originals and any gaps.
2. When the user requests a build, use a **new** destination outside the source. Preserve every clip ID even when several clips share the same bytes. The helper groups takes by album and work, using normalized titles as a fallback. Review ambiguous groups before suggesting a release sequence. Only explicit selections belong in the release shortlist.
3. Verify the saved manifest and object checksums. Report the archive path, counts and unresolved items. Leave source files and previous archives intact. Integrity checks establish byte consistency. Listening quality and publication decisions require separate review.
