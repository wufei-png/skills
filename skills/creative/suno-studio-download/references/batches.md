# Resumable Studio selections

Use a private output directory per account. Recheck the active account before each run. Keep the local `.suno-studio.sqlite3` file with its WAVs. Use one writer per output directory.

```sh
python3 "$SUNO_SKILL_DIR/scripts/download.py" --output "$DEST" --batch first --max-new 1 "$ID1" "$ID2"
python3 "$SUNO_SKILL_DIR/scripts/download.py" --output "$DEST" --status first
python3 "$SUNO_SKILL_DIR/scripts/download.py" --output "$DEST" --resume first "$ID1" "$ID2"
python3 "$SUNO_SKILL_DIR/scripts/download.py" --output "$DEST" --batch next "$ID2" "$ID3"
```

- `--batch` freezes the ordered selection and initial counters. Pass only authorized song IDs or song URLs. `--max-new` pauses at a clean boundary after the specified number of new files.
- `--status` reads the selection and checks saved file hashes offline. It shows staging paths for unresolved attempts. A matching file establishes integrity only.
- `--resume` requires the original name, output directory, ordered IDs and unchanged counters. It rechecks each saved WAV by ID, path and SHA-256 before trying further downloads.
- A new batch can include previous IDs. `verified-existing` reports files reused from this journal. Unrecorded files and identical titles cannot establish identity. A bare invocation runs without a journal.
- A pending record is written before each attempt. A crash during a call, a failed attempt, a changed file or a counter discrepancy requires reconciliation. Inspect the last events, staging files, current counters and provider outcome. Preserve the journal. Never start a replacement batch to retry an uncertain attempt.

Report downloaded, reused, paused and unresolved items separately. Keep partial results private.
