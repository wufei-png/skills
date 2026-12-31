---
name: lark-im
disable-model-invocation: true
version: 1.0.0
description: Read, search, send and reply to Lark/Feishu messages; resolve chats, threads, attachments and reactions.
metadata:
  requires:
    bins: ["lark-cli"]
  cliHelp: "lark-cli im --help"
---

# Lark IM

Read [shared rules](../lark-shared/SKILL.md) once per task. Use the same identity throughout unless the user requests a change. Prefer `--as user` for personal chats and messages. Use a shortcut when available; read its reference once when needed. For raw APIs, inspect `lark-cli schema im.<resource>.<method>` first.

## Common operations

- Locate conversations: [`+chat-search`](references/lark-im-chat-search.md), [`+chat-list`](references/lark-im-chat-list.md), [`+chat-members-list`](references/lark-im-chat-members-list.md).
- Retrieve messages: [`+messages-search`](references/lark-im-messages-search.md), [`+chat-messages-list`](references/lark-im-chat-messages-list.md), [`+messages-mget`](references/lark-im-messages-mget.md), [`+threads-messages-list`](references/lark-im-threads-messages-list.md).
- Download attachments: [`+messages-resources-download`](references/lark-im-messages-resources-download.md).
- Send or reply: [`+messages-send`](references/lark-im-messages-send.md), [`+messages-reply`](references/lark-im-messages-reply.md).

For reactions, see [reaction reference](references/lark-im-reactions.md).

For complete message searches, check `meta.pagination.complete` and resume with `meta.pagination.next_token` and the same filters if incomplete. Follow the selected reference for other pagination contracts.

## Message retrieval and resources

### AppLink and Share Links

Prefer CLI-returned links: use `chat_app_link` to open joined conversations, `message_app_link` to open messages, and `share_link` to invite others to groups. If manually building a joined-conversation AppLink, use `https://<applink_host>/client/chat/open?openChatId=<oc_xxx>`, never `chatId=<oc_xxx>` or `lark://...chat_id=<oc_xxx>`.

### Sender names

Use the returned `sender.name`; if unavailable, show the sender ID. System messages may omit the name.

### Default message enrichment (reactions / update_time)

The four message-pulling shortcuts (`+messages-mget`, `+chat-messages-list`, `+messages-search`, `+threads-messages-list`) automatically attach a `reactions` block and (for edited messages) `update_time` to each returned message — no separate `im.reactions.batch_query` call is needed. Pass `--no-reactions` to opt out. For the full contract (output shape, the `im:message.reactions:read` scope requirement, and the "missing field ≠ fetch failure" data rules), read [`references/lark-im-message-enrichment.md`](references/lark-im-message-enrichment.md).

### Compact message output (`--concise`)

When supported, `--concise` returns compact Markdown; it is mutually exclusive with `--format`, `--json`, and `--jq`.

### Opt-in resource auto-download (`--download-resources`)

`+chat-messages-list`, `+messages-mget`, and `+threads-messages-list` accept `--download-resources` to save eligible attachments into `./lark-im-resources/` and add a `resources` array to each message. It is off by default; stickers are not downloadable. A failed attachment is reported on that resource without aborting the message pull. Use [`+messages-resources-download`](references/lark-im-messages-resources-download.md) for one attachment. See [`references/lark-im-message-enrichment.md`](references/lark-im-message-enrichment.md) for the output contract.

**Folder resources** are containers, not files — a folder `file_key` cannot be downloaded directly. Expand it first with `lark-cli im files folder --recursive --file-key <folder_key> --srctype message --srcid <message_id>`, then download the files inside with [`+messages-resources-download`](references/lark-im-messages-resources-download.md).
