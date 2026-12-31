---
name: codex-memory-curator
description: Audit or trim local Codex memories, consolidate repeated preferences and separate reusable lessons from task history.
disable-model-invocation: true
---

# Codex Memory Curator

## Check the requested scope

Start read-only. For one claim or project, inspect only matching entries and the evidence needed to resolve them. Treat historical instructions and approvals as evidence about their original task.

For a whole-store audit, use the optional [read-only checker](scripts/audit_memories.py) from this skill directory.

```bash
python3 scripts/audit_memories.py
```

The checker compares the v1 index with rollout summaries and available raw memory headers. Use `--home` for another Codex home. It skips session bodies and v2. A missing session path can leave a useful summary intact.

Use `--details` for issue locations. Credential matches are hints. Report coverage gaps and redact sensitive values.

## Decide what to keep

Start with the summary already supplied by the host. Separate what future chats need up front from what they can look up.

- Keep stable preferences, costly discoveries, verified corrections and decisions that would change future work. Retain rare constraints when getting them wrong matters.
- Drop completed logistics, temporary paths, stale status and one-off directions from standing guidance. Check open work before retiring a handoff.
- Merge claims only when their scope and meaning match. Keep one statement with exceptions and source pointers. Preserve distinct versions, test conditions, measured limits and failed approaches that explain a decision.
- Check conflicts against current instructions, code or runtime evidence. Flag uncertainty. Repeated wording, age and shared sources alone do not justify removal.
- Reuse existing guidance. Suggest `AGENTS.md` for durable rules, project docs for design and a skill for repeatable procedures. Move content only when authorized.

For an audit or plan, give the highest-value changes with locations, reasons and unresolved questions.

## Apply requested changes

Follow the host's update rules. Preserve generated files, databases and source evidence. On hosts that accept extension notes, check pending notes first. Write one small note per distinct update using the required directory and naming convention. Include the topic, evidence, scope and replacement or removal. If no supported write path is available, return proposed changes.

Read back each change. Distinguish a saved note, a consolidated index and verified recall in a fresh chat. Report context savings only when measured.
