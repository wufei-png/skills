import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = (
    Path(__file__).resolve().parents[2]
    / "skills/creative/suno-preference-analysis/scripts/analyze.py"
)
A, B, C = [str(i) * 8 + "-1111-4111-8111-111111111111" for i in (1, 2, 3)]


class PreferenceTests(unittest.TestCase):
    def analyze(self, records, receipts=None, *options, fails=False):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "feedback.json"
            src.write_text(json.dumps({"records": records}))
            args = [sys.executable, str(SCRIPT), str(src), "--term", "piano", *options]
            if receipts is not None:
                receipt = Path(tmp) / "receipt.json"
                receipt.write_text(json.dumps(receipts))
                args.extend(["--receipts", str(receipt)])
            run = subprocess.run(args, text=True, capture_output=True, check=False)
            self.assertEqual(run.returncode, 2 if fails else 0, run.stderr)
            return run.stderr if fails else json.loads(run.stdout)

    def test_exact_outputs_only_and_separate_denominators(self):
        rows = [
            {
                "clip_id": A,
                "title": "Twin",
                "signal": "selected",
                "listening": {"rhythm": ["Swing", "swing"]},
            },
            {
                "clip_id": B,
                "title": "Twin",
                "signal": "created",
                "current_detail_page": {"styles_displayed": "PIANO"},
            },
        ]
        result = self.analyze(
            rows,
            [
                {
                    "output_ids": [A, C],
                    "previous": B,
                    "form_readback": {
                        "styles": "Piano with strings",
                        "lyrics": "PRIVATE",
                        "maxMode": False,
                        "weirdnessPercent": 0,
                    },
                }
            ],
        )
        self.assertEqual(result["unmatched_receipt_outputs"], 1)
        selected = result["groups"]["selected"]
        self.assertEqual(selected["observations"]["rhythm"], {"swing": [A]})
        self.assertEqual(selected["listening_coverage"], {"rhythm": 1})
        self.assertEqual(selected["controls"]["maxMode"]["counts"], {"false": 1})
        self.assertEqual(selected["controls"]["weirdnessPercent"]["counts"], {"0": 1})
        self.assertEqual(selected["style_mentions"]["piano"]["readback"], [A])
        other = result["groups"]["created"]
        self.assertEqual(other["with_readback"], 0)
        self.assertEqual(
            other["style_mentions"]["piano"], {"displayed": [B], "readback": []}
        )
        self.assertNotIn("PRIVATE", json.dumps(result))

    def test_prejoined_likes_preserve_unknowns_and_exclude_conflicts(self):
        result = self.analyze(
            [
                {
                    "clip_id": A,
                    "id_bound_receipts": [
                        {
                            "form_readback": {
                                "styles": "piano",
                                "instrumental": False,
                                "model": "unused",
                            },
                            "readback_fields_present": ["styles", "instrumental"],
                        },
                        {
                            "form_readback": {
                                "styles": "cello",
                                "instrumental": False,
                                "maxMode": None,
                            }
                        },
                    ],
                },
                {"clip_id": B, "package_result_receipts": [{"styles": "Piano"}]},
            ],
            None,
            "--liked-export",
        )
        group = result["groups"]["liked"]
        self.assertEqual(group["clips"], 2)
        self.assertEqual(
            group["controls"], {"instrumental": {"counts": {"false": 1}, "known": 1}}
        )
        self.assertEqual(result["conflicting_fields"], {A: ["styles"]})
        self.assertEqual(group["with_readback_styles"], 0)

    def test_sibling_versions_and_unlinked_titles(self):
        result = self.analyze(
            [
                {"clip_id": cid, "signal": "liked", "title": "Twin", "work_id": work}
                for cid, work in ((A, "work"), (B, "work"), (C, None))
            ]
        )
        group = result["groups"]["liked"]
        self.assertEqual(
            [group[field] for field in ("clips", "clips_with_work_id", "known_works")],
            [3, 2, 1],
        )
        self.analyze(
            [
                {
                    "clip_id": A,
                    "signal": "liked",
                    "id_bound_receipts": [{"output_ids": [B], "form_readback": {}}],
                }
            ],
            fails=True,
        )

    def test_invalid_evidence_rejected(self):
        row = {"clip_id": A, "signal": "heard"}
        for records in (
            [row, row],
            [{"clip_id": A}],
            [{"signal": "unplayed", "clip_id": A, "listening": {"style": ["jazz"]}}],
        ):
            self.analyze(records, fails=True)
        for receipt in (
            {"clip_id": A, "form_readback": {}},
            {"output_ids": [A], "form_readback": {"styleInfluencePercent": True}},
        ):
            self.analyze([row], [receipt], fails=True)
