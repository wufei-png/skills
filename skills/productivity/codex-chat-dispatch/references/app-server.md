# App Server requests

Resolve the existing daemon's endpoint on the selected host. Use the protocol for the installed version. When available, read a known Desktop chat with `thread/read` to confirm the connection. [Codex App Server protocol](https://developers.openai.com/codex/app-server)

On a Unix socket host, run the bundled Python 3.11 client locally or over SSH. Supply the socket path and pass the RPC request as JSON on stdin. Other supported transports can use an existing authenticated App Server client.

```sh
python3 /path/to/skill/scripts/call_app_server.py --socket "$app_server_socket"
```

## Resolve the chat

For a new project chat, use the checkout path on the destination host. Use `threadSource` when the installed protocol supports it.

```json
{
  "method": "thread/start",
  "params": {
    "cwd": "/path/to/project",
    "threadSource": "agent_created_thread"
  }
}
```

Save `result.thread.id` and check the returned directory and settings. For an existing chat, verify its ID and host and use `thread/resume` if it is unloaded. Set a requested chat title with `thread/name/set`. Link to a Desktop project with `move_thread_to_project` using the chat, host, and project IDs. A new chat may appear in the project after its first turn starts.

## Send a message

Use the input types supported by the target API for the material the user provided. This request sends plain text.

```json
{
  "method": "turn/start",
  "params": {
    "threadId": "THREAD_ID",
    "input": [{"type": "text", "text": "Check the current project status."}]
  }
}
```

Omit overrides to inherit configured settings. Use `model` and `effort` for requested turn settings. For an explicit permission change, use `permissions` and `approvalPolicy` as applicable. Check a requested profile with `permissionProfile/list` for the checkout. Use the installed schema for equivalent legacy fields. Apply changes to the requested chat or turn and leave host defaults intact.

## Verify the result

- Match the chat ID to the expected host and project in Desktop. `codex://threads/<id>?hostId=<encoded-host-id>` opens a remote chat.
- Compare the saved user message with the submitted input. Find the `turn_context` by chat and turn ID, then read `cwd`, `model`, `effort`, `approval_policy`, and `sandbox_policy`. Check status in `wait_threads` or `thread/read`.
- A missing reply leaves the result uncertain. Inspect the existing chat or turn before resending. To stop an identified turn, call `turn/interrupt` with its `threadId` and `turnId`.
