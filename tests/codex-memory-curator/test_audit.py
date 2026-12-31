import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = (
    Path(__file__).resolve().parents[2]
    / "skills/productivity/codex-memory-curator/scripts/audit_memories.py"
)


class MemoryAuditTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.home = Path(directory.name)
        self.session = self.home / "sessions/run.jsonl"
        self.session.parent.mkdir()
        self.session.write_bytes(b"\xff")
        self.store = self.home / "memories"
        self.index = self.store / "MEMORY.md"
        self.summary = self.store / "rollout_summaries/one.md"
        self.summary.parent.mkdir(parents=True)
        metadata = f"cwd=/project, rollout_path={self.session}, updated_at=2026-01-02, thread_id=first"
        self.entry = f"- rollout_summaries/one.md ({metadata})\n"
        header = f"thread_id: first\ncwd: /project\nrollout_path: {self.session}\nupdated_at: 2026-01-02\n"
        self.summary.write_text(header + "\nPrivate content")
        self.raw = self.store / "raw_memories.md"
        self.raw.write_text(
            "## Thread `first`\n" + header + "rollout_summary_file: one.md\n\n"
        )
        self.index.write_text(self.entry)

    def audit(self, *, fails=False):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "--home", str(self.home), "--details"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 2 if fails else 0, result.stderr)
        self.assertNotIn("Private content", result.stdout + result.stderr)
        if not fails:
            return json.loads(result.stdout)

    def test_matching_sources(self):
        result = self.audit()
        self.assertEqual(result["references"], 1)
        self.assertEqual(result["counts"], {})

    def test_cross_check_sources_independently(self):
        self.summary.write_text(self.summary.read_text().replace("first", "other"))
        self.assertEqual(self.audit()["locations"], {"summary_mismatch": [1]})
        self.raw.write_text(self.raw.read_text().replace("first", "other"))
        self.assertEqual(self.audit()["locations"]["raw_mismatch"], [1])

    def test_missing_session_preserves_summary(self):
        self.session.unlink()
        self.assertEqual(self.audit()["locations"], {"unavailable_session_refs": [1]})
        self.assertTrue(self.summary.exists())
        self.summary.unlink()
        self.assertEqual(self.audit()["locations"]["missing_summary"], [1])

    def test_sensitive_values_are_not_printed_or_modified(self):
        self.index.write_text(self.entry + "password=EXAMPLE_TOKEN_VALUE\n")
        before = self.index.read_bytes()
        result = self.audit()
        self.assertNotIn("EXAMPLE_TOKEN_VALUE", json.dumps(result))
        self.assertEqual(result["locations"], {"sensitive_candidates": [["index", 2]]})
        self.assertEqual(self.index.read_bytes(), before)

    def test_bad_reference_is_reported(self):
        self.index.write_text(self.entry.replace("thread_id=", "unknown="))
        self.assertEqual(self.audit()["locations"], {"unparsed_references": [1]})

    def test_unsupported_store(self):
        self.index.unlink()
        (self.home / "memories_v2").mkdir()
        self.audit(fails=True)

    def test_link_to_external_markdown(self):
        other = self.home / "elsewhere.md"
        other.write_text("Private content")
        self.summary.unlink()
        self.summary.symlink_to(other)
        self.audit(fails=True)
