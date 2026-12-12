# Local evidence

Use Python 3.11+ and paths to private JSON files. The helper prints JSON to stdout. Pass each `--term` separately. Both optional arguments can be omitted.

```sh
python3 <skill-directory>/scripts/analyze.py feedback.json --receipts receipts.json --term piano --term "brush drums"
```

## Feedback

```json
{"records": [
  {"clip_id":"11111111-1111-4111-8111-111111111111","signal":"selected",
   "listening":{"instrumentation":["brush drums"],"vocals":["close harmony"]}},
  {"clip_id":"22222222-2222-4222-8222-222222222222","signal":"rejected",
   "listening":{"rhythm":["straight eighths"]}}
]}
```

Use an optional string `work_id` for verified siblings. Each signal reports `known_works` and `clips_with_work_id`. One work can occur in multiple groups. Keep title-only matches unlinked.

Choose one comparison signal per clip from `selected`, `liked`, `rejected`, `heard`, `created` or `unplayed`. Keep notes from different listeners or periods in separate comparisons. A missing like carries no negative vote. Use `listening` tags for explicit observations about `instrumentation`, `vocals`, `rhythm` or `style`. A tag records presence, not why somebody liked a take.

For a likes-only export containing `records[].clip_id`, use `--liked-export`. This also reads `current_detail_page.styles_displayed` and prejoined `id_bound_receipts[].form_readback` where the exporter already verified the output ID. If available, `readback_fields_present` limits the evidence. A separate receipt file is optional.

## Receipt file

```json
[{"output_ids":["11111111-1111-4111-8111-111111111111"],
  "form_readback":{"styles":"Piano trio, brush drums","instrumental":false,
                   "weirdnessPercent":35,"styleInfluencePercent":70,"maxMode":false}}]
```

Use only returned output UUIDs. Exclude input references, predecessor IDs and title matches. A plan, a provider result without settings or a ledger with only a request hash cannot supply a form readback. Use integer UI percentages from 0 to 100. Leave missing settings unknown.

`controls` reports known counts and distributions by signal. A conflict removes only the disputed field. `style_mentions` lists literal substring hits by source, each with its own coverage. Use the clip IDs to inspect wording and compare against listening notes before drawing conclusions.
