# im +messages-send

Read [message-write rules](lark-im-message-write.md) once. Send only to the authorized target using exactly one of `--chat-id <oc_id>` or `--user-id <ou_id>`; resolve ambiguous recipients by chat/contact search.

```bash
lark-cli im +messages-send --chat-id oc_xxx --as user --markdown '<approved content>'
```

Use the actual authorized identity and content flag. For existing messages or thread replies, use [`+messages-reply`](lark-im-messages-reply.md).
