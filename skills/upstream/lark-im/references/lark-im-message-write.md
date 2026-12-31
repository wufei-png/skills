# Sending and replying to messages

Use [shared rules](../../lark-shared/SKILL.md) once. External messages require explicit user authorization for recipient or target message, intended content and identity. Reuse clear authorization already given; resolve ambiguity before sending. With `--as bot`, the bot must have access to the chat. User sends require `im:message.send_as_user` and `im:message`; bot sends require `im:message:send_as_bot`.

Choose exactly one of `--markdown`, `--text`, `--content`, `--image`, `--file`, `--video` or `--audio`.

- `--markdown` for formatted reports, headings, lists and links. Converts to a single `zh_cn` post; headings and whitespace may be normalized, and full Markdown features are not guaranteed. For exact logs, code, indentation or literal Markdown use `--text`; preserve multiline input with shell quoting or a file/stdin where supported.
- `--content` supplies exact JSON matching `--msg-type` (e.g. `post` for a title or multiple locales).
- Media flags accept existing keys, URLs and cwd-relative paths. `--video` requires `--video-cover`; voice files must be Opus. Upload local inline Markdown images first with `im images create` and use `![alt](img_xxx)`. Remote Markdown images can be dropped on upload failure; check warnings. `--attachment` is repeatable and attaches bare `file_xxx` keys to a post; do not mix with an existing `files` array or standalone media flags.
- Mention in text/post: `<at user_id="ou_xxx">name</at>` (use `all` for @all). Card mentions use the separate card workflow.
- For retries, preserve `--idempotency-key` (max 50 characters; one-hour deduplication) and check the receipt before repeating an uncertain delivery. `--dry-run` previews the request; report successful delivery from returned `message_id` and `chat_id`.
