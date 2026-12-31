---
disable-model-invocation: true
name: lark-wiki
version: 1.0.3
description: Resolve Lark Wiki links, browse nodes and spaces, list members and move existing nodes.
metadata:
  requires:
    bins: ["lark-cli"]
  cliHelp: "lark-cli wiki --help"
---

# Lark Wiki

Read [shared rules](../lark-shared/SKILL.md) once for this task. Default to `--as user`; use bot identity when explicitly requested and keep identity consistent throughout lookups and writes.

| Task | Command / reference |
|---|---|
| Resolve a Wiki URL, node token or object token | [`+node-get`](references/lark-wiki-node-get.md) |
| Browse spaces and nodes | [`+space-list`](references/lark-wiki-space-list.md), [`+node-list`](references/lark-wiki-node-list.md) |
| List space members | [`+member-list`](references/lark-wiki-member-list.md) |
| Move an existing resource into or within Wiki | [`+move`](references/lark-wiki-move.md) |

Use `+node-get` to obtain `space_id`, `node_token`, `obj_token` and `obj_type`. A wiki node token is distinct from the object token. `+node-list` takes a real `space_id` and optionally the Wiki parent node token; `+member-list` defaults to one page, so include `--page-all` when complete results are required. Fix permission or invalid-parameter errors before retrying.

Personal document library / `my_library` means the Wiki personal library; resolve the space before writing. To move a Wiki node out to Drive, use the official `wiki +move-to-drive`. For content use [lark-doc](../lark-doc/SKILL.md) and for file search, comments or Drive operations use [lark-drive](../lark-drive/SKILL.md). Route by resource path rather than host name.
