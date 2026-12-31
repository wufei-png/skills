# Meegle 授权流程

每项业务任务先检查授权；同一 profile、站点且授权有效时复用结果。任务切换时重新确定目标 host，不继承以前的 URL 或 host。

1. 有 URL 时先执行 `url decode`，保留返回的 `host` 为本次目标站点、`url_kind`、`simple_name`、`work_item_id`；按 [URL 类型](url-kinds.md) 分流。无 URL 时使用用户明确指定的目标站点，未指定则留空。
2. 用户明确指定 profile 时，所有命令使用同一 `--profile <name>`；否则省略。执行 `meegle auth status --format json`，读取 `authenticated` 和 `host`。将目标 host 与登录 host 比较（域名小写、去尾点，端口仍应一致）。两者都非空且不同则停止业务调用，请用户切换或指定对应 profile。
3. 已授权则继续业务，并保存有效 `$host`（登录状态中的 host 优先，其次目标 host）。未授权时沿用该选择，都缺失时让用户选择飞书项目 (`project.feishu.cn`)、Meegle (`meegle.com`) 或自定义域名。使用同一 profile 执行 `meegle auth login --host <host>`，等待 OAuth 完成。失败则报告原因并停止；成功保存有效 `$host`，及时通知用户再继续，不重复登录。
4. URL 属于 `workitem_detail` 时，用 `project search` 获取权威 `project_key`，再查询或执行对应 SOP；其他类型按 URL 参考处理。所有业务命令沿用相同 profile。

缺少 CLI 时提示安装，并检查 Node.js 18+。OAuth 失败时可请用户在终端手动登录。
