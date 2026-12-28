---
name: sanitize-artifacts
description: Remove production notes and chat residue from selected deliverables while preserving audience needs, attribution and behavior.
disable-model-invocation: true
---

# Sanitize Artifacts

Remove production residue from visible content and, when applicable, hidden content.

## Scope

- Use artifacts explicitly named or selected by the user, including artifacts from earlier work. When the request refers to the current task and there is one clear deliverable, use that deliverable. Do not treat every dirty or recently viewed file as authorized scope. Ask when the target is ambiguous.
- Identify the source of truth before editing. When an artifact is generated, update its source and regenerate it when practical instead of patching disposable output.
- Work on a delivery copy before removing hidden data that might be difficult to restore. Do not erase collaboration history from an artifact that is still being actively edited unless the user requested that result.

## Decide What Belongs

Keep what the audience needs, including assumptions, compatibility limits, warnings, citations, attribution, license notices, provenance, required disclosures and accessibility content.

Apply production guidance through the artifact’s structure and wording. Remove prompt fragments, review history, scaffolding and examples used only to convey intent.

Remove credentials or private data only when clearly accidental and unnecessary for the audience. Preserve uncertain material and flag it for review.

## Inspect the Whole Artifact

1. Read the artifact as a new audience member. Check its purpose, audience, terminology, assumptions, headings, captions, links, examples, and voice.
2. Use appropriate format-specific tools when available. Inspect comments, tracked changes, speaker notes, document properties, author and path metadata, hidden rows or sheets, invisible or off-canvas objects, embedded files, and cached data when the format can carry them.
3. Rewrite the artifact itself instead of adding explanations about the cleanup. Keep one coherent voice and remove seams left by iterative feedback.
4. Verify facts, links, citations, required disclosures, and intended behavior. Render or open the delivery format when layout or hidden surfaces matter, then inspect it again.
   For batch checks of local file links in Markdown or HTML, consult the `docs-context-curator` skill when available.

## Output

For text returned in chat, put the revised artifact first. Add a change summary only when the user asks for one.

For files, save to the requested location. Otherwise update the selected text source or create the delivery copy needed for safe cleanup. Outside the artifact, report changed paths, checks run, surfaces inspected and any surface the available tools could not inspect. Do not claim an exhaustive security or privacy scan.
