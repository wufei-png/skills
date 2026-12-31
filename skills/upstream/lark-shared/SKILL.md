---
name: lark-shared
disable-model-invocation: true
version: 1.1.0
description: "Use for lark-cli setup/auth tasks: auth login/status/logout, user vs bot identity, business-domain permissions (--domain, including all/docs/drive), missing scopes, revoking authorization, or handling _notice JSON."
metadata:
  requires:
    bins: ["lark-cli"]
---

# lark-cli 共享规则

同一任务只读取一次，复用已确定的身份与授权。

- `--as user` 代表用户本人，`--as bot` 代表应用。Bot 查询无权访问的个人资源可能返回空成功。
- JSON 成功信封使用 `ok == true`，错误码在 `error` 内；查看具体操作结果，批量请求核对各项状态。
- 登录或配置返回 `verification_url`、`verification_uri_complete`、`console_url` 时，原样展示 URL 并使用 `lark-cli auth qrcode` 生成 PNG 二维码；用户要求时用 ASCII。
- 保护密钥，按用户已授权的目标和范围执行写入；高风险请求支持时使用 `--dry-run`。退出码 10 是确认门禁，展示准确的 action、risk 和关键参数，取得用户明确同意后按 hint 追加确认 flag。
- 文件参数使用 CWD 下的相对路径；大 JSON 或文件输入优先使用 stdin（具体命令契约优先）。

| 场景 | 参考 |
|---|---|
| 身份、授权、scope、登录 | [身份与权限](references/lark-shared-identity-and-permissions.md) |
| 解析输出、编写封装 | [输出契约](references/lark-shared-output-contract.md) |
| 高风险确认或 exit 10 | [高风险操作](references/lark-shared-high-risk-approval.md) |
| 首次配置或 `config init --new` | [配置](references/lark-shared-config-init.md) |
| `_notice`、版本更新 | [更新提示](references/lark-shared-update-notice.md) |
