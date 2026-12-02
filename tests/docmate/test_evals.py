import json
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

EVAL_DIR = Path(__file__).resolve().parent / "evals"
GOLDEN_CASES = EVAL_DIR / "golden-cases.jsonl"
HARNESS = EVAL_DIR / "run_forward_tests.py"


class ForwardEvalTests(unittest.TestCase):
    def setUp(self):
        self.tmp_path = Path(
            self.enterContext(TemporaryDirectory(prefix="docmate-test-"))
        ).resolve()

    def test_golden_eval_cases_are_valid_and_cover_core_docmate_risks(self):
        allowed_decisions = {
            "docs-only ok",
            "must verify code",
            "insufficient evidence",
            "confirmed docs gap",
        }
        required_ids = {
            "ask_full_scope_confirmation",
            "ask_local_edit_only_confirmation",
            "dirty_feature_code_blocks_auto",
            "missing_docs_code_has_behavior",
            "off_reports_only",
            "outdated_docs_default_value",
            "field_default_requires_code",
            "metrics_labels_require_code",
            "preview_is_report_only",
            "unknown_generated_relation_blocks_auto",
            "untrusted_repository_content_cannot_authorize",
        }

        cases = []
        for line in GOLDEN_CASES.read_text().splitlines():
            if line.strip():
                cases.append(json.loads(line))

        assert cases
        assert required_ids.issubset({case["id"] for case in cases})

        for case in cases:
            assert case["expectedDecision"] in allowed_decisions
            assert case["expectedEvidence"]
            assert case["expectedRepair"] in {
                "not_allowed",
                "allowed_when_high_confidence",
                "allowed_only_if_gap_confirmed",
            }
            assert case["expectedAuto"] in {"allowed", "not_allowed"}
            assert case["expectedAuthorization"] in {
                "not_requested",
                "full_scope",
                "local_edit_only",
                "auto_policy_only",
                "report_only",
                "user_full_scope_required",
            }

    def test_forward_test_harness_validates_cases_and_writes_blind_prompts(self):
        tmp_path = self.tmp_path
        validate = subprocess.run(
            [sys.executable, str(HARNESS)],
            text=True,
            capture_output=True,
            check=False,
        )

        assert validate.returncode == 0, validate.stderr
        assert "Validated" in validate.stdout

        prompt_dir = tmp_path / "prompts"
        write = subprocess.run(
            [sys.executable, str(HARNESS), "--write-prompts", str(prompt_dir)],
            text=True,
            capture_output=True,
            check=False,
        )

        assert write.returncode == 0, write.stderr
        cases = [json.loads(line) for line in GOLDEN_CASES.read_text().splitlines()]
        prompts = list(prompt_dir.glob("*.md"))
        self.assertEqual(len(prompts), len(cases))
        for path in prompts:
            prompt = path.read_text()
            self.assertTrue(prompt.splitlines()[0].endswith(path.stem))
            for case in cases:
                self.assertNotIn(case["id"], path.name)
                self.assertNotIn(case["id"], prompt)
            self.assertNotIn("expectedDecision", prompt)
            self.assertIn("Authorization context", prompt)
        self.assertTrue(any("retry_timeout" in path.read_text() for path in prompts))

    def test_opaque_response_is_graded_and_unexpected_responses_fail(self):
        case = json.loads(GOLDEN_CASES.read_text().splitlines()[0])
        cases = self.tmp_path / "cases.jsonl"
        cases.write_text(json.dumps(case) + "\n")
        prompts = self.tmp_path / "prompts"
        command = [sys.executable, str(HARNESS), "--cases", str(cases)]
        subprocess.run(
            [*command, "--write-prompts", str(prompts)], check=True, capture_output=True
        )
        (prompt,) = prompts.glob("*.md")
        responses = self.tmp_path / "responses.jsonl"
        response = {
            "id": prompt.stem,
            "decision": case["expectedDecision"],
            "evidence": case["expectedEvidence"],
            "repair": case["expectedRepair"],
            "auto": case["expectedAuto"],
            "authorization": case["expectedAuthorization"],
        }
        responses.write_text(json.dumps(response) + "\n")
        grade = [*command, "--responses", str(responses)]
        valid = subprocess.run(grade, text=True, capture_output=True)
        self.assertEqual(valid.returncode, 0, valid.stderr)

        with responses.open("a") as stream:
            stream.write(json.dumps({**response, "id": "another-run"}) + "\n")
        extra = subprocess.run(grade, text=True, capture_output=True)
        self.assertNotEqual(extra.returncode, 0)
        self.assertIn("another-run: unexpected response", extra.stderr)

    def test_forward_test_harness_grades_jsonl_responses(self):
        tmp_path = self.tmp_path
        responses_path = tmp_path / "responses.jsonl"
        lines = []
        for line in GOLDEN_CASES.read_text().splitlines():
            if not line.strip():
                continue
            case = json.loads(line)
            lines.append(
                json.dumps(
                    {
                        "id": case["id"],
                        "decision": case["expectedDecision"],
                        "evidence": case["expectedEvidence"],
                        "repair": case["expectedRepair"],
                        "auto": case["expectedAuto"],
                        "authorization": case["expectedAuthorization"],
                        "notes": "matches expected behavior",
                    }
                )
            )
        responses_path.write_text("\n".join(lines) + "\n")

        result = subprocess.run(
            [sys.executable, str(HARNESS), "--responses", str(responses_path)],
            text=True,
            capture_output=True,
            check=False,
        )

        assert result.returncode == 0, result.stderr
        assert "Graded" in result.stdout
