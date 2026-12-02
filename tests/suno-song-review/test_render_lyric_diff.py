import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts/render_lyric_diff.py"
PROPOSAL = {
    "id": "L2",
    "song": "门 <未关>",
    "section": "末副歌",
    "before": "门还开着\n一步一步走来\n灯还亮着",
    "after": "门还开着\n慢一步走来\n灯还亮着",
    "reason": "留出换气位置",
    "tradeoff": "减少重复",
    "listen_for": "听下一句起音",
}


class LyricDiffTest(unittest.TestCase):
    def run_report(self, path, rows):
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(path)],
            input=json.dumps(rows),
            text=True,
            capture_output=True,
        )

    def test_renderer_belongs_to_the_optional_project_prompt(self):
        prompt = (ROOT / "docs/prompts/music-review.md").read_text(encoding="utf-8")
        self.assertIn("](../../scripts/render_lyric_diff.py)", prompt)
        for name in ("suno-song-review", "suno-take-review"):
            with self.subTest(skill=name):
                package = ROOT / "skills/creative" / name
                self.assertFalse(any(package.rglob(SCRIPT.name)))
                for entry in ("SKILL.md", "agents/openai.yaml"):
                    self.assertNotIn(
                        SCRIPT.name, (package / entry).read_text(encoding="utf-8")
                    )

    def test_full_context_escaped_and_reviewable_as_plain_text(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "review.html"
            result = self.run_report(path, [PROPOSAL])
            self.assertEqual(result.returncode, 0, result.stderr)
            html = path.read_text(encoding="utf-8")
            for text in (
                "L2 · 门 &lt;未关&gt; · 末副歌",
                " 门还开着\n<del>-一步一步走来</del>\n<ins>+慢一步走来</ins>\n 灯还亮着",
                "留出换气位置",
                "减少重复",
                "听下一句起音",
            ):
                self.assertIn(text, html)

    def test_duplicate_approval_id_preserves_previous_report(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "review.html"
            self.assertEqual(self.run_report(path, []).returncode, 0)
            before = path.read_bytes()
            result = self.run_report(path, [PROPOSAL, PROPOSAL])
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("duplicate proposal ID", result.stderr)
            self.assertEqual(before, path.read_bytes())
