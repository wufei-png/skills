# 曲库偏好与作品归档

## 根据反馈找下一次值得尝试的变化

```text
用 $suno-preference-analysis 分析 <本地点赞清单、试听反馈和回执>，范围为 <听众和时间段>。按输出 Clip ID 核对。区分明确选择、点赞、听过的其他候选和只生成过的作品。同一首有多个版本时，同时给出作品数和版本数。
列出有代表性的曲目和反例，说明哪些偏好来自听众原话，哪些只是设置上的共性。给出一个延续方向和一个探索方向，各指出要改的变量和具体试听段落。这次只分析本地材料。
```

[输入格式与证据范围](../../skills/creative/suno-preference-analysis/references/input.md)

## 下载选定整曲

```text
用 $suno-studio-download 将 <指定歌曲链接或 ID> 保存到 <本地目录>，批次名为 <批次名>。复用本目录台账中校验通过的文件。账户计数变化或结果不明时停止，分别列出下载、复用和待核对的曲目。
```

[批次续跑与增量选择](../../skills/creative/suno-studio-download/references/batches.md)

## 整理已有文件

```text
用 $suno-archive-organizer 只读盘点 <每首一目录的暂存区或旧归档>。说明专辑、作品和版本如何归组，指出同名歧义、重复文件和缺失资产，先给我归档计划。
```

需要实际归档时可追加下面这句。

```text
将已核对的内容归档到 <新建的私有目录>，保留原件并校验清单和文件哈希。汇报归档位置、版本数和仍需确认的内容。
```

[暂存格式、旧版归档和完整性校验](../../skills/creative/suno-archive-organizer/references/layout.md)
