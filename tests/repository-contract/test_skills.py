from __future__ import annotations

import json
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
VALID_PRIORITIES = {"P0", "P1", "P2", "P3"}


def normalize_guidance(text: str) -> str:
    return " ".join(text.replace("**", "").replace("P0-P", "P0–P").split())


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

    def test_catalogs_and_prompts_link_the_usage_guide(self) -> None:
        guide = ROOT / "docs/usage-guide.md"
        self.assertTrue(guide.is_file())
        for page in (
            ROOT / "README.md",
            ROOT / "README_CN.md",
            ROOT / "docs/prompts/README.md",
        ):
            with self.subTest(page=page):
                links = re.findall(r"\]\(([^)#]+usage-guide\.md)\)", page.read_text())
                self.assertIn(guide, [(page.parent / link).resolve() for link in links])

    def test_standard_prompt_review_combinations(self) -> None:
        # Limit this check to the standard recipes. A caller can request
        # multiple independent reviews with distinct scopes.
        review_paths = {
            "review-tests",
            "review-feedback",
            "follow-up-pr",
            "prune-tests",
            "review-agent",
            "tidy",
            "delegated-change-review",
            "consensus-change-review",
            "review-loop",
            "consensus-review-loop",
            "review-gated-implementation",
        }
        examples = [
            ("implement-and-verify", "日常功能实现", []),
            (
                "implement-and-verify",
                "复杂功能分阶段实施",
                ["review-gated-implementation"],
            ),
            ("implement-and-verify", "独立开源贡献", ["delegated-change-review"]),
            (
                "review-changes",
                "提交前检查测试与代码",
                ["review-tests", "delegated-change-review"],
            ),
            ("review-changes", "复核已有意见", ["review-feedback"]),
            ("pr-feedback", "处理全部意见并保留线程状态", ["review-feedback"]),
            ("pr-feedback", "首次检查并修复", ["review-feedback"]),
            ("pr-feedback", "接着查新增意见", ["follow-up-pr"]),
            ("pr-feedback", "继续跟进并处理拒绝项", ["follow-up-pr"]),
            ("pr-feedback", "只处理上面给出的意见", ["review-feedback"]),
        ]
        for filename, heading, expected in examples:
            with self.subTest(template=filename, heading=heading):
                page = (ROOT / "docs/prompts" / f"{filename}.md").read_text()
                section = page.partition(f"\n## {heading}\n")[2].partition("\n## ")[0]
                blocks = re.findall(r"```text\n(.*?)\n```", section, re.DOTALL)
                self.assertEqual(len(blocks), 1)
                names = re.findall(r"\$([\w-]+)", blocks[0])
                self.assertEqual([n for n in names if n in review_paths], expected)

    def test_direct_reviewers_share_the_same_brief(self) -> None:
        briefs = {}
        for name in (
            "delegated-change-review",
            "consensus-change-review",
            "consensus-review-loop",
        ):
            text = (SKILLS_ROOT / "engineering" / name / "SKILL.md").read_text()
            with self.subTest(skill=name):
                brief = next(
                    (line.strip() for line in text.splitlines() if "`$tidy`" in line),
                    "",
                )
                self.assertIn("`$review-agent`", brief)
                self.assertIn("checklists", brief)
                self.assertIn("risks", brief.lower())
                briefs[name] = normalize_guidance(brief)
        self.assertEqual(len(set(briefs.values())), 1, briefs)

    def test_entrypoint_descriptions_and_bundled_paths(self) -> None:
        for skill_dir in skill_directories():
            with self.subTest(skill=skill_dir.name):
                text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
                fields = frontmatter(text)
                self.assertEqual(skill_dir.name, fields.get("name"))
                description = fields.get("description")
                self.assertIsInstance(description, str)
                self.assertTrue(description)
                self.assertLessEqual(
                    len(re.findall(r"[A-Za-z0-9_$-]+", description)),
                    40,
                    "Keep always-loaded descriptions concise",
                )
                self.assertIs(True, fields.get("disable-model-invocation"))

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

    def test_cleanup_skills_keep_scope_and_disclosure_boundaries(self) -> None:
        required_by_skill = {
            "engineering/improve-code-comments": (
                "do not treat every pre-existing dirty file as authorized scope",
                "Preserve copyright and license notices",
                "Do not use word blacklists, comment counts, or density targets",
                "Leave the comment in place until that knowledge has a durable home",
            ),
            "productivity/sanitize-artifacts": (
                "Do not treat every dirty or recently viewed file as authorized scope",
                "Remove production residue from visible content and, when applicable, "
                "hidden content.",
                "required disclosures",
                "available tools could not inspect",
                "Do not claim an exhaustive security or privacy scan.",
            ),
        }
        for relative, required_phrases in required_by_skill.items():
            text = (SKILLS_ROOT / relative / "SKILL.md").read_text(encoding="utf-8")
            with self.subTest(skill=relative):
                for phrase in required_phrases:
                    self.assertIn(phrase, text)

    def test_workflow_owners_keep_their_contracts(self) -> None:
        groups = {
            (
                "productivity/grilling",
                "productivity/consensus-gated-grilling",
            ): (
                "in dependency order",
                "only about genuine tradeoffs",
                "answers do not depend on one another",
                "Respect any per-turn limit",
                "Wait for answers",
                "Recommend one when established priorities support it",
                "let the user choose",
                "summarize the design",
                "ask only for approvals the user hasn't already given",
            ),
            ("engineering/implement-in-stages",): (
                "Respect any stage limit the user sets.",
                "independently checkable result",
                "verify the stage contract rather than implementation details",
                "in the current tree",
                "revise only unfinished stages",
                "Never stage or commit unrelated pre-existing changes.",
            ),
            ("engineering/review-loop", "engineering/consensus-review-loop"): (
                "only if a P0–P2 finding was accepted and rounds remain",
                "only if it prevents that follow-up review",
                "fixes still awaiting review",
            ),
        }
        for group, required_phrases in groups.items():
            texts = [
                normalize_guidance((SKILLS_ROOT / relative / "SKILL.md").read_text())
                for relative in group
            ]
            for phrase in required_phrases:
                with self.subTest(group=group, phrase=phrase):
                    for text in texts:
                        self.assertIn(phrase, text)

    def test_consensus_variants_keep_their_bounded_protocol(self) -> None:
        paths = (
            SKILLS_ROOT / "productivity/consensus-gated-grilling/SKILL.md",
            SKILLS_ROOT / "engineering/consensus-change-review/SKILL.md",
            SKILLS_ROOT / "engineering/consensus-review-loop/SKILL.md",
        )
        required_phrases = (
            "at most two exchange rounds",
            "fresh, read-only tie-breaker",
            "ask the user to adjudicate",
        )
        for path in paths:
            text = path.read_text(encoding="utf-8")
            with self.subTest(skill=path.parent.name):
                for phrase in required_phrases:
                    self.assertIn(phrase, text)

    def test_consensus_variants_preserve_base_contracts(self) -> None:
        required_by_skill = {
            "productivity/consensus-gated-grilling": (
                "available context or tools",
                "with the conversation context",
                "or the positive number the user requested",
                "distinct, non-leading perspectives",
                "Never silently self-review or reduce their number.",
            ),
            "engineering/consensus-change-review": (
                "without rushing a healthy reviewer",
                "Record rejected findings with the reason.",
                "through the implementation owner when one exists, or fix them yourself",
                "If none are accepted and none are disputed, skip to the summary.",
            ),
            "engineering/consensus-review-loop": (
                "relevant code, tests, and call sites",
                "without rushing a healthy reviewer",
                "Record rejected findings with the reason.",
                "through the implementation owner when one exists, or fix them yourself",
            ),
        }
        for relative, required_phrases in required_by_skill.items():
            text = (SKILLS_ROOT / relative / "SKILL.md").read_text(encoding="utf-8")
            with self.subTest(skill=relative):
                for phrase in required_phrases:
                    self.assertIn(phrase, text)

    def test_suno_explorer_declares_create_companion(self) -> None:
        explorer = (SKILLS_ROOT / "creative/suno-music-explorer/SKILL.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("`$suno-create`", explorer)
        self.assertIn("Requires suno-create.", explorer)
        self.assertIn("hand off directly to `$suno-create` and stop", explorer)

    def test_workflows_and_install_examples_include_required_companions(self) -> None:
        companions = {
            "address-pr-feedback": {"review-feedback", "karpathy-guidelines"},
            "discover-upstream-contributions": {"grounded-contributions"},
            "review-gated-grilling": {"grilling"},
            "review-loop": {"delegated-change-review"},
            "review-gated-implementation": {
                "implement-in-stages",
                "delegated-change-review",
            },
            "suno-music-explorer": {"suno-create"},
        }
        for name, required in companions.items():
            with self.subTest(skill=name):
                (entry,) = SKILLS_ROOT.glob(f"*/{name}/SKILL.md")
                body = entry.read_text().split("---", 2)[2]
                self.assertLessEqual(required, set(re.findall(r"\$([\w-]+)", body)))
        for readme in ("README.md", "README_CN.md"):
            text = (ROOT / readme).read_text(encoding="utf-8")
            commands = [
                set(re.findall(r"--skill\s+([\w-]+)", line))
                for block in text.split("```")[1::2]
                for line in block.replace("\\\n", " ").splitlines()
                if " add wufei-png/skills " in line
            ]
            for name, required in companions.items():
                with self.subTest(readme=readme, skill=name):
                    self.assertIn({name, *required}, commands)

    def test_manual_evaluation_cases_reference_real_fixtures(self) -> None:
        manifests = sorted(ROOT.glob("tests/**/cases.json"))
        self.assertTrue(manifests)
        for manifest_path in manifests:
            with self.subTest(manifest=manifest_path):
                root = manifest_path.parent
                manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
                skill = manifest.get("skill")
                self.assertIn(skill, EXPECTED_SKILLS)
                self.assertEqual(root.name, skill)

                execution = manifest.get("execution")
                self.assertIsInstance(execution, dict)
                self.assertEqual({"isolation", "context", "evaluation"}, set(execution))
                for value in execution.values():
                    self.assertIsInstance(value, str)
                    self.assertTrue(value.strip())

                cases = manifest.get("cases")
                self.assertIsInstance(cases, list)
                self.assertTrue(cases)
                case_ids: set[str] = set()
                for case in cases:
                    self.assertIsInstance(case, dict)
                    case_id = case.get("id")
                    self.assertIsInstance(case_id, str)
                    self.assertTrue(case_id.strip())
                    self.assertNotIn(case_id, case_ids)
                    case_ids.add(case_id)

                    prompt = case.get("prompt")
                    self.assertIsInstance(prompt, str)
                    self.assertTrue(prompt.strip())
                    fixture = case.get("fixture")
                    self.assertIsInstance(fixture, str)
                    fixture_path = root / fixture
                    fixture_root = (root / "fixtures").resolve()
                    resolved_fixture = fixture_path.resolve()
                    self.assertTrue(
                        resolved_fixture.is_relative_to(fixture_root),
                        f"fixture escapes {fixture_root}: {fixture_path}",
                    )
                    self.assertTrue(resolved_fixture.is_dir(), resolved_fixture)
                    for child in resolved_fixture.rglob("*"):
                        if child.is_symlink():
                            self.assertTrue(
                                child.resolve().is_relative_to(resolved_fixture),
                                f"fixture symlink escapes its case: {child}",
                            )

                    expectations = case.get("expectations")
                    self.assertIsInstance(expectations, dict)
                    required = expectations.get("required")
                    forbidden = expectations.get("forbidden")
                    self.assertIsInstance(required, list)
                    self.assertIsInstance(forbidden, list)
                    for forbidden_item in forbidden:
                        self.assertIsInstance(forbidden_item, str)
                        self.assertTrue(forbidden_item.strip())
                    for required_item in required:
                        self.assertIsInstance(required_item, dict)
                        criterion = required_item.get("issue") or required_item.get(
                            "criterion"
                        )
                        self.assertIsInstance(criterion, str)
                        self.assertTrue(criterion.strip())
                        anchor = required_item.get("anchor")
                        self.assertIsInstance(anchor, str)
                        self.assertTrue(anchor.strip())
                        priorities = required_item.get("priorities")
                        self.assertIsInstance(priorities, list)
                        self.assertTrue(
                            set(priorities).issubset(VALID_PRIORITIES),
                            required_item,
                        )


if __name__ == "__main__":
    unittest.main()
