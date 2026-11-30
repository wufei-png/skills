#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Read-only, scoped documentation inventory and migration checks. No semantic verdicts."""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
from bisect import bisect_right
from html import unescape
from html.entities import html5
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath
from string import punctuation
from unicodedata import category
from urllib.parse import unquote, urljoin, urlsplit
from urllib.request import url2pathname

MARKDOWN_SUFFIXES = {".md", ".markdown"}
HTML_SUFFIXES = {".html", ".htm"}
LINK_SUFFIXES = MARKDOWN_SUFFIXES | HTML_SUFFIXES
DOC_SUFFIXES = LINK_SUFFIXES | {".rst", ".adoc", ".txt"}
TEMPLATE_MARKERS = ("{{", "${", "<%")
LIMITATIONS = [
    "Caller-supplied scopes and exclusions; Git ignores do not include .rgignore.",
    "Static Markdown/HTML paths and literal candidates only; no website-root, template, or native-format resolver.",
    "Local fragments use supported Markdown headings and static HTML IDs. No remote URL, semantic, clean-checkout, or agent-reading validation.",
]
CODE_SPAN = r"(?<!`)(`+)(?!`)((?:(?!\r?\n[ \t]*\r?\n).)*?)(?<!`)\1(?!`)"
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
QUOTE_PREFIX = re.compile(r"^ {0,3}> ?")
LIST_PREFIX = re.compile(r"^( {0,3})([-+*]|\d{1,9}[.)])(?:([ ]+)|$)")
THEMATIC_BREAK = re.compile(r"^ {0,3}(?:(?:- *){3,}|(?:\* *){3,}|(?:_ *){3,})$")
ATX_HEADING = re.compile(r"^ {0,3}#{1,6}(?=[ \t]|$)(.*)")
SETEXT_UNDERLINE = re.compile(r"^ {0,3}(?:=+|-+)[ \t]*$")
MARKDOWN_CONTAINER = re.compile(
    r"^ {0,3}(?:>[ \t]*|(?:[-+*]|\d{1,9}[.)])(?:[ \t]+|$))+"
)
PARAGRAPH_END = re.compile(
    r"^(?: {4}| {0,3}\t| {0,3}(?:\[[^\]]+\]:|(?:[-*_][ \t]*){3,}$))"
)
HTML_BLOCK_START = re.compile(r"^ {0,3}</?([A-Za-z][A-Za-z0-9-]*)(?=[ \t/>]|$)")
HTML_BLOCK_TAGS = set(
    """address article aside base basefont blockquote body caption center col
    colgroup dd details dialog dir div dl dt fieldset figcaption figure footer
    form frame frameset h1 h2 h3 h4 h5 h6 head header hr html iframe legend
    li link main menu menuitem nav noframes ol optgroup option p param section
    source summary table tbody td tfoot th thead title tr track ul""".split()
)
RAW_HTML_TAGS = {"pre", "script", "style", "textarea"}
RAW_HTML_BLOCK = re.compile(
    r"^ {0,3}<(pre|script|style|textarea)(?=[ \t>]).*?(?:</\1[ \t]*>[^\r\n]*|\Z)",
    re.IGNORECASE | re.MULTILINE | re.DOTALL,
)
SIMPLE_INLINE_LINK = re.compile(r"(?<!!)\[([^\[\]]+)\]\((?:<[^<>]*>|[^()\s]*)\)")
UNDERSCORE_EMPHASIS = re.compile(r"(?<!\w)(_{1,3})(?![_\s])(.+?)(?<![_\s])\1(?!\w)")
UNSUPPORTED_HEADING = re.compile(r"\{#|:[\w+-]+:|\[|`|<[!/?A-Za-z]|\\")
HTML_ENTITY = re.compile(
    r"&(?:#[0-9]{1,7}|#[xX][0-9A-Fa-f]{1,6}|[A-Za-z][A-Za-z0-9]{1,31});"
)
PARAGRAPH_BREAK = re.compile(r"\n[ \t]*\n")
LINK_LABEL = re.compile(r"\[((?:\\.|[^\[\]\\\n])*)\]")
LINK_DEFINITION = re.compile(r"^ {0,3}" + LINK_LABEL.pattern + ":")
LINK_TITLE = r"""(?:"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|\((?:\\.|[^()\\])*\))"""
INLINE_LINK_END = re.compile(rf"(?:\s+{LINK_TITLE})?\s*\)")
DEFINITION_END = re.compile(rf"(?:[ \t]+{LINK_TITLE})?[ \t]*$")
DEFINITION_TITLE = re.compile(rf"[ \t]*{LINK_TITLE}[ \t]*")
BRACKET_EVENT = re.compile(r"\\.|\n[ \t]*\n|[\[\]]")
HTML_TAG = re.compile(
    r"""</?[A-Za-z][A-Za-z0-9-]*(?=[\s/>])(?:[^>"']|"[^"]*"|'[^']*')*>"""
)


class InputError(ValueError):
    pass


def relative_path(value: str, *, allow_root: bool = False) -> Path:
    if not isinstance(value, str) or not value or "\\" in value or "\0" in value:
        raise InputError(f"invalid relative path: {value!r}")
    parts = PurePosixPath(value)
    if parts.is_absolute() or ".." in parts.parts or re.match(r"^[A-Za-z]:", value):
        raise InputError(f"path must stay within the project: {value!r}")
    if not parts.parts and not allow_root:
        raise InputError("a file or subtree path is required")
    return Path(*parts.parts)


def checked_path(root: Path, value: str, *, allow_root: bool = False) -> Path:
    rel = relative_path(value, allow_root=allow_root)
    path = root / rel
    cursor = root
    for part in rel.parts:
        cursor /= part
        if cursor.is_symlink():
            raise InputError(f"symlink requires project-specific handling: {value}")
    if not path.resolve().is_relative_to(root):
        raise InputError(f"path escapes project: {value}")
    return path


def within(path: str, prefix: str) -> bool:
    return prefix == "." or path == prefix or path.startswith(prefix.rstrip("/") + "/")


def bounded_text(path: Path, max_bytes: int) -> tuple[str | None, str | None]:
    try:
        if path.stat().st_size > max_bytes:
            return None, "exceeds --max-bytes"
        with path.open("rb") as stream:
            raw = stream.read(max_bytes + 1)
        if len(raw) > max_bytes:
            return None, "exceeds --max-bytes"
        if b"\0" in raw:
            return None, "binary content"
        return raw.decode("utf-8"), None
    except (OSError, UnicodeError) as exc:
        return None, f"unreadable UTF-8: {type(exc).__name__}"


class Scan:
    def __init__(self, args: argparse.Namespace):
        self.root = Path(args.root).expanduser().resolve()
        if not self.root.is_dir():
            raise InputError("--root must be an existing project directory")
        self.args = args
        self.skipped: dict[str, str] = {}
        self.read_count = 0
        self.selection = "explicit-move-plan"
        self.files: list[Path] = []
        self.excludes: list[str] = []

    def skip(self, path: str, reason: str) -> None:
        self.skipped[path] = reason

    def select(self) -> list[Path]:
        scopes = []
        for value in self.args.path:
            path = checked_path(self.root, value, allow_root=True)
            if not path.exists():
                raise InputError(f"scope does not exist: {value}")
            scopes.append(path.relative_to(self.root).as_posix())
        self.excludes = [relative_path(v).as_posix() for v in self.args.exclude]
        candidates: set[str] = set()
        git_files = None
        if not self.args.include_ignored:
            try:
                result = subprocess.run(
                    [
                        "git",
                        "--literal-pathspecs",
                        "-C",
                        str(self.root),
                        "ls-files",
                        "-z",
                        "--cached",
                        "--others",
                        "--exclude-standard",
                        "--",
                        *scopes,
                    ],
                    capture_output=True,
                    check=False,
                )
                if result.returncode == 0:
                    git_files = result.stdout.decode("utf-8").split("\0")
            except (OSError, UnicodeError):
                pass
        if git_files is not None:
            self.selection = "git-tracked-and-untracked-nonignored"
            candidates.update(filter(None, git_files))
        else:
            self.selection = "scoped-filesystem"
            for scope in scopes:
                start = self.root / scope
                if start.is_file():
                    candidates.add(scope)
                    continue
                for current, dirs, files in os.walk(
                    start,
                    followlinks=False,
                    onerror=lambda e: self.skip(
                        str(e.filename), "unreadable directory"
                    ),
                ):
                    base = Path(current)
                    kept = []
                    for name in dirs:
                        path = base / name
                        rel = path.relative_to(self.root).as_posix()
                        if name == ".git" or any(
                            within(rel, item) for item in self.excludes
                        ):
                            continue
                        if path.is_symlink():
                            self.skip(rel, "symlink")
                        else:
                            kept.append(name)
                    dirs[:] = kept
                    candidates.update(
                        (base / name).relative_to(self.root).as_posix()
                        for name in files
                    )
        for rel in sorted(candidates):
            if ".git" in PurePosixPath(rel).parts or any(
                within(rel, item) for item in self.excludes
            ):
                continue
            try:
                path = checked_path(self.root, rel)
                if path.is_file():
                    self.files.append(path)
                else:
                    self.skip(rel, "missing or non-regular file")
            except (InputError, OSError) as exc:
                self.skip(rel, str(exc))
        return self.files

    def read(self, path: Path) -> str | None:
        text, error = bounded_text(path, self.args.max_bytes)
        if error is None:
            self.read_count += 1
        else:
            self.skip(path.relative_to(self.root).as_posix(), error)
        return text

    def report(self, items: list[dict], *, failed: bool = False) -> int:
        offset, limit = self.args.offset, self.args.limit
        payload = {
            "command": self.args.command,
            "items": items[offset : offset + limit],
            "total": len(items),
            "offset": offset,
            "has_more": offset + limit < len(items),
            "coverage": {
                "selection": self.selection,
                "files_selected": len(self.files),
                "files_read": self.read_count,
                "skipped": len(self.skipped),
                "skipped_examples": [
                    {"path": p, "reason": r}
                    for p, r in sorted(self.skipped.items())[:5]
                ],
                "limitations": LIMITATIONS,
            },
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 1 if failed or self.skipped else 0


def continue_markdown_containers(
    line: str, containers: list[int | None]
) -> tuple[str, int]:
    for depth, indent in enumerate(containers):
        if indent is None:
            quote = QUOTE_PREFIX.match(line)
            if not quote:
                return line, depth
            line = line[quote.end() :]
        else:
            if line.strip() and not line.startswith(" " * indent):
                return line, depth
            line = line[indent:]
    return line, len(containers)


def html_block_tag(line: str, *, paragraph: bool) -> str | None:
    opening = HTML_BLOCK_START.match(line)
    if opening:
        tag = opening[1].lower()
        if (
            tag in HTML_BLOCK_TAGS
            or tag in RAW_HTML_TAGS
            or (not paragraph and HTML_TAG.fullmatch(line.strip()))
        ):
            return tag
    return None


def markdown_blocks(text: str, *, strip_containers: bool = False) -> str:
    """Keep text blocks in source line order, replacing code blocks with blank lines."""
    lines = []
    # A blockquote requires its marker. A list item requires its content indent.
    containers: list[int | None] = []
    fence = ""
    comment = False
    paragraph = False
    html_block = None
    for original in text.splitlines(keepends=True):
        newline = "\n" if original.endswith(("\n", "\r")) else ""
        line = original.rstrip("\r\n").expandtabs(4)
        content, depth = continue_markdown_containers(line, containers)
        if depth < len(containers):
            del containers[depth:]
            fence, comment, html_block = "", False, None
        if not content.strip() and html_block not in RAW_HTML_TAGS:
            html_block = None

        if not fence and not comment and html_block is None:
            while not (
                THEMATIC_BREAK.fullmatch(content)
                or (paragraph and SETEXT_UNDERLINE.fullmatch(content))
            ):
                if quote := QUOTE_PREFIX.match(content):
                    containers.append(None)
                    content = content[quote.end() :]
                elif marker := LIST_PREFIX.match(content):
                    padding = len(marker[3] or "")
                    indent = marker.end(2) + (padding if 1 <= padding <= 4 else 1)
                    containers.append(indent)
                    content = content[indent:]
                else:
                    break
                paragraph = False

        match = FENCE.match(content)
        if fence:
            if (
                match
                and match[1][0] == fence[0]
                and len(match[1]) >= len(fence)
                and not match[2].strip()
            ):
                fence = ""
            lines.append(newline)
            continue
        visible_line = content + newline if strip_containers else original
        if not comment:
            html_block = html_block or html_block_tag(content, paragraph=paragraph)
            if html_block:
                if html_block in RAW_HTML_TAGS and re.search(
                    rf"</{html_block}[ \t]*>", content, flags=re.IGNORECASE
                ):
                    html_block = None
                paragraph = False
                lines.append(visible_line)
                continue
        if comment or re.match(r"^ {0,3}<!--", content):
            comment = "-->" not in content
            paragraph = False
        elif match and (match[1][0] == "~" or "`" not in match[2]):
            fence = match[1]
            paragraph = False
            lines.append(newline)
            continue
        elif content.startswith("    ") and not paragraph:
            lines.append(newline)
            continue
        else:
            paragraph = bool(content.strip()) and not (
                ATX_HEADING.match(content)
                or THEMATIC_BREAK.fullmatch(content)
                or (paragraph and SETEXT_UNDERLINE.fullmatch(content))
            )
        lines.append(visible_line)
    return "".join(lines)


def mask_inline(text: str, *, keep_code_spans: bool = False) -> str:
    def mask(match: re.Match[str]) -> str:
        if not keep_code_spans:
            return re.sub(r"[^\r\n]", " ", match[0])
        if match[1] is not None:
            return match[0]
        start_of_line = match.string.rfind("\n", 0, match.start()) + 1
        newlines = "\n" * match[0].count("\n")
        if not match.string[start_of_line : match.start()].strip():
            return newlines + "<!---->"
        return newlines

    return re.sub(r"<!--.*?(?:-->|\Z)|" + CODE_SPAN, mask, text, flags=re.DOTALL)


def prose(text: str, *, keep_code_spans: bool = False) -> str:
    return mask_inline(markdown_blocks(text), keep_code_spans=keep_code_spans)


def decode_character_references(text: str) -> str:
    return HTML_ENTITY.sub(
        lambda match: (
            unescape(match[0])
            if match[0][1] == "#"
            else html5.get(match[0][1:], match[0])
        ),
        text,
    )


def destination(text: str, start: int) -> tuple[str, int] | None:
    index = start
    while index < len(text) and text[index].isspace():
        index += 1
    angled = text[index : index + 1] == "<"
    if angled:
        index += 1
    token = []
    depth = 0
    while index < len(text):
        char = text[index]
        if char == "\\" and index + 1 < len(text) and text[index + 1] in punctuation:
            index += 1
            token.append(text[index])
        elif angled:
            if char == ">":
                return decode_character_references("".join(token)), index + 1
            if char in "<\n\r":
                return None
            token.append(char)
        elif char == ")":
            if not depth:
                break
            depth -= 1
            token.append(char)
        elif char == "(":
            depth += 1
            token.append(char)
        elif char.isspace():
            break
        else:
            token.append(char)
        index += 1
    if angled or depth:
        return None
    return decode_character_references("".join(token)), index


def label_key(label: str) -> str:
    return " ".join(label.split()).casefold()


def markdown_target(
    text: str, visible: str, end: int, label: str, definitions: dict[str, str]
) -> tuple[str, int] | None:
    if visible.startswith("(", end):
        parsed = destination(text, end + 1)
        if parsed is not None:
            token, position = parsed
            closing = INLINE_LINK_END.match(text, position)
            if closing and not PARAGRAPH_BREAK.search(text, end + 1, closing.end()):
                return token, closing.end()
    reference = LINK_LABEL.match(visible, end)
    if reference:
        label = text[reference.start(1) : reference.end(1)] or label
        end = reference.end()
    token = definitions.get(label_key(label))
    return (token, end) if token is not None else None


def reference_definition(
    lines: list[str], index: int, match: re.Match[str]
) -> tuple[str, str, int] | None:
    start = match.end()
    key = label_key(lines[index][match.start(1) : match.end(1)])
    if not key:
        return None
    if not lines[index][start:].strip():
        index += 1
        start = 0
        if index == len(lines) or not lines[index].strip():
            return None
    line = lines[index]
    parsed = destination(line, start)
    if parsed is None or not DEFINITION_END.fullmatch(line, parsed[1]):
        return None
    token, end = parsed
    if not token and line[start:end].strip() != "<>":
        return None
    if not line[end:].strip() and index + 1 < len(lines):
        if DEFINITION_TITLE.fullmatch(lines[index + 1]):
            index += 1
    return key, token, index


def markdown_links(
    text: str, visible: str, *, include_definitions: bool
) -> list[tuple[int, str, str]]:
    def mask_markup(match: re.Match[str]) -> str:
        return re.sub(r"[^\n]", " ", match[0])

    markup = RAW_HTML_BLOCK.sub(mask_markup, visible)
    visible = HTML_TAG.sub(mask_markup, markup)
    logical_text = RAW_HTML_BLOCK.sub(
        mask_markup, mask_inline(text, keep_code_spans=True)
    )
    source_lines = text.split("\n")
    definitions: dict[str, str] = {}
    found = []
    lines = []
    at_block_start, in_html = True, False
    definition_end = -1
    for index, (raw_markup, line, logical_line) in enumerate(
        zip(
            markup.split("\n"),
            visible.split("\n"),
            logical_text.split("\n"),
            strict=True,
        )
    ):
        if not source_lines[index].strip():
            in_html = False
        elif html_block_tag(raw_markup, paragraph=not at_block_start):
            in_html = True
        if in_html or index <= definition_end:
            lines.append(" " * len(line))
            continue
        if at_block_start and (match := LINK_DEFINITION.match(line)):
            definition = reference_definition(source_lines, index, match)
            if definition is not None:
                key, token, definition_end = definition
                definitions.setdefault(key, token)
                if include_definitions and token:
                    found.append((index + 1, token, "markdown"))
                lines.append(" " * len(line))
                continue
        at_block_start = not logical_line.replace("<!---->", "").strip() or bool(
            ATX_HEADING.match(line)
            or THEMATIC_BREAK.fullmatch(line)
            or (not at_block_start and SETEXT_UNDERLINE.fullmatch(line))
        )
        lines.append(line)

    visible = "\n".join(lines)
    line_starts = [0, *(match.end() for match in re.finditer("\n", visible))]
    brackets = []
    consumed = 0
    for match in BRACKET_EVENT.finditer(visible):
        index = match.start()
        if index < consumed:
            continue
        if match[0] == "[":
            brackets.append(index)
        elif match[0] == "]" and brackets:
            opening = brackets.pop()
            target = markdown_target(
                text, visible, match.end(), text[opening + 1 : index], definitions
            )
            if target is not None:
                token, consumed = target
                if token:
                    found.append(
                        (bisect_right(line_starts, opening), token, "markdown")
                    )
                if opening == 0 or visible[opening - 1] != "!":
                    brackets.clear()
        elif match[0].startswith("\n"):
            brackets.clear()
    return found


class HtmlDocument(HTMLParser):
    CDATA_CONTENT_ELEMENTS = (
        *HTMLParser.CDATA_CONTENT_ELEMENTS,
        "textarea",
        "title",
        "xmp",
        "iframe",
        "noembed",
        "noframes",
    )

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.base: str | None = None
        self.links: list[tuple[int, str, str]] = []
        self.anchors: set[str] = set()
        self.dynamic = False
        self.deferred: list[str] = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if not self.deferred:
            for name in (values.get("id"), values.get("name") if tag == "a" else None):
                if name:
                    if any(marker in name for marker in TEMPLATE_MARKERS):
                        self.dynamic = True
                    else:
                        self.anchors.add(name)
        if tag in {"script", "template", "noscript"}:
            self.dynamic = True
        if tag in {"template", "noscript"}:
            self.deferred.append(tag)
        if tag == "base":
            if (
                not self.deferred
                and self.base is None
                and values.get("href") is not None
            ):
                self.base = values["href"]
            return
        for key in ("href", "src", "poster"):
            if values.get(key):
                self.links.append((self.getpos()[0], values[key], "html"))

    def handle_endtag(self, tag):
        if self.deferred and self.deferred[-1] == tag:
            self.deferred.pop()

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)


def external_url(token: str) -> bool:
    scheme = re.match(r"([A-Za-z][A-Za-z0-9+.-]*):", token)
    return token.startswith("//") or (
        scheme is not None and scheme[1].lower() != "file"
    )


def outside_local_scope(token: str) -> bool:
    token = token.lstrip()
    return (
        token.startswith("/")
        or any(marker in token for marker in TEMPLATE_MARKERS)
        or external_url(token)
    )


def static_links(
    path: Path, text: str, *, include_definitions: bool = False
) -> list[tuple[int, str, str, str | None]]:
    markdown = path.suffix.lower() in MARKDOWN_SUFFIXES
    blocks = markdown_blocks(text, strip_containers=True) if markdown else text
    cleaned = mask_inline(blocks) if markdown else blocks
    html = HtmlDocument()
    html.feed(cleaned)
    html.close()
    source = path.as_uri()
    base: str | None = source
    if html.base is not None:
        base = None if outside_local_scope(html.base) else urljoin(base, html.base)
    found = [(line, token, kind, base) for line, token, kind in html.links]
    if markdown:
        found.extend(
            (line, token, kind, source)
            for line, token, kind in markdown_links(
                blocks, cleaned, include_definitions=include_definitions
            )
        )
    return sorted(set(found))


def local_destination(
    root: Path, token: str, base: str | None
) -> tuple[Path | None, str | None]:
    if not token or outside_local_scope(token):
        return None, None
    try:
        value = urlsplit(urljoin(base or "", token))
    except ValueError as exc:
        return None, str(exc)
    if value.scheme != "file" or value.netloc:
        return None, None
    path = Path(url2pathname(value.path))
    try:
        rel = path.relative_to(root).as_posix()
        return checked_path(root, rel, allow_root=True), None
    except (ValueError, OSError) as exc:
        return None, str(exc)


def heading_slug(title: str) -> str | None:
    plain = []
    # The code-span split alternates prose, the fence, and literal code text.
    for index, part in enumerate(re.split(CODE_SPAN, title)):
        if index % 3 == 2:
            if part.startswith(" ") and part.endswith(" ") and part.strip(" "):
                part = part[1:-1]
            plain.append(part)
        elif index % 3 == 0:
            part = SIMPLE_INLINE_LINK.sub(r"\1", part)
            if UNSUPPORTED_HEADING.search(part) or any(
                marker in part for marker in TEMPLATE_MARKERS
            ):
                return None
            part = UNDERSCORE_EMPHASIS.sub(r"\2", part)
            plain.append(decode_character_references(part))
    return "".join(
        "-" if char == " " else char
        for char in "".join(plain).strip().lower()
        if char in " -"
        or category(char) in {"Nd", "Nl", "Pc"}
        or category(char)[0] in "LM"
    )


def markdown_anchors(text: str) -> tuple[set[str], bool]:
    # Limit heading parsing to blocks whose GitHub-style anchor we can derive.
    cleaned = prose(text.lstrip("\ufeff"), keep_code_spans=True)
    cleaned = RAW_HTML_BLOCK.sub(lambda m: "\n" * m[0].count("\n"), cleaned)
    lines = cleaned.splitlines()
    if (
        len(lines) > 2
        and lines[0].rstrip() == "---"
        and re.match(r"^[\w-]+:", lines[1])
    ):
        for index, line in enumerate(lines[1:], 1):
            if line.rstrip() in {"---", "..."}:
                lines = lines[index + 1 :]
                break
    anchors: set[str] = set()
    counters: dict[str, int] = {}
    paragraph: list[str] = []
    uncertain = raw_html = in_container = False
    for line in lines:
        if not line.strip():
            paragraph.clear()
            raw_html = False
            continue
        if line.lstrip().startswith("<!---->"):
            paragraph.clear()
            continue
        if re.match(r"^ {0,3}\{(?::\s*)?\s*#", line):
            uncertain = True
            paragraph.clear()
            continue
        if HTML_BLOCK_START.match(line):
            raw_html = True
        if raw_html:
            uncertain |= bool(
                ATX_HEADING.match(line) or SETEXT_UNDERLINE.fullmatch(line)
            )
            paragraph.clear()
            continue
        if MARKDOWN_CONTAINER.match(line) and not (
            paragraph and SETEXT_UNDERLINE.fullmatch(line)
        ):
            nested = MARKDOWN_CONTAINER.sub("", line, count=1).lstrip(" \t")
            uncertain |= bool(
                ATX_HEADING.match(nested) or SETEXT_UNDERLINE.fullmatch(nested)
            )
            in_container = True
            paragraph.clear()
            continue
        if in_container and line.startswith((" ", "\t")):
            nested = line.lstrip(" \t")
            uncertain |= bool(
                ATX_HEADING.match(nested) or SETEXT_UNDERLINE.fullmatch(nested)
            )
            continue
        in_container = False
        if heading := ATX_HEADING.match(line):
            title = re.sub(r"[ \t]+#+[ \t]*$", "", heading[1])
        elif SETEXT_UNDERLINE.fullmatch(line):
            title = paragraph[0] if len(paragraph) == 1 else None
            uncertain |= len(paragraph) > 1
        else:
            if PARAGRAPH_END.match(line):
                if paragraph and line.startswith(("    ", "\t")):
                    paragraph.append(line.strip())
                else:
                    paragraph.clear()
            else:
                paragraph.append(line.strip())
            continue
        paragraph.clear()
        if title is None:
            continue
        slug = heading_slug(title)
        if slug is None:
            uncertain = True
            continue
        anchor = slug
        while anchor in anchors:
            counters[slug] = counters.get(slug, 0) + 1
            anchor = f"{slug}-{counters[slug]}"
        anchors.add(anchor)
    return anchors, uncertain


def document_anchors(
    scan: Scan, path: Path, text: str | None
) -> tuple[set[str], str | None]:
    suffix = path.suffix.lower()
    if suffix not in LINK_SUFFIXES or not path.is_file():
        return set(), "target is not a supported Markdown or HTML file"
    rel = path.relative_to(scan.root)
    if ".git" in rel.parts or any(
        within(rel.as_posix(), item) for item in scan.excludes
    ):
        return set(), "anchor target is excluded"
    if text is None:
        text, error = bounded_text(path, scan.args.max_bytes)
        if text is None:
            return set(), error
    html = HtmlDocument()
    html.feed(prose(text) if suffix in MARKDOWN_SUFFIXES else text)
    html.close()
    if suffix in HTML_SUFFIXES:
        return (
            html.anchors,
            "HTML may contain anchors added at render time" if html.dynamic else None,
        )
    anchors, uncertain = markdown_anchors(text)
    reason = (
        "Markdown contains heading or anchor syntax outside the supported subset"
        if uncertain or html.anchors or html.dynamic
        else None
    )
    return anchors, reason


def anchor_finding(
    scan: Scan,
    documents: dict[Path, tuple[set[str], str | None]],
    target: Path | None,
    token: str,
    target_text: str | None,
) -> tuple[str | None, str | None]:
    link, _, fragment = token.partition("#")
    if not fragment or external_url(token):
        return None, None
    if target is None:
        return "unverified-anchor", "no local file destination could be resolved"
    try:
        anchor = unquote(fragment, errors="strict")
    except UnicodeError:
        return "unverified-anchor", "fragment is not valid URL-encoded UTF-8"
    if ":~:" in anchor or "?" in link:
        return "unverified-anchor", "fragment directive or renderer-specific URL"
    if target not in documents:
        documents[target] = document_anchors(scan, target, target_text)
    names, problem = documents[target]
    if anchor in names or (anchor.lower() == "top" and problem is None):
        return None, None
    if problem is not None:
        return "unverified-anchor", problem
    return "missing-anchor", None


def inventory(scan: Scan) -> int:
    items = []
    for path in scan.select():
        item = {
            "path": path.relative_to(scan.root).as_posix(),
            "bytes": path.stat().st_size,
        }
        if path.suffix.lower() in DOC_SUFFIXES:
            text = scan.read(path)
            if text is not None:
                title = next(
                    (
                        line.strip().lstrip("# ")
                        for line in prose(text).splitlines()
                        if line.strip().startswith("#")
                    ),
                    None,
                )
                item["title"] = title[:200] if title else None
        items.append(item)
    return scan.report(items)


def refs(scan: Scan) -> int:
    target = checked_path(scan.root, scan.args.target)
    if not target.exists():
        raise InputError("--target must exist for reference lookup")
    target_rel = target.relative_to(scan.root).as_posix()
    items = []
    for path in scan.select():
        if path == target:
            continue
        text = scan.read(path)
        if text is None:
            continue
        rel = path.relative_to(scan.root).as_posix()
        if path.suffix.lower() in LINK_SUFFIXES:
            for line, token, kind, base in static_links(
                path, text, include_definitions=True
            ):
                if token.startswith("#"):
                    continue
                resolved, _ = local_destination(scan.root, token, base)
                if resolved is not None and (
                    resolved == target
                    or (target.is_dir() and resolved.is_relative_to(target))
                ):
                    items.append(
                        {"path": rel, "line": line, "kind": kind, "token": token}
                    )
        needles = (target_rel, target.name + "/" if target.is_dir() else target.name)
        for number, line in enumerate(text.splitlines(), 1):
            needle = next((value for value in needles if value in line), None)
            if needle:
                items.append(
                    {
                        "path": rel,
                        "line": number,
                        "kind": "literal-candidate",
                        "token": needle,
                    }
                )
    return scan.report(items)


def links(scan: Scan) -> int:
    items = []
    documents: dict[Path, tuple[set[str], str | None]] = {}
    for path in scan.select():
        if path.suffix.lower() not in LINK_SUFFIXES:
            continue
        text = scan.read(path)
        if text is None:
            continue
        rel = path.relative_to(scan.root).as_posix()
        for line, token, _kind, base in static_links(path, text):
            uri = token.strip(" \t\r\n")
            resolved, error = local_destination(scan.root, uri, base)
            reason = None
            if error:
                kind = "unsafe-path"
            elif resolved is not None and not resolved.exists():
                kind = "missing-path"
            else:
                kind, reason = anchor_finding(
                    scan, documents, resolved, uri, text if resolved == path else None
                )
            if kind:
                item = {"path": rel, "line": line, "kind": kind, "token": token}
                if reason:
                    item["reason"] = reason
                items.append(item)
    return scan.report(
        items, failed=any(item["kind"] != "unverified-anchor" for item in items)
    )


def overlaps(left: str, right: str) -> bool:
    return within(left.casefold(), right.casefold()) or within(
        right.casefold(), left.casefold()
    )


def moves(scan: Scan) -> int:
    plan = Path(scan.args.plan)
    if plan.stat().st_size > scan.args.max_bytes:
        raise InputError("move plan exceeds --max-bytes")
    entries = json.loads(plan.read_text(encoding="utf-8"))
    if not isinstance(entries, list) or not entries:
        raise InputError("move plan must be a nonempty JSON array")
    validated = []
    findings = []
    for entry in entries:
        if not isinstance(entry, dict) or set(entry) != {"source", "target"}:
            raise InputError("each move must have only source and target")
        source = checked_path(scan.root, entry["source"])
        target = checked_path(scan.root, entry["target"])
        a, b = (
            source.relative_to(scan.root).as_posix(),
            target.relative_to(scan.root).as_posix(),
        )
        validated.append((a, b))
        if not source.exists() or not (source.is_file() or source.is_dir()):
            findings.append(
                {"source": a, "target": b, "kind": "missing-or-special-source"}
            )
        if target.exists():
            findings.append({"source": a, "target": b, "kind": "occupied-target"})
        if overlaps(a, b):
            findings.append(
                {"source": a, "target": b, "kind": "overlapping-source-target"}
            )
        for parent in target.parents:
            if parent == scan.root:
                break
            if parent.exists() and not parent.is_dir():
                findings.append(
                    {"source": a, "target": b, "kind": "target-parent-is-file"}
                )
                break
        if source.is_dir():
            for current, dirs, files in os.walk(source, followlinks=False):
                if any((Path(current) / name).is_symlink() for name in dirs + files):
                    findings.append(
                        {
                            "source": a,
                            "target": b,
                            "kind": "source-bundle-contains-symlink",
                        }
                    )
                    break
    for index, (source, target) in enumerate(validated):
        for other_source, other_target in validated[:index]:
            if (
                overlaps(source, other_source)
                or overlaps(target, other_target)
                or overlaps(source, other_target)
                or overlaps(target, other_source)
            ):
                findings.append(
                    {
                        "source": source,
                        "target": target,
                        "kind": "conflicting-moves",
                        "other_source": other_source,
                        "other_target": other_target,
                    }
                )
    return scan.report(findings, failed=bool(findings))


def positive(value: str) -> int:
    number = int(value)
    if number <= 0:
        raise argparse.ArgumentTypeError("must be positive")
    return number


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(description=__doc__)
    commands = result.add_subparsers(dest="command", required=True)
    for name in ("inventory", "refs", "links", "moves"):
        command = commands.add_parser(name)
        command.add_argument("--root", required=True, help="explicit project root")
        command.add_argument("--limit", type=positive, default=40)
        command.add_argument("--offset", type=int, default=0)
        command.add_argument("--max-bytes", type=positive, default=1024 * 1024)
        if name == "moves":
            command.add_argument(
                "--plan",
                required=True,
                help="temporary JSON source/target array; never executed",
            )
        else:
            command.add_argument(
                "--path",
                action="append",
                required=True,
                help="relative file or subtree; repeat for multiple scopes",
            )
            command.add_argument(
                "--exclude",
                action="append",
                default=[],
                help="relative file or subtree to exclude",
            )
            command.add_argument(
                "--include-ignored",
                action="store_true",
                help="use filesystem traversal within the explicit scopes",
            )
        if name == "refs":
            command.add_argument("--target", required=True)
    return result


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    try:
        if args.offset < 0:
            raise InputError("--offset must be nonnegative")
        scan = Scan(args)
        return {"inventory": inventory, "refs": refs, "links": links, "moves": moves}[
            args.command
        ](scan)
    except (ValueError, OSError, UnicodeError, TypeError) as exc:
        print(
            json.dumps({"command": args.command, "error": str(exc)}, ensure_ascii=False)
        )
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
