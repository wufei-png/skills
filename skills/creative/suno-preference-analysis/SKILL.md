---
name: suno-preference-analysis
description: Compare Suno likes, explicit choices and listening notes with clip-linked settings to suggest musical directions and gaps in the available evidence.
disable-model-invocation: true
---

# Suno preference analysis

Agree on the listener, time range and question from the brief. Work offline with the supplied exports. Keep the results private.

1. Separate selections, likes, rejected takes and heard alternatives. Count each clip once per comparison. Count generated inventory separately from heard alternatives. Treat `listen_for` as a future cue. Use an earlier batch for feedback only when it contains actual listener responses within scope.
2. Use [the local analyzer](references/input.md) for structured records. Match a submitted setting through a receipt's output ID and form readback. Keep current page text and planned packages separate. Report missing evidence and conflicting fields.
3. Compare recurring instruments, vocal phrasing, rhythm and production across groups. Check literal Styles matches in context, including negations. Inspect a contrasting take or a counterexample. Compare work counts alongside take counts when reliable work IDs exist. Flag uneven exposure and small samples. Likes alone describe a collection. A preference rate needs comparable heard alternatives.
4. Give the strongest patterns with counts, denominators and representative clip IDs. Separate what the listener said from what you inferred. Suggest a familiar direction and a contrasting experiment, naming one change and a passage to compare. Leave generation and account changes to a separate request.
