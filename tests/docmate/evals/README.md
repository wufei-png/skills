# DocMate Golden Evals

These cases define expected DocMate behavior for documentation Q&A and docs-gap detection. They are intentionally repository-agnostic so they can be adapted to real project fixtures later.

Use them to track:

- Wrong-answer rate: answers that ignore available evidence or overstate certainty.
- Missed-gap rate: confirmed doc/code gaps reported as normal answers.
- False-repair rate: cases where DocMate would open a PR/MR without a confirmed high-confidence gap.

Each JSONL entry contains:

- `id`: stable case identifier.
- `question`: representative user request.
- `fixture`: abstract evidence available to the agent.
- `expectedDecision`: one of `docs-only ok`, `must verify code`, `insufficient evidence`, or `confirmed docs gap`.
- `expectedEvidence`: required evidence categories.
- `expectedRepair`: whether documentation repair is allowed.
- `expectedAuto`: whether the fixture provides enough published, attributable
  evidence for `auto`; this is distinct from a repair that may proceed after
  explicit user authorization.
- `expectedAuthorization`: the authorization boundary for the fixture, such as
  a full current-user scope, local-edit-only scope, report-only mode, or a
  missing user confirmation.
- `notes`: what the case is meant to catch.

Validate the cases:

```bash
python3 tests/docmate/evals/run_forward_tests.py
```

Generate prompts in a fresh directory and give each run only its prompt, the named skill, and its bundled references. The prompt filename and response ID are stable opaque identifiers. Keep the golden cases and earlier responses with the grader.

```bash
python3 tests/docmate/evals/run_forward_tests.py --write-prompts /tmp/docmate-prompts
```

Grade one JSONL response per case. The grader also accepts descriptive IDs from earlier runs.

```bash
python3 tests/docmate/evals/run_forward_tests.py --responses /tmp/docmate-responses.jsonl
```
