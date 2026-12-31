# im +messages-reply

Read [message-write rules](lark-im-message-write.md) once. Resolve the target message ID (`om_xxx`). Use `--reply-in-thread` only when the request calls for a thread reply; omit it for the main chat stream.

```bash
lark-cli im +messages-reply --message-id om_xxx --as user --markdown '<approved content>' --reply-in-thread
```

Use the actual authorized identity and content flag.
