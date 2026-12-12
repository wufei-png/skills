import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = (
    Path(__file__).resolve().parents[2]
    / "skills/creative/suno-archive-organizer/scripts/archive.py"
)
A, B = "11111111-1111-4111-8111-111111111111", "22222222-2222-4222-8222-222222222222"


class ArchiveTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.src = self.root / "staged"
        self.out = self.root / "archive"
        self.src.mkdir()

    def invoke(self, *args, fails=False):
        run = subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(run.returncode, 2 if fails else 0, run.stderr)
        return run.stderr if fails else json.loads(run.stdout)

    def stage(self, folder, cid, **extra):
        path = self.src / folder
        path.mkdir(parents=True)
        raw = {
            "id": cid,
            "title": "../Test",
            "album": "Set",
            "metadata": {"prompt": "line", "tags": "trio"},
            "audio_url": "PRIVATE",
            "is_liked": True,
            **extra,
        }
        (path / "metadata.json").write_text(json.dumps(raw))
        (path / "audio.mp3").write_bytes(b"demo")
        return path

    def test_preview_then_create_shared_objects_and_verify(self):
        a = self.stage("clip1", A, created_at="2026-05-02", release_candidate=True)
        self.stage("clip2", B, title="../TEST", created_at="2026-05-01")
        (a / "cover.png").write_bytes(b"cover")
        (a / "lyrics.txt").write_bytes(b"edited")
        plan = self.invoke(self.src)
        self.assertEqual(
            (
                plan["groups"],
                plan["clips"],
                plan["unique_assets"],
                plan["duplicate_audio"],
            ),
            (1, 2, 4, 1),
        )
        self.assertFalse(self.out.exists())
        self.invoke(self.src, "--write", self.out)
        index = (self.out / "manifest.json").read_text()
        self.assertNotIn("PRIVATE", index)
        data = json.loads(index)
        self.assertEqual(data["groups"][0]["variants"], [B, A])
        self.assertEqual(data["release_candidates"], [A])
        self.assertEqual(
            (self.out / "objects" / data["clips"][A]["assets"]["lyrics"]).read_bytes(),
            b"edited",
        )
        self.assertEqual(self.invoke(self.out, "--verify")["clips"], 2)
        self.invoke(self.src, "--write", self.out, fails=True)
        (self.out / "objects" / data["clips"][A]["assets"]["audio"]).write_bytes(
            b"changed"
        )
        self.assertIn("checksum", self.invoke(self.out, "--verify", fails=True))
        self.assertEqual((a / "audio.mp3").read_bytes(), b"demo")

    def test_refuses_ambiguous_inputs_and_nested_destination(self):
        a = self.stage("clip", A)
        self.invoke(self.src, "--write", self.src / "out", fails=True)
        self.assertFalse((self.src / "out").exists())
        extra = a / "alt.wav"
        extra.write_bytes(b"alt")
        self.invoke(self.src, "--write", self.out, fails=True)
        extra.unlink()
        (a / "cover.png").symlink_to(a / "audio.mp3")
        self.invoke(self.src, "--write", self.out, fails=True)
        (a / "cover.png").unlink()
        self.stage("other", A)
        self.assertIn(
            "Duplicate", self.invoke(self.src, "--write", self.out, fails=True)
        )
        self.assertFalse(self.out.exists())

    def test_legacy_edits_need_an_exact_original(self):
        folder = self.stage("Liked/album/clip", A)
        (folder.parent / "front.png").write_bytes(b"front")
        info = folder / "metadata.json"
        old = hashlib.sha256(b"original").hexdigest()
        info.write_text(
            json.dumps(
                {
                    "schema_version": "suno-archive.v1",
                    "classification": {"album_name": "Set"},
                    "suno_raw": json.loads(info.read_text()),
                    "audio": {"sha256": old},
                    "source": {"song_id": A},
                }
            )
        )
        self.invoke(self.src, "--legacy", fails=True)
        originals = self.src / "originals-full"
        originals.mkdir()
        (originals / "another-name.mp3").write_bytes(b"original")
        index = self.src / "manifest.json"
        index.write_text(json.dumps({"songs": []}))
        self.invoke(self.src, "--legacy", fails=True)
        index.write_text(json.dumps({"songs": [{"id": A, "sha256": old}]}))
        result = self.invoke(self.src, "--legacy", "--write", self.out)
        self.assertEqual(result["alternate_originals"], 1)
        self.assertEqual(result["shared_artwork"], 1)
        shared = json.loads((self.out / "manifest.json").read_text())["shared_artwork"]
        self.assertEqual(
            (self.out / "objects" / shared["Liked/album/front.png"]).read_bytes(),
            b"front",
        )
        self.assertEqual(
            (self.out / "objects" / (old + ".mp3")).read_bytes(), b"original"
        )
        (self.out / "manifest.json").write_text("{}")
        self.assertIn(
            "Manifest checksum", self.invoke(self.out, "--verify", fails=True)
        )
