---
name: meegle
description: Manage Feishu Project/Meegle work items, fields, comments, attachments, MQL queries, todos and work-item status transitions.
disable-model-invocation: true
---

# Meegle

按用户语言回答。有 URL 时先用 `url decode` 解析，再按 [授权流程](references/auth-guard.md) 检查目标站点。无 URL 时直接检查授权。[CLI 指南](references/cli-guide.md) 按需查参数和输出契约。同一任务内复用已完成的授权检查、身份和已读参考；目标站点或 profile 改变时重新核对。

## 选择命令

| 任务 | 命令 / 参考 |
|---|---|
| URL、空间、工作项详情和批量查询 | `url decode`、`project search`、`workitem get`、`+batch-get`；[命令参数](references/command-reference.md#workitem-get) |
| 搜索工作项、待办 | `workitem query` / `mywork todo`；[MQL 基础](references/mql-basics.md) 与 [运算符](references/mql-operators.md)；[查询翻页](references/command-reference.md#workitem-query) |
| 查询操作记录、评论、附件 | `workitem list-op-records`、`comment list` / `add`、[附件协议](references/attachment.md) |
| 创建或更新工作项、角色 | [创建 SOP](references/sop-create-workitem.md) / [更新 SOP](references/sop-update-workitem.md)；[字段序列化](references/field-values.md) |
| 查询节点 / 流转状态 | `workflow get-node` / [状态 SOP](references/sop-transition-state.md) |
| 类型、字段、角色、人员 | [元数据](references/workitem.md)、`user search` / `user me` |
| 查询关联与评论 | [关联和评论命令](references/misc.md) |

`workitem query` 首查最多 50 条，全量查询用返回的 `session_id` 和 `group_pagination_list` 翻页，续页不再传 MQL。优先用目标命令的 `--help` 查参数；[命令参数](references/command-reference.md) 只读取命中小节。写字段时 `field_value` 为字符串，数组和对象先 JSON 序列化。附件上传必须绑定目标字段并回读验收。多人复合字段整体覆盖：保留全部已有人员和其他值，写后回读确认；完整操作见字段参考。

## 请求处理流程

收到用户输入后依次执行：

1. **参数提取**：从自然语言中提取空间名、工作项类型、时间、人员、筛选条件；含 URL 时先调 `url decode` 解析，按 [references/url-kinds.md](references/url-kinds.md) 的 `url_kind` 分支决定进入哪个 SOP 或拒绝。**禁止**自己从 URL 截取路径段作参数。注意区分空间名与筛选维度（如「XX空间下YY业务线的缺陷」中 XX 才是空间名）。

2. **参数确认**（禁止猜测）：用探测命令校验空间（`project search`）、类型（`workitem meta-types`）、人员（`user search`）。结合上下文消歧；仍无法唯一确定时展示候选并询问；缺失必填合并为一条消息询问。个人待办（`mywork todo`）可跳过；URL 经 `url decode` 拿到 `simple_name` 后仍需 `project search` 转权威 `project_key`（同名空间可能有多个无权限）。

3. **元数据收集**（无需用户参与）：调用 `workitem meta-fields` 获取字段定义（需要特定字段用 `field_keys`，模糊查询用 `field_query`）。**必须同时传 `--project-key` 与 `--work-item-type`**；缺一都会拿到错误 / 空 / 跨类型污染的字段配置。涉及角色时并行调 `workitem meta-roles`。关键字段识别：状态字段 type=`_work_item_status`（含「完成/关闭/终止」的值为完成态）、排期字段 type=`schedule`（MQL 用 `__字段名_开始时间` / `__字段名_结束时间`）、优先级字段 key=`priority`。简单直调场景（仅需 project_key + work_item_id，如 `comment add`）可跳过本步。

4. **执行**：调用目标命令；批量或全量任务遵循 [并行与翻页规则](references/performance.md)。

## 错误处理

**总则**：失败后从返回的 `err_msg` / `inner_err` 中提取错误原因，针对性修正后重试；**最多自动重试 2 次**，连续 3 次同类失败后停止并向用户说明。

**熔断条件**（立即终止，禁止盲目重试）：
- 空间未找到（`project search` 连续 3 次失败）
- Permission Denied（当前用户对该空间无访问权限）

详细自愈规则与错误速查表（涵盖字段格式、节点流转、人员转换等常见报错）见 [references/error-handling.md](references/error-handling.md)。

仅当用户明确要求链接或链接是交付物时，读取 [链接生成](references/url-links.md)。
