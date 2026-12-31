"""Check v1 Codex memory references without printing memory contents."""

import argparse
import json
import os
import re
from pathlib import Path

REFERENCE = re.compile(
    r"^- rollout_summaries/(?P<name>[\w.-]+\.md) "
    r"\(cwd=(?P<cwd>.+?), rollout_path=(?P<rollout_path>.+?), "
    r"updated_at=(?P<updated_at>[^,]+), thread_id=(?P<thread_id>[\w-]+)[,)]"
)
SECRET = re.compile(
    r"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----|"
    r"\b(?:gh[pousr]_|github_pat_|glpat-|sk-)[\w-]{18,}|"
    r"\bAKIA[A-Z0-9]{16}|\bBearer\s+[\w.-]{18,}|"
    r"""://[^\s/:@]+:[^\s@/]{6,}@|"""
    r"""\b(?:password|passwd|api[_-]?key|access[_-]?token|client_secret|secret_key)["']?\s*[:=]\s*["']?[\w+/=.-]{8,}""",
    re.I,
)


def header(text):
    return dict(re.findall(r"^(\w+): (.+)$", text.partition("\n\n")[0], re.M))


def audit(home, details=False):
    root = home / "memories"
    if root.is_symlink() or not (root / "MEMORY.md").is_file():
        raise ValueError("Expected a local v1 memories/MEMORY.md")

    issues = {}

    def read(path, label):
        if path.is_symlink() or root.resolve() not in path.resolve().parents:
            raise ValueError("Unexpected file or link in memory store")
        text = path.read_text(encoding="utf-8")
        for line, value in enumerate(text.splitlines(), 1):
            if SECRET.search(value):
                issues.setdefault("sensitive_candidates", []).append([label, line])
        return text

    index = read(root / "MEMORY.md", "index")
    summaries = {
        path.name: header(read(path, f"summary-{i}"))
        for i, path in enumerate(sorted((root / "rollout_summaries").glob("*.md")), 1)
    }
    raw_path = root / "raw_memories.md"
    raw = None
    if raw_path.exists():
        raw = {}
        text = read(raw_path, "raw")
        for block in re.finditer(
            r"^## Thread `([\w-]+)`\n([^\n]*(?:\n[^\n]+)*)", text, re.M
        ):
            meta = header(block[2])
            name = meta.get("rollout_summary_file")
            if name:
                raw[name] = dict(meta, thread_id=block[1])

    references = 0
    for line, value in enumerate(index.splitlines(), 1):
        if not value.startswith("- rollout_summaries/"):
            continue
        match = REFERENCE.match(value)
        if not match:
            issues.setdefault("unparsed_references", []).append(line)
            continue
        references += 1
        fields = match.groupdict()
        name = fields.pop("name")
        if name not in summaries:
            issues.setdefault("missing_summary", []).append(line)
        elif fields.items() - summaries[name].items():
            issues.setdefault("summary_mismatch", []).append(line)
        if raw is not None and fields.items() - raw.get(name, {}).items():
            issues.setdefault("raw_mismatch", []).append(line)
        path = Path(fields["rollout_path"])
        if not (
            path.is_absolute()
            and ".." not in path.parts
            and any(
                path.is_relative_to(home / d) for d in ("sessions", "archived_sessions")
            )
            and path.resolve().is_relative_to(home.resolve())
            and path.suffix == ".jsonl"
            and path.is_file()
        ):
            issues.setdefault("unavailable_session_refs", []).append(line)

    result = {
        "references": references,
        "summaries": len(summaries),
        "raw_available": raw is not None,
        "v2_present": (home / "memories_v2").exists(),
        "counts": {key: len(value) for key, value in issues.items()},
    }
    if details:
        result["locations"] = issues
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--home", type=Path, default=os.getenv("CODEX_HOME") or Path.home() / ".codex"
    )
    parser.add_argument(
        "--details", action="store_true", help="Include issue locations"
    )
    args = parser.parse_args()
    try:
        print(
            json.dumps(audit(args.home.expanduser().absolute(), args.details), indent=2)
        )
    except (OSError, UnicodeError):
        parser.error("Cannot read the v1 Markdown store")
    except ValueError as error:
        parser.error(str(error))
