from __future__ import annotations

import re
import subprocess
import unittest
from pathlib import Path

from skill_contract import (
    EXPECTED_SKILLS,
    SKILLS_ROOT,
    frontmatter,
    inspect_skill_tree,
)

ROOT = Path(__file__).resolve().parents[2]


def skill_directories() -> list[Path]:
    return sorted(path for path in SKILLS_ROOT.glob("*/*") if path.is_dir())


class SkillRepositoryContractTest(unittest.TestCase):
    def test_catalog_has_expected_skills(self) -> None:
        tree = inspect_skill_tree()
        self.assertEqual(EXPECTED_SKILLS, set(tree.names))
        self.assertEqual([], tree.errors)

    def test_both_catalogs_link_every_installable_skill(self) -> None:
        expected = {
            (path.name, (path / "SKILL.md").relative_to(ROOT).as_posix())
            for path in skill_directories()
        }
        for filename, heading in (
            ("README.md", "Catalog"),
            ("README_CN.md", "Skill 索引"),
        ):
            with self.subTest(filename=filename):
                text = (ROOT / filename).read_text(encoding="utf-8")
                _, marker, remainder = text.partition(f"\n## {heading}\n")
                self.assertTrue(marker, f"Missing catalog heading in {filename}")
                section = remainder.partition("\n## ")[0]
                entries = re.findall(
                    r"^- \[`([\w-]+)`\]\((?:\./)?(skills/[^)#\s]+/SKILL\.md)(?:#[^)]*)?\)",
                    section,
                    re.MULTILINE,
                )
                self.assertCountEqual(entries, expected)

    def test_entrypoint_descriptions_and_bundled_paths(self) -> None:
        for skill_dir in skill_directories():
            with self.subTest(skill=skill_dir.name):
                text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
                fields = frontmatter(text)
                self.assertEqual(skill_dir.name, fields.get("name"))
                description = fields.get("description")
                self.assertIsInstance(description, str)
                self.assertTrue(description)
                referenced_paths = re.findall(
                    r"`((?:\./)?(?:references|scripts)/[^`\s]+)`", text
                )
                referenced_paths.extend(
                    re.findall(
                        r"<skill-directory>/((?:references|scripts)/[^\s\\\"]+)",
                        text,
                    )
                )
                referenced_paths.extend(
                    re.findall(
                        r"\]\(((?:\./)?(?:references|scripts)/[^)#\s]+)(?:#[^)]*)?\)",
                        text,
                    )
                )
                for relative in referenced_paths:
                    relative = relative.removeprefix("./")
                    self.assertTrue(
                        (skill_dir / relative).is_file(),
                        f"missing {skill_dir / relative}",
                    )

    def test_reference_image_prompt_is_self_contained_and_attributed(self) -> None:
        skill_dir = SKILLS_ROOT / "creative/reference-image-prompt"
        references = skill_dir / "vendor/unimage/references"
        documents = (skill_dir / "SKILL.md", *sorted(references.glob("*.md")))
        for document in documents:
            for target in re.findall(
                r"\]\(([^)]+)\)", document.read_text(encoding="utf-8")
            ):
                if target.startswith(("https://", "http://", "#")):
                    continue
                path = (document.parent / target.split("#", 1)[0]).resolve()
                with self.subTest(document=document.name, target=target):
                    self.assertTrue(path.is_relative_to(skill_dir.resolve()), path)
                    self.assertTrue(path.is_file(), path)

        license_file = skill_dir / "vendor/unimage/LICENSE"
        license_bytes = license_file.read_bytes()
        self.assertIn(b"Copyright (c) 2026 huanmu-team", license_bytes)
        self.assertEqual(
            license_bytes, (ROOT / "LICENSES/unimage-MIT.txt").read_bytes()
        )

    def test_reference_image_prompt_archives_maintainer_documents(self) -> None:
        skill_dir = SKILLS_ROOT / "creative/reference-image-prompt"
        archive = ROOT / "docs/archive/reference-image-prompt"
        for name in ("RESEARCH.md", "UPSTREAM-SKILL.md", "VENDOR.md"):
            with self.subTest(name=name):
                self.assertTrue((archive / name).is_file())
                self.assertFalse(any(skill_dir.rglob(name)))

    def test_worktree_triage_includes_upstream_license(self) -> None:
        license_file = SKILLS_ROOT / "engineering/worktree-triage/LICENSE"
        license_bytes = license_file.read_bytes()
        self.assertIn(b"Copyright (c) 2026 PatrickJS", license_bytes)
        self.assertEqual(
            license_bytes, (ROOT / "LICENSES/auto-git-MIT.txt").read_bytes()
        )

    def test_adapted_skills_ship_the_recorded_upstream_notices(self) -> None:
        for skill, notices in (
            ("productivity/wait-what", ("mattpocock-skills-MIT.txt",)),
            ("engineering/prune-tests", ("sorrycc-skills-MIT.txt",)),
            ("engineering/improve-code-comments", ("vinta-ai-workflows-MIT.txt",)),
            (
                "engineering/create-github-pr",
                ("antfu-skills-MIT.txt", "mblode-agent-skills-MIT.txt"),
            ),
        ):
            with self.subTest(skill=skill):
                recorded = b"\n".join(
                    (ROOT / "LICENSES" / notice).read_bytes() for notice in notices
                )
                self.assertEqual(
                    (SKILLS_ROOT / skill / "LICENSE").read_bytes(),
                    recorded,
                )

    def test_runtime_skill_folders_exclude_test_artifacts(self) -> None:
        for skill_dir in skill_directories():
            tracked = (
                subprocess.check_output(
                    [
                        "git",
                        "ls-files",
                        "--cached",
                        "--others",
                        "--exclude-standard",
                        "-z",
                        str(skill_dir.relative_to(ROOT)),
                    ],
                    cwd=ROOT,
                )
                .decode()
                .split("\0")
            )
            for relative_text in filter(None, tracked):
                path = Path(relative_text)
                if not (ROOT / path).is_file():
                    continue
                self.assertNotIn("tests", path.parts, path)
                self.assertNotIn("__pycache__", path.parts, path)
                self.assertNotEqual(".pyc", path.suffix, path)
                self.assertNotIn(path.name, {".DS_Store", "dot_DS_Store"})
