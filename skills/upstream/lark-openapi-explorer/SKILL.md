---
name: lark-openapi-explorer
version: 1.0.0
description: Discover and call official Feishu/Lark OpenAPI endpoints when existing domain skills or registered CLI commands cannot handle the request.
metadata:
  requires:
    bins: ["lark-cli"]
disable-model-invocation: true
---

# OpenAPI Explorer

Read [shared rules](../lark-shared/SKILL.md) once per task. Prefer an installed domain skill or CLI shortcut; inspect `<service> --help` and the registered method schema first.

If no registered command covers the request:

1. Choose the user's brand: [Feishu index](https://open.feishu.cn/llms.txt) (default) or [Lark index](https://open.larksuite.com/llms.txt).
2. Follow the relevant module index to the official API document. Extract the exact method, path, parameters, body, response, scopes and limits. Do not guess endpoints or fields.
3. Execute the authorized request using `lark-cli api METHOD /open-apis/... --params '<json>' --data '<json>'` with the intended identity. Omit unused flags. Apply shared high-risk confirmation and dry-run rules.
4. For an API-discovery request, report the endpoint, key parameters, scopes, example and relevant limits in the user's language. For a business task, return its result.
