---
name: skill-manual-only
description: Set and verify manual-only invocation for selected skills. Preserve unrelated metadata and report conflicts.
disable-model-invocation: true
---

# Manual-only Skills

For the skills the user specifies, create or update these YAML boolean fields without duplicate keys:

- In the `SKILL.md` frontmatter: `disable-model-invocation: true`.
- In `agents/openai.yaml`, under `policy`: `allow_implicit_invocation: false`.

These fields control implicit invocation only in hosts that support them. Report conflicts without changing them, such as `user-invocable: false` for Claude Code or VS Code, or `metadata.opencode/autoinvoke: true` for OpenCode 2.

For skills bundled with or intended for OpenAI plugins, keep non-empty `interface.display_name` and `interface.short_description` strings in `agents/openai.yaml`. Fill missing or invalid fields from non-empty frontmatter or metadata values (including `metadata.short-description`), then fall back to `name` and `description`. Report any field that remains unresolved.

Preserve all other fields and content. Inspect both files before editing; if either has invalid YAML, duplicate keys, or a required mapping with the wrong type, report the issue and leave both unchanged. Verify the parsed booleans and absence of duplicate keys; report verification results, changed paths, and conflicts. Claim host behavior only if tested.
