# 跨会话交接与接手

## 准备交接

```text
根据 <记录与实际状态>，在 <位置> 为 <任务> 写交接稿。保留已定事项、完成证据、下一步、授权边界和待决问题。附上防止重复执行所需的提交号或回执。
[可选] 用 $codex-thread-report 发给 <目标 Codex 会话链接或 ID>。
```

发送到现有 Codex 会话的流程见 [codex-thread-report](../../skills/productivity/codex-thread-report/SKILL.md)。

## 接手已确认任务

```text
根据 <交接稿或计划> 继续 <任务>，做到 <完成条件>。核实进度和回执，从首个未完成且获授权的步骤继续。结果不明的操作别重复，先推进其他项。只把无法查明的关键取舍交给我。
[可选] 先用 $codex-session-recovery 查找 <会话 ID、项目或关键词>。
```

本地会话查找流程见 [codex-session-recovery](../../skills/productivity/codex-session-recovery/SKILL.md)。

## 并行下发到新会话

```text
用 $codex-chat-dispatch 将 <任务编号与提示词> 并行发到 <主机和项目>。每项单开会话，不指定标题。使用 <模型和推理强度>，权限为 <本次授权设置>。
```

## 单次探测，最多等十分钟

```text
检查 <任务或运行 ID>，最多等 10 分钟。超时就报告进展和续查入口，结束本轮检查，保留运行中的任务。
```

## 检查状态，异常时修复并续跑

```text
检查 <任务或运行 ID>。完成后核对产物，正常运行时报告进度。异常时在 <授权范围> 内直接修复并续跑，避免重复提交或计费。只有修法或上次执行结果拿不准时再问我。
```

下发流程见 [codex-chat-dispatch](../../skills/productivity/codex-chat-dispatch/SKILL.md)。
