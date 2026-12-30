---
name: skill-manual-only
description: Require explicit invocation for selected skills and verify the settings.
disable-model-invocation: true
---

# Manual-only Skills

Inspect `SKILL.md` and `agents/openai.yaml` before editing. If either has invalid YAML, duplicate keys or an invalid mapping, report the issue and leave both unchanged.

Set `disable-model-invocation: true` in the frontmatter and `allow_implicit_invocation: false` under `policy` in the agent metadata. Use YAML booleans.

Report conflicts without changing them, such as `user-invocable: false` for Claude Code or VS Code, or `metadata.opencode/autoinvoke: true` for OpenCode 2.

For skills bundled with or intended for OpenAI plugins, keep non-empty `interface.display_name` and `interface.short_description` strings in `agents/openai.yaml`. Fill missing or invalid fields from non-empty frontmatter or metadata values (including `metadata.short-description`), then fall back to `name` and `description`. Report any field that remains unresolved.

Preserve unrelated content. Verify the booleans and key uniqueness. Report changes and conflicts. Distinguish metadata checks from tested host behavior.
