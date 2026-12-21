# Match a review reel to its source

Use the edit map from the exact reel the reviewer saw. A later edit can remove or reorder excerpts. For a retimed shot, dissolve, variable frame rate or mixed frame rates, use the editor's native timeline or presentation timestamps.

The optional [lookup script](../scripts/review.mjs) requires Node.js 22 or later. It reads JSON files and writes results to standard output. Run it from the skill directory or use the installed script's full path.

```sh
node scripts/review.mjs cuts.json
node scripts/review.mjs --reel 00:02.5 cuts.json
node scripts/review.mjs --source 00:10:12 first.json second.json
node scripts/review.mjs --baseline retained.json cuts.json
```

Use one constant integer frame rate across the reel and source. Times accept minutes and seconds, fractional seconds, or `MM:SS:FF` with a zero-based frame within the second. A decimal selects the frame containing that time. Frame ranges include their start and exclude their end.

## Cut list

```json
{
  "fps": 24,
  "frames": 72,
  "segments": [
    {"name": "Wide", "from": 0, "to": 48, "start": 480, "end": 528},
    {"name": "Detail", "from": 48, "to": 72, "start": 240, "end": 264}
  ]
}
```

`from` and `to` cover the reel continuously from zero. `start` and `end` locate the same number of frames in the source. The total `frames` and each segment's `name` or `id` are optional. In this example reel time 00:02.5 maps to source frame 252, displayed as 00:10:12. Reverse lookup lists every use of a source frame.

## Optional retained frames

For partial revisions, supply one cut list and one baseline. Both files must carry the same `sha256` string identifying the reviewed reel. The baseline's `measures` array holds unique source frame records such as `{"f": 240}`. The script compares the supplied identifiers and reports coverage and gaps by source frame. Verify the video digest separately and check the user's decision for each occurrence of repeated footage.
