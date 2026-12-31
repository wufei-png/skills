---
name: lark-drive
version: 1.0.0
description: Search, resolve and download Lark Drive resources; read and write comments and inspect or request permissions.
metadata:
  requires:
    bins: ["lark-cli"]
  cliHelp: "lark-cli drive --help"
disable-model-invocation: true
---

# Lark Drive

Read [shared rules](../lark-shared/SKILL.md) once for this task. Prefer `--as user` for personal resources and retain the chosen identity. Read only the reference for the operation.

| Task | Command / reference |
|---|---|
| Find documents, wiki, sheets or files | [`+search`](references/lark-drive-search.md) |
| Resolve an ambiguous URL, wiki or resource type | [`+inspect`](references/lark-drive-inspect.md) |
| Download a file or preview its contents | [`+download`](references/lark-drive-download.md), [`+preview`](references/lark-drive-preview.md) |
| Read or write standalone comments | [`+list-comments`](references/lark-drive-list-comments.md), [`+add-comment`](references/lark-drive-add-comment.md), [`+add-reply`](references/lark-drive-add-reply.md) |
| Inspect permissions or request access | [`+permission-get-setting`](references/lark-drive-permission-get-setting.md), [`+member-list`](references/lark-drive-member-list.md), [`+apply-permission`](references/lark-drive-apply-permission.md) |
| Grant collaborator access | [`+member-add`](references/lark-drive-member-add.md), [permission guide](references/lark-drive-permission-guide.md) |

- Route by URL path/token, including doubao.com; resolve Wiki with `+inspect` before operations requiring the underlying resource. Do not infer its type from its node token.
- Search title/content with the actual filters; `--created-by-me` selects original creator, `--mine` selects owner. For complete results, handle pagination and truncation notices.
- Online document content → [lark-doc](../lark-doc/SKILL.md); Wiki hierarchy → [lark-wiki](../lark-wiki/SKILL.md).
- Permission-setting queries are for one resource. For tenant policy or security-label restrictions, follow the permission guide; do not retry as a different identity or treat them as missing scopes.
- Establish the exact target, authorized change and scope before high-risk writes; follow the shared confirmation rules.
