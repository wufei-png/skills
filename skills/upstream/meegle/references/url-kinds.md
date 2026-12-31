# Meegle URL 解析

`meegle url decode --url '<URL>' --format json` 是本地解析，返回 `url_kind`、`host`、`simple_name`、`work_item_type`、`work_item_id` 等字段。保留原站点进行授权核对；用 `project search` 将 `simple_name` 转为权威 `project_key`。

| url_kind | 处理 |
|---|---|
| `workitem_detail` | 获取工作项 ID 和真实类型，按请求查询、修改或流转 |
| `workitem_create`、`workitem_draft` | 按空间和类型进入创建流程；草稿视图需要区分已创建实例 |
| `workitem_homepage`、`workitem_homepage_edit`、`view_*` | 类型主页或视图，无具体工作项 ID；更新单个实例时先取得真实 ID |
| `project_home`、`project_overview`、`project_empty` | 空间入口，用 `simple_name` 解析空间 |
| 登录相关入口 | [授权流程](auth-guard.md) |

`is_resource` 表示资源工作项，类型已脱去 `_xxx_resource` 包装。`query.scope`、`query.node` 属于导航上下文。`redirected_from` 表示旧路径已归一化；以解析结果为准。遇到未知、错误、导航或缺少目标 ID 的页面，根据用户意图取得可执行资源，避免把路径片段当作业务参数。
