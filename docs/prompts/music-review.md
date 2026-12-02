# 歌词与配置复核

生成前可用 `$suno-song-review 复核 <歌曲或配置>`，生成后可用 `$suno-take-review 比较 <候选或试听记录>`。[歌曲复核](../../skills/creative/suno-song-review/SKILL.md) · [试听迭代](../../skills/creative/suno-take-review/SKILL.md)

## 批次审核模板（按需选用）

项目采用配置直接写回、唱词集中送审时，复制下面的提示词，或在当次请求中明确引用本节。

```text
用 $suno-song-review 逐首复核 <曲目范围或审核入口>。以现行配置为底稿，先读本批研究和复核记录。已通过的改动按获批原文写回对应版本，底稿有冲突时标出。已否决的改动有新依据再提。

检查主备 Styles、Exclude、控件、hook、段落起伏与配器留白。歌词重点看押韵、可唱性和氛围，保留有效的停顿、省略与跳接。基于配置推测的效果留待试听。允许整首零改动。

有明确收益的配置直接写回。新唱词及依赖这些唱词的配置先送我审核。把提案集中到一份红绿 Git 风格 HTML，沿用提案编号，附曲目、段落、原句与改句的完整上下文、理由、取舍和试听点。写回后按项目方式重建并校验，汇总已审首数、零改动首数、已写回项和待审编号。
```

只做歌词专项时，可把范围改为“仅复核押韵和可唱性”。配置也要先审时，把写回条款替换为“所有改动先送审，等我确认后再写回”。

生成 HTML 时可沿用项目已有工具，或在本仓库根目录运行以下命令。用 `--help` 查看提案字段。[独立报告脚本](../../scripts/render_lyric_diff.py)

```sh
python3 scripts/render_lyric_diff.py review.html < proposals.json
```

## 多轮试听记录（按需选用）

```text
用 $suno-take-review 比较 <候选与试听记录>。把保留版本、失败的尝试和本轮要检验的一项改动记到 <项目试听记录>。下一轮对比同一段，由我试听定稿。
```

需要讨论创意取舍时可使用 [grilling](../../skills/productivity/grilling/SKILL.md)。提交生成的模板见 [Suno 授权生成与续跑](./suno-create.md)。
