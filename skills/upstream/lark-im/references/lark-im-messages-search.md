# im +messages-search

Use [shared rules](../../lark-shared/SKILL.md) once. Search across chats with explicit `--as user` or `--as bot` and retain that identity. Use `+chat-messages-list` for a known conversation's chronological history.

```bash
lark-cli im +messages-search --query '' --chat-id oc_xxx --start '<ISO 8601 with offset>' --end '<ISO 8601 with offset>' --page-all --format json --as user
```

- Resolve chat names using [`+chat-search`](lark-im-chat-search.md); use known `chat_id` directly. Optional filters include `--sender`, `--sender-type`, `--chat-type` and `--include-attachment-type`. Use real keywords for `--query`; for activity review, use an empty query and meaningful time/person/chat filters. Determine relative dates at execution time. Weekly reports default to Monday through today when unspecified.
- The shortcut already fetches full message content and conversation context automatically. Use `chat_id`, `chat_name`, `chat_partner`, `sender.name`, `message_id`, `create_time` and `thread_id` for evidence. For deeper context use [`+chat-messages-list`](lark-im-chat-messages-list.md) or [`+threads-messages-list`](lark-im-threads-messages-list.md).
- Default is one page. `--page-all` auto-paginates, capped at 40 pages; `--page-limit` enables bounded auto-pagination. For complete reports check `meta.pagination.complete`; resume from `meta.pagination.next_token` or `data.page_token` with `--page-token` and the same filters. Check stderr truncation notices when using `--jq`, CSV or NDJSON. Do not summarize an incomplete result as exhaustive.
- Image/file placeholders do not download bytes; use [`+messages-resources-download`](lark-im-messages-resources-download.md). See [resource rendering](lark-im-chat-messages-list.md#resource-rendering) for folder messages.
- Preserve IDs and context of important findings; group results by topic or thread. On permission errors, use shared auth guidance for `search:message` and the selected identity.

Use `lark-cli im +messages-search --help` for the current flags.
