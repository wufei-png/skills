---
name: lark-contact
version: 1.0.0
description: Resolve Lark/Feishu people and bots by name or ID and read contact details.
metadata:
  requires:
    bins: ["lark-cli"]
  cliHelp: "lark-cli contact --help"
disable-model-invocation: true
---

# Lark Contact

| Task | Identity and command |
|---|---|
| Search people by name or email | `--as user`, [`+search-user`](references/lark-contact-search-user.md) |
| Search bots or agents by keyword | `--as user`, [`+search-bot`](references/lark-contact-search-bot.md) |
| Read a known open_id | `+search-user --user-ids <id>` as user, [`+get-user`](references/lark-contact-get-user.md) as bot |
| Read own details | `+get-user` or `+search-user --user-ids me` as user |

Resolve person vs bot from the name and context, or search both. Reuse a known ID for downstream actions. If several candidates remain and the next operation has side effects, ask the user to select. For `41050` or permission errors, follow [shared rules](../lark-shared/SKILL.md) with the same identity. Cross-tenant users may return empty business fields. `+get-user` supports `open_id`, `union_id` and `user_id`; search-user uses `open_id`.
