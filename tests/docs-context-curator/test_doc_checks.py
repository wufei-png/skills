from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "skills/engineering/docs-context-curator/scripts/doc_checks.py"


class DocumentationChecksTest(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name).resolve()

    def write(self, path, text):
        destination = self.root / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(text, encoding="utf-8")
        return destination

    def run_check(self, command, *options, code=0):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), command, "--root", str(self.root), *options],
            capture_output=True,
            text=True,
        )
        self.assertEqual(code, result.returncode, result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return json.loads(result.stdout)

    def plan(self, entries):
        return str(self.write("moves.json", json.dumps(entries)))

    def snapshot(self):
        return {
            str(p.relative_to(self.root)): p.read_bytes()
            for p in self.root.rglob("*")
            if p.is_file() and not p.is_symlink()
        }

    def test_inventory_is_bounded_and_omits_bodies_and_excluded_history(self):
        self.write("docs/a.md", "# Current\nSECRET_BODY\n")
        self.write("docs/b.md", "# Other\n")
        self.write("docs/archive/old.md", "# Past\n")
        report = self.run_check(
            "inventory", "--path", "docs", "--exclude", "docs/archive", "--limit", "1"
        )
        self.assertEqual(2, report["total"])
        self.assertTrue(report["has_more"])
        self.assertEqual("Current", report["items"][0]["title"])
        self.assertNotIn("SECRET_BODY", json.dumps(report))
        second = self.run_check(
            "inventory",
            "--path",
            "docs",
            "--exclude",
            "docs/archive",
            "--limit",
            "1",
            "--offset",
            "1",
        )
        self.assertEqual("docs/b.md", second["items"][0]["path"])

    def test_git_selection_preserves_standard_ignores_and_untracked_files(self):
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        self.write(".gitignore", "docs/generated/\n")
        self.write("docs/tracked.md", "# Tracked\n")
        subprocess.run(
            ["git", "-C", str(self.root), "add", "docs/tracked.md"], check=True
        )
        self.write("docs/new.md", "# New\n")
        self.write("docs/generated/noise.md", "# Generated\n")
        report = self.run_check("inventory", "--path", "docs")
        self.assertEqual(
            {"docs/new.md", "docs/tracked.md"},
            {item["path"] for item in report["items"]},
        )
        included = self.run_check("inventory", "--path", "docs", "--include-ignored")
        self.assertEqual(3, included["total"])

    def test_git_file_scopes_are_literal_paths(self):
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        for scope, other in (
            ("docs/file[old].md", "docs/fileo.md"),
            ("docs/file?.md", "docs/filex.md"),
        ):
            with self.subTest(scope=scope):
                self.write(scope, "# Selected\n")
                self.write(other, "# Outside the selected scope\n")
                report = self.run_check("inventory", "--path", scope)
                self.assertEqual([scope], [item["path"] for item in report["items"]])
                self.assertEqual(1, report["coverage"]["files_read"])

    def test_reference_lookup_includes_code_tests_and_configuration_candidates(self):
        self.write("docs/old.md", "# Old\n")
        self.write("docs/index.md", "[Earlier](old.md)\n\n[unused]: old.md\n")
        self.write(
            "tests/test_snapshot.py", 'snapshot = Path("docs/old.md").read_text()\n'
        )
        self.write("config.json", '{"fixture": "docs/old.md"}\n')
        before = self.snapshot()
        report = self.run_check(
            "refs",
            "--target",
            "docs/old.md",
            "--path",
            "docs",
            "--path",
            "tests",
            "--path",
            "config.json",
        )
        records = {(item["path"], item["kind"]) for item in report["items"]}
        self.assertIn(("tests/test_snapshot.py", "literal-candidate"), records)
        self.assertIn(("config.json", "literal-candidate"), records)
        self.assertIn(("docs/index.md", "markdown"), records)
        self.assertEqual(
            {1, 3},
            {item["line"] for item in report["items"] if item["kind"] == "markdown"},
        )
        self.assertEqual(before, self.snapshot())

    def test_reference_locations_handle_unicode_spaces_and_directory_targets(self):
        self.write("docs/旧记录/file one.md", "# Old\n")
        self.write(
            "docs/index.md", "Intro\n[Old](%E6%97%A7%E8%AE%B0%E5%BD%95/file%20one.md)\n"
        )
        report = self.run_check(
            "refs", "--target", "docs/旧记录", "--path", "docs/index.md"
        )
        self.assertEqual(1, report["total"])
        self.assertEqual(2, report["items"][0]["line"])

    def test_html_base_resolves_relative_links_from_the_declared_base(self):
        self.write("media/frame.png", "synthetic image placeholder")
        self.write(
            "docs/review.html",
            '<base href="../media/"><img src="frame.png"><a href="missing.txt">Missing</a>',
        )
        report = self.run_check("links", "--path", "docs/review.html", code=1)
        self.assertEqual(["missing.txt"], [item["token"] for item in report["items"]])
        refs = self.run_check(
            "refs", "--target", "media/frame.png", "--path", "docs/review.html"
        )
        self.assertIn("html", {item["kind"] for item in refs["items"]})

    def test_external_base_does_not_create_local_false_positives(self):
        self.write(
            "docs/site.html",
            '<base href="https://example.invalid/docs/"><a href="remote.md">Remote</a>',
        )
        report = self.run_check("links", "--path", "docs/site.html")
        self.assertEqual([], report["items"])

    def test_unsupported_bases_leave_dependent_links_unresolved(self):
        missing_uri = (self.root / "docs/missing.png").as_uri()
        for base in (
            "/",
            "/docs/",
            "https://[broken.invalid",
            "{{site.baseurl}}/",
            "${SITE_ROOT}/",
            "<% base %>/",
        ):
            with self.subTest(base=base):
                html = f'<base href="{base}"><img src="frame.png">'
                self.write("docs/site.html", html)
                report = self.run_check("links", "--path", "docs/site.html")
                self.assertEqual([], report["items"])
                self.write("docs/site.html", html + f'<img src="{missing_uri}">')
                report = self.run_check("links", "--path", "docs/site.html", code=1)
                self.assertEqual(
                    [missing_uri], [item["token"] for item in report["items"]]
                )

    def test_markdown_definitions_images_parentheses_and_escaped_urls(self):
        self.write("docs/guide(v2).md", "# Guide\n")
        self.write("docs/file one.md", "# Spaces\n")
        self.write(
            "docs/index.md",
            '[Guide](guide(v2).md "Title")\n![Image](file%20one.md)\n[ref]: <file one.md> "Title"\n[Escaped](guide\\(v2\\).md)\n',
        )
        self.assertEqual(0, self.run_check("links", "--path", "docs/index.md")["total"])

    def test_malformed_external_links_do_not_interrupt_local_checks(self):
        self.write(
            "docs/index.md",
            "[External](https://[broken.invalid)\n[Local](missing.md)\n",
        )
        report = self.run_check("links", "--path", "docs/index.md", code=1)
        self.assertEqual(["missing.md"], [item["token"] for item in report["items"]])

    def test_malformed_local_uri_does_not_interrupt_following_links(self):
        self.write("docs/index.md", "[Bad](file://[broken)\n[Local](missing.md)\n")
        report = self.run_check("links", "--path", "docs/index.md", code=1)
        self.assertEqual(
            [(1, "unsafe-path"), (2, "missing-path")],
            [(item["line"], item["kind"]) for item in report["items"]],
        )

    def test_fenced_and_inline_examples_are_not_static_link_failures(self):
        self.write(
            "docs/index.md",
            '# Guide\n```markdown\n[Example](absent.md)\n```\n`[Other](absent-2.md)`\n~~~text\n<a href="absent-3.md">Example</a>\n~~~\n[Real](missing.md)\n',
        )
        report = self.run_check("links", "--path", "docs/index.md", code=1)
        self.assertEqual(["missing.md"], [item["token"] for item in report["items"]])
        self.assertEqual(9, report["items"][0]["line"])

    def test_markdown_checks_rendered_link_uses_outside_code_blocks(self):
        self.write("guide.md", "# Existing\n")
        missing = "guide.md#absent"
        broken = f"[Broken]({missing})"
        lines = [
            f"    {broken}",
            "",
            "- Example",
            "",
            "    ```markdown",
            "",
            f"    {broken}",
            "",
            "    ```",
            "",
            broken,
            "[By reference][chapter]",
            f"[`handler[0]`]({missing})",
            "[By reference with `handler[0]`][chapter]",
            "[chapter][]",
            "[chapter]",
            "",
            f"[chapter]: {missing}",
            "[unused]: guide.md#unused",
            "",
            f"Literal ]({missing})",
            rf"\[Escaped]({missing})",
            f"[Incomplete]({missing}",
        ]
        self.write("index.md", "\n".join(lines) + "\n")
        report = self.run_check("links", "--path", "index.md", code=1)
        self.assertEqual(
            [(line, missing, "missing-anchor") for line in range(11, 17)],
            [(item["line"], item["token"], item["kind"]) for item in report["items"]],
        )

    def test_indented_markdown_links_in_prose_and_list_items_are_checked(self):
        self.write("guide.md", "# Existing\n")
        self.write(
            "index.md",
            "Paragraph\n    [Continuation](guide.md#absent)\n\n"
            "- Item\n\n    [List prose](guide.md#absent)\n\n"
            "      [List code](guide.md#absent)\n\n"
            "> Quoted paragraph\n    [Lazy continuation](guide.md#absent)\n\n"
            "<em>Inline markup</em> starts a paragraph\n"
            "    [Continuation](guide.md#absent)\n",
        )
        report = self.run_check("links", "--path", "index.md", code=1)
        self.assertEqual(
            [(line, "missing-anchor") for line in (2, 6, 11, 14)],
            [(item["line"], item["kind"]) for item in report["items"]],
        )

    def test_markdown_resolves_multiline_definition_after_a_heading(self):
        self.write("guide.md", "# Existing\n")
        self.write(
            "index.md",
            "Heading\n=======\n"
            "[draft]:\n  guide.md#retired\n"
            '  "Title with [literal](guide.md#ghost)"\n'
            "\n<div>\n[HTML block text](guide.md#ghost)\n</div>\n"
            "\n[By reference][Draft]\n\n"
            "`Paragraph containing only code`\n[not-a-definition]: guide.md#ghost\n\n"
            "[Undefined reference][not-a-definition]\n\n"
            '<noscript>\n    <a href="guide.md#fallback">Fallback</a>\n</noscript>\n',
        )
        report = self.run_check("links", "--path", "index.md", code=1)
        self.assertEqual(
            [
                (11, "guide.md#retired", "missing-anchor"),
                (19, "guide.md#fallback", "missing-anchor"),
            ],
            [(item["line"], item["token"], item["kind"]) for item in report["items"]],
        )

    def test_commented_markdown_links_are_not_checked(self):
        for comment in (
            "<!-- [Old](retired.md) -->\n",
            "<!--\n[Old](retired.md)\n[old]: retired-reference.md\n-->\n",
            "<!-- Unmatched ` and [Old](retired.md) -->\n",
        ):
            with self.subTest(comment=comment):
                self.write("docs/index.md", comment + "[`Real`](missing.md)\n")
                report = self.run_check("links", "--path", "docs/index.md", code=1)
                self.assertEqual(
                    ["missing.md"], [item["token"] for item in report["items"]]
                )
                self.assertEqual(comment.count("\n") + 1, report["items"][0]["line"])

    def test_multiline_inline_code_is_not_checked(self):
        for example in (
            "`Wrapped\n[Example](absent.md)\ncode`\n",
            '``Wrapped `\n<a href="absent.md">Example</a>\n<!-- unfinished comment``\n',
            "``Wrapped ```\n[Example](absent.md)\ncode``\n",
        ):
            with self.subTest(example=example):
                self.write("docs/index.md", example + "[Real](missing.md)\n")
                report = self.run_check("links", "--path", "docs/index.md", code=1)
                self.assertEqual(
                    ["missing.md"], [item["token"] for item in report["items"]]
                )
                self.assertEqual(example.count("\n") + 1, report["items"][0]["line"])

    def test_unmatched_backticks_do_not_hide_links_in_later_paragraphs(self):
        for newline in ("\n", "\r\n"):
            with self.subTest(newline=newline):
                text = "Unmatched ` in this paragraph.\n\n[Real](missing.md)\n\nAnother unmatched ` here.\n"
                self.write("docs/index.md", text.replace("\n", newline))
                report = self.run_check("links", "--path", "docs/index.md", code=1)
                self.assertEqual(
                    ["missing.md"], [item["token"] for item in report["items"]]
                )
                self.assertEqual(3, report["items"][0]["line"])

    def test_links_resolve_same_page_and_cross_file_markdown_anchors(self):
        self.write("guides/中文说明.markdown", "## 中文章节\n")
        self.write(
            "docs/index.md",
            "# 本页标题\n\n"
            "[Same page](#本页标题)\n"
            "[Literal Chinese](../guides/中文说明.markdown#中文章节)\n"
            "[Encoded](../guides/中文说明.markdown#%E4%B8%AD%E6%96%87%E7%AB%A0%E8%8A%82)\n"
            "[ref]: ../guides/中文说明.markdown#中文章节\n",
        )
        report = self.run_check("links", "--path", "docs/index.md")
        self.assertEqual([], report["items"])

    def test_github_heading_slugs_follow_visible_text_and_duplicate_order(self):
        self.write(
            "guide.md",
            "# **Build, Test & Notes** ###\n"
            "# Topic\n"
            "# Topic-1\n"
            "# TOPIC\n"
            "# 调用 _guide_name_ `__init__`\n"
            "# [API](https://example.invalid) reference\n"
            "\nSetext &amp; _Guide_\n===============\n\n"
            "[Valid](#build-test--notes) [Valid](#topic) [Valid](#topic-1) [Valid](#topic-2)\n"
            "[Valid](#调用-guide_name-__init__) [Valid](#api-reference) [Valid](#setext--guide)\n"
            "[Invalid](#topic-3)\n",
        )
        report = self.run_check("links", "--path", "guide.md", code=1)
        self.assertEqual(
            [("#topic-3", "missing-anchor")],
            [(item["token"], item["kind"]) for item in report["items"]],
        )

    def test_links_report_confirmed_missing_anchors_and_missing_files(self):
        self.write(
            "docs/guide.md",
            "# 现行章节\n\n"
            "```markdown\n## 围栏示例\n```\n\n"
            "    ## Indented example\n\n"
            "<!--\n```\n## Comment example\n-->\n\n"
            "## Visible after comment\n",
        )
        self.write(
            "docs/index.md",
            "# Current\n\n"
            "[Stale](#retired-section)\n"
            "[Stale](guide.md#围栏示例)\n"
            "[Stale](guide.md#indented-example)\n"
            "[Stale](guide.md#comment-example)\n"
            "[Missing file](absent.md#chapter)\n"
            "[Valid](guide.md#visible-after-comment)\n",
        )
        report = self.run_check("links", "--path", "docs/index.md", code=1)
        self.assertEqual(
            [
                (3, "#retired-section", "missing-anchor"),
                (4, "guide.md#围栏示例", "missing-anchor"),
                (5, "guide.md#indented-example", "missing-anchor"),
                (6, "guide.md#comment-example", "missing-anchor"),
                (7, "absent.md#chapter", "missing-path"),
            ],
            [(item["line"], item["token"], item["kind"]) for item in report["items"]],
        )

    def test_links_check_html_ids_on_the_resolved_page(self):
        self.write(
            "docs/guide.htm",
            '<h1 id="Open">Guide</h1><section id="&#31456;&#33410;"></section>'
            '<!-- <div id="comment"></div> -->'
            '<textarea><span id="example"></span></textarea>',
        )
        self.write(
            "docs/index.html",
            '<h1 id="Home">Home</h1><a href="#Home">Same page</a>\n'
            '<a href="guide.htm#Open">Cross file</a>\n'
            '<a href="guide.htm#%E7%AB%A0%E8%8A%82">Chinese</a>\n'
            '<a href="guide.htm#open">Wrong case</a>\n'
            '<a href="guide.htm#comment">Wrong target</a>\n'
            '<a href="guide.htm#example">Wrong target</a>\n',
        )
        self.write(
            "docs/with-base.html",
            '<base href="guide.htm"><base href="ignored.html">\n'
            '<a href="#Open">Base document</a>\n<a href="#Missing">Missing</a>\n',
        )
        report = self.run_check("links", "--path", "docs", code=1)
        self.assertEqual(
            ["guide.htm#open", "guide.htm#comment", "guide.htm#example", "#Missing"],
            [item["token"] for item in report["items"]],
        )
        self.assertEqual({"missing-anchor"}, {item["kind"] for item in report["items"]})

    def test_links_check_files_in_html_templates_and_noscript(self):
        self.write("docs/guide.html", '<h1 id="Ready">Guide</h1>')
        self.write(
            "docs/index.html",
            '<h1 id="Home">Home</h1>\n'
            '<template data-name="card">\n'
            '<base href="../unused/">\n'
            '<template><img src="missing-image.png"></template>\n'
            '<a id="Deferred" href="#Deferred">Deferred</a>\n'
            '<a href="guide.html#Ready">Existing document</a>\n'
            "</template>\n"
            "<noscript>\n"
            '<a href="missing-fallback.html#start">Missing document</a>\n'
            '<a id="Fallback" href="#Fallback">Fallback</a>\n'
            "</noscript>\n"
            '<a href="#Home">Existing anchor</a>\n',
        )
        report = self.run_check("links", "--path", "docs/index.html", code=1)
        self.assertEqual(
            [
                (4, "missing-image.png", "missing-path"),
                (5, "#Deferred", "unverified-anchor"),
                (9, "missing-fallback.html#start", "missing-path"),
                (10, "#Fallback", "unverified-anchor"),
            ],
            [(item["line"], item["token"], item["kind"]) for item in report["items"]],
        )

    def test_links_mark_unresolved_local_anchors_without_failing(self):
        self.write("docs/other.mdx", "# MDX heading\n")
        self.write("docs/guide.md", "# Heading with {#custom}\n")
        self.write(
            "docs/page.html",
            '<h1 id="static">Static</h1><script src="script.js"></script>'
            '<template><p id="deferred">Template</p></template>',
        )
        self.write(
            "docs/index.md",
            "[MDX](other.mdx#heading)\n"
            "[Renderer extension](guide.md#custom)\n"
            "[Runtime ID](page.html#deferred)\n"
            "[Known HTML ID](page.html#static)\n"
            "[Website root](/reference/#chapter)\n"
            "[Template]({{path}}/guide.md#chapter)\n"
            "[Fragment directive](guide.md#:~:text=word)\n"
            "[Invalid encoding](guide.md#%FF)\n"
            "[Remote](https://example.invalid/page#chapter)\n"
            "[App](res://docs/guide.md#chapter)\n",
        )
        report = self.run_check("links", "--path", "docs/index.md")
        self.assertEqual(
            list(range(1, 4)) + list(range(5, 9)),
            [item["line"] for item in report["items"]],
        )
        self.assertEqual(
            {"unverified-anchor"}, {item["kind"] for item in report["items"]}
        )
        self.assertTrue(all(item["reason"] for item in report["items"]))

    def test_links_bound_anchor_reads_to_supported_non_excluded_targets(self):
        self.write("excluded/guide.md", "# Title\n")
        self.write("docs/large.md", "# Title\n\n" + "x" * 100)
        self.write(
            "index.md",
            "[Excluded](excluded/guide.md#title)\n[Over limit](docs/large.md#title)\n",
        )
        report = self.run_check(
            "links", "--path", "index.md", "--exclude", "excluded", "--max-bytes", "90"
        )
        self.assertEqual(
            [
                ("unverified-anchor", "anchor target is excluded"),
                ("unverified-anchor", "exceeds --max-bytes"),
            ],
            [(item["kind"], item["reason"]) for item in report["items"]],
        )

    def test_oversized_and_binary_sources_make_reference_scan_incomplete(self):
        self.write("docs/old.md", "# Old\n")
        self.write("sources/large.txt", "x" * 100)
        self.write("sources/binary.dat", "\0docs/old.md")
        report = self.run_check(
            "refs",
            "--target",
            "docs/old.md",
            "--path",
            "sources",
            "--max-bytes",
            "30",
            code=1,
        )
        self.assertEqual(0, report["total"])
        self.assertEqual(2, report["coverage"]["skipped"])

    def test_moves_use_supplied_destinations_and_do_not_write(self):
        self.write("docs/a/report.md", "# A\n")
        self.write("docs/b/report.md", "# B\n")
        plan = self.plan(
            [
                {"source": "docs/a/report.md", "target": "history/a/report.md"},
                {"source": "docs/b/report.md", "target": "history/b/report.md"},
            ]
        )
        before = self.snapshot()
        for _ in range(2):
            report = self.run_check("moves", "--plan", plan)
            self.assertEqual([], report["items"])
        self.assertEqual(before, self.snapshot())
        self.assertFalse((self.root / "history").exists())

    def test_moves_detect_same_name_collisions_and_case_collisions(self):
        self.write("docs/a.md", "# A\n")
        self.write("docs/b.md", "# B\n")
        for a, b in [
            ("history/report.md", "history/report.md"),
            ("history/Report.md", "history/report.md"),
        ]:
            plan = self.plan(
                [
                    {"source": "docs/a.md", "target": a},
                    {"source": "docs/b.md", "target": b},
                ]
            )
            report = self.run_check("moves", "--plan", plan, code=1)
            self.assertIn(
                "conflicting-moves", {item["kind"] for item in report["items"]}
            )

    def test_moves_detect_occupied_targets_and_parent_files(self):
        self.write("docs/a.md", "# A\n")
        self.write("history", "Existing file\n")
        plan = self.plan([{"source": "docs/a.md", "target": "history/a.md"}])
        report = self.run_check("moves", "--plan", plan, code=1)
        self.assertEqual("target-parent-is-file", report["items"][0]["kind"])
        plan = self.plan([{"source": "docs/a.md", "target": "history"}])
        report = self.run_check("moves", "--plan", plan, code=1)
        self.assertIn("occupied-target", {item["kind"] for item in report["items"]})

    def test_directory_moves_reject_overlap_and_source_target_chains(self):
        self.write("docs/bundle/evidence.json", "{}\n")
        self.write("docs/other.md", "# Other\n")
        plan = self.plan(
            [
                {"source": "docs/bundle", "target": "history/bundle"},
                {
                    "source": "docs/bundle/evidence.json",
                    "target": "history/snapshot.json",
                },
            ]
        )
        self.assertIn(
            "conflicting-moves",
            {
                item["kind"]
                for item in self.run_check("moves", "--plan", plan, code=1)["items"]
            },
        )
        plan = self.plan([{"source": "docs/bundle", "target": "docs/bundle/archive"}])
        self.assertIn(
            "overlapping-source-target",
            {
                item["kind"]
                for item in self.run_check("moves", "--plan", plan, code=1)["items"]
            },
        )

    def test_invalid_scope_plan_and_traversal_return_structured_errors(self):
        for value in ("../outside", "/outside", "C:/outside", "docs\\outside"):
            report = self.run_check("inventory", "--path", value, code=2)
            self.assertIn("error", report)
        plan = self.write(
            "moves.json", '[{"source": "../outside", "target": "history/outside"}]'
        )
        self.assertIn("error", self.run_check("moves", "--plan", str(plan), code=2))
        plan.write_text("not JSON", encoding="utf-8")
        self.assertIn("error", self.run_check("moves", "--plan", str(plan), code=2))
        plan.write_text('[{"source": 123, "target": "history/a"}]', encoding="utf-8")
        self.assertIn("error", self.run_check("moves", "--plan", str(plan), code=2))

    def test_symlinked_scopes_and_bundles_are_not_followed(self):
        self.write("docs/real.md", "# Real\n")
        try:
            (self.root / "linked").symlink_to(
                self.root / "docs", target_is_directory=True
            )
        except (OSError, NotImplementedError):
            self.skipTest("symlinks unavailable")
        report = self.run_check("inventory", "--path", "linked", code=2)
        self.assertIn("symlink", report["error"])
        plan = self.plan([{"source": "docs", "target": "linked/archive"}])
        self.assertIn("error", self.run_check("moves", "--plan", plan, code=2))
        (self.root / "docs/link.md").symlink_to(self.root / "docs/real.md")
        plan = self.plan([{"source": "docs", "target": "history/docs"}])
        self.assertIn(
            "source-bundle-contains-symlink",
            {
                item["kind"]
                for item in self.run_check("moves", "--plan", plan, code=1)["items"]
            },
        )


if __name__ == "__main__":
    unittest.main()
