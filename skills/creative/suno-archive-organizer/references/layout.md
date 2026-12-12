# Local archive layout

```sh
python3 <skill-directory>/scripts/archive.py STAGING
python3 <skill-directory>/scripts/archive.py STAGING --write NEW_DIRECTORY
python3 <skill-directory>/scripts/archive.py NEW_DIRECTORY --verify
```

## Staging

For an existing `suno-studio-download` batch, use its offline `--status NAME` inventory to pair each downloaded WAV with the matching clip UUID. Stage copies only for records with `file_matches=true`. Keep the download journal and original WAVs together.

Each visible subdirectory holds one clip. Supply exactly one JSON file, one audio file (MP3, WAV, FLAC, M4A, OGG, Opus or AIFF), optionally one cover (JPEG, PNG or WebP) and one lyric file (TXT, MD or LRC). Resolve ambiguous assets before building. Hidden entries are skipped.

```json
{"id":"11111111-1111-4111-8111-111111111111","title":"Shared song",
 "created_at":"2026-01-15T10:00:00Z","album":"First set","work":"Shared song",
 "is_liked":true,"release_candidate":false,"model_name":"example",
 "metadata":{"prompt":"Sung text","tags":"Piano trio","negative_tags":"crowd"}}
```

Only the clip UUID is required in JSON. A supplied lyric file takes precedence over `metadata.prompt`. Keep the source export for extra provider fields. The archive stores selected metadata, including Styles and exclusions, and omits raw provider objects and media URLs. Use `work` to group versions with different titles or distinguish unrelated namesakes. Use `release_candidate` only for a user's deliberate picks.

For a `suno-archive.v1` source add `--legacy`. The helper searches `Liked/` and `Other/` for clip folders with `metadata.json`, checks the source manifest by ID when present and reads the original album and work labels. If current audio has changed, the recorded hash must match a file in `originals-full/`. The archive retains both. Shared artwork under these buckets retains its relative label in `shared_artwork`, separate from track covers. Unrelated masters stay in the source.

## Result

`manifest.json` indexes ordered variants by album and work, explicit release candidates and metadata by clip ID. Each asset value names a file under `objects/`. Identical bytes with the same extension share one object. The leading 64 hex characters are the SHA-256 digest. `manifest.sha256` checks the index itself.

A failed write can leave a partial destination. Keep it separate, resolve the issue and use a fresh destination. Run `--verify` after moving or restoring the archive. Verification checks the index and exact object set against their recorded hashes.
