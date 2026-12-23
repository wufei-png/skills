# 歌词与配置复核

[歌曲复核](../../skills/creative/suno-song-review/SKILL.md) · [试听迭代](../../skills/creative/suno-take-review/SKILL.md)

## 批次审核模板（按需选用）

```text
用 $suno-song-review 复核 <曲目范围>，直接写回有把握的歌词和配置。核对写回前后的歌词哈希和关联配置，不提交生成。
底稿冲突、词义或唱法存疑的改动只放进离线差异报告，按编号展示完整段落。汇总已改、未改和待定曲目。
```

只查歌词时可把范围限定为“押韵和可唱性”。

生成 HTML 时可沿用项目已有工具，或在本仓库根目录运行以下命令。用 `--help` 查看提案字段。[独立报告脚本](../../scripts/render_lyric_diff.py)

```sh
python3 scripts/render_lyric_diff.py review.html < proposals.json
```

## 多轮试听记录（按需选用）

```text
用 $suno-take-review 比较 <候选与试听记录>，将推荐版本、失败尝试和下一轮对比的段落写入 <记录路径>。
```

生成时见 [Suno 授权生成与续跑](./suno-create.md)。
