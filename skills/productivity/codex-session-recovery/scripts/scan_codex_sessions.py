#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from contextlib import contextmanager
from dataclasses import dataclass, field
from datetime import UTC, datetime, time, tzinfo
from pathlib import Path
from typing import Any
from zoneinfo import ZoneInfo

try:
    from compression import zstd
except ImportError:
    zstd = None

UUID_RE = re.compile(
    r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}",
    re.IGNORECASE,
)


@dataclass
class MutableRecord:
    thread_id: str
    thread_name: str | None = None
    index_name_line: int = 0
    cwd: str | None = None
    started_at: datetime | None = None
    updated_at: datetime | None = None
    archived_sources: int = 0
    active_sources: int = 0
    archived_transcript_sources: int = 0
    active_transcript_sources: int = 0
    subagent: bool = False
    parent_thread_id: str | None = None
    agent_role: str | None = None
    aliases: set[str] = field(default_factory=set)
    source_paths: set[str] = field(default_factory=set)
    referenced_paths: set[str] = field(default_factory=set)
    evidence_types: set[str] = field(default_factory=set)
    user_prompts: list[str] = field(default_factory=list)
    summaries: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    score: int = 0
    matching_reasons: list[str] = field(default_factory=list)

    @property
    def archived(self) -> bool:
        if self.archived_transcript_sources or self.active_transcript_sources:
            return (
                self.archived_transcript_sources > 0
                and self.active_transcript_sources == 0
            )
        return self.archived_sources > 0 and self.active_sources == 0

    def merge_source(
        self, source_path: Path, archived: bool, evidence_type: str
    ) -> None:
        self.source_paths.add(str(source_path))
        self.evidence_types.add(evidence_type)
        if archived:
            self.archived_sources += 1
        else:
            self.active_sources += 1
        if evidence_type == "transcript":
            if archived:
                self.archived_transcript_sources += 1
            else:
                self.active_transcript_sources += 1

    def absorb(self, other: "MutableRecord") -> None:
        if other.thread_id != self.thread_id:
            self.aliases.add(other.thread_id)
        self.aliases.update(other.aliases)
        self.aliases.discard(self.thread_id)
        if other.thread_name is not None and (
            self.thread_name is None or other.index_name_line > self.index_name_line
        ):
            self.thread_name = other.thread_name
            self.index_name_line = other.index_name_line
        if self.cwd is None and other.cwd is not None:
            self.cwd = other.cwd
        self.started_at = earlier(self.started_at, other.started_at)
        self.updated_at = later(self.updated_at, other.updated_at)
        self.archived_sources += other.archived_sources
        self.active_sources += other.active_sources
        self.archived_transcript_sources += other.archived_transcript_sources
        self.active_transcript_sources += other.active_transcript_sources
        self.subagent = self.subagent or other.subagent
        if self.parent_thread_id is None and other.parent_thread_id is not None:
            self.parent_thread_id = other.parent_thread_id
        if self.agent_role is None and other.agent_role is not None:
            self.agent_role = other.agent_role
        self.source_paths.update(other.source_paths)
        self.referenced_paths.update(other.referenced_paths)
        self.evidence_types.update(other.evidence_types)
        self.user_prompts.extend(other.user_prompts)
        self.summaries.extend(other.summaries)
        self.warnings.extend(other.warnings)


class ScannerInputError(ValueError):
    pass


def default_codex_home() -> Path:
    return Path(os.environ.get("CODEX_HOME", "~/.codex")).expanduser()


def timezone_from_option(value: str | None) -> tzinfo | None:
    if value:
        try:
            return ZoneInfo(value)
        except Exception as exc:
            raise ScannerInputError(f"invalid timezone {value!r}") from exc
    return None


def localize_naive(stamp: datetime, tz: tzinfo | None) -> datetime:
    # Let the OS choose the local offset on this date, including daylight saving.
    return stamp.astimezone() if tz is None else stamp.replace(tzinfo=tz)


def parse_timestamp(value: Any) -> datetime | None:
    if not isinstance(value, str) or not value:
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None


def parse_boundary(
    value: str | None, tz: tzinfo | None, end_of_day: bool = False
) -> datetime | None:
    if value is None:
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ScannerInputError(f"invalid date or datetime {value!r}") from exc
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        parsed_time = time.max if end_of_day else time.min
        parsed = datetime.combine(parsed.date(), parsed_time)
    if parsed.tzinfo is None:
        return localize_naive(parsed, tz)
    return parsed


def positive_limit(value: Any) -> int:
    try:
        limit = int(value)
    except (TypeError, ValueError) as exc:
        raise ScannerInputError("limit must be positive") from exc
    if limit <= 0:
        raise ScannerInputError("limit must be positive")
    return limit


def positive_limit_arg(value: str) -> int:
    try:
        return positive_limit(value)
    except ScannerInputError as exc:
        raise argparse.ArgumentTypeError(str(exc)) from exc


def earlier(left: datetime | None, right: datetime | None) -> datetime | None:
    if left is None:
        return right
    if right is None:
        return left
    return min(left, right)


def later(left: datetime | None, right: datetime | None) -> datetime | None:
    if left is None:
        return right
    if right is None:
        return left
    return max(left, right)


def is_archived_path(path: Path) -> bool:
    return "archived_sessions" in path.parts


def rollout_patterns(include_archived: bool):
    for suffix in ("*.jsonl", "*.jsonl.zst"):
        yield f"sessions/**/{suffix}"
        if include_archived:
            yield f"archived_sessions/{suffix}"


def candidate_paths(codex_home: Path, include_archived: bool) -> list[Path]:
    index = codex_home / "session_index.jsonl"
    paths = [index] if index.exists() else []
    for pattern in rollout_patterns(include_archived):
        paths.extend(sorted(codex_home.glob(pattern)))
    return paths


def searched_paths(codex_home: Path, include_archived: bool) -> list[str]:
    return [str(codex_home / "session_index.jsonl")] + [
        str(codex_home / pattern) for pattern in rollout_patterns(include_archived)
    ]


@contextmanager
def open_transcript(path: Path):
    if path.suffix != ".zst":
        with path.open(encoding="utf-8") as stream:
            yield stream
    elif zstd is not None:
        try:
            with zstd.open(path, "rt", encoding="utf-8") as stream:
                yield stream
        except (zstd.ZstdError, EOFError) as exc:
            raise OSError(f"Zstandard decompression failed: {exc}") from exc
    else:
        # On older Python versions, stream CLI output without extracting to disk.
        with (
            path.open("rb") as source,
            subprocess.Popen(
                ["zstd", "-dcq"],
                stdin=source,
                stdout=subprocess.PIPE,
                stderr=subprocess.DEVNULL,
                encoding="utf-8",
            ) as process,
        ):
            yield process.stdout
        if process.returncode:
            raise OSError("Zstandard decompression failed")


def id_from_filename(path: Path) -> str | None:
    uuid_match = UUID_RE.search(path.name)
    if uuid_match:
        return uuid_match.group(0)
    match = re.search(
        r"rollout-\d{4}-\d{2}-\d{2}T\d{2}-\d{2}-\d{2}-(.+)\.jsonl(?:\.zst)?$", path.name
    )
    if match:
        return match.group(1)
    return None


def timestamp_from_filename(path: Path, tz: tzinfo | None) -> datetime | None:
    match = re.search(
        r"rollout-(\d{4}-\d{2}-\d{2})T(\d{2})-(\d{2})-(\d{2})-", path.name
    )
    if not match:
        return None
    date_part, hour, minute, second = match.groups()
    try:
        parsed_date = datetime.strptime(date_part, "%Y-%m-%d").date()
    except ValueError:
        return None
    try:
        parsed_time = time(int(hour), int(minute), int(second))
    except ValueError:
        return None
    return localize_naive(datetime.combine(parsed_date, parsed_time), tz)


def apply_filename_timestamp(
    record: MutableRecord, path: Path, fallback_timezone: tzinfo | None
) -> None:
    if record.started_at is not None or record.updated_at is not None:
        return
    filename_timestamp = timestamp_from_filename(path, fallback_timezone)
    if filename_timestamp is None:
        return
    record.started_at = filename_timestamp
    record.updated_at = filename_timestamp
    record.evidence_types.add("filename_timestamp")
    record.matching_reasons.append("filename fallback timestamp")


def extract_content_text(content: Any) -> str | None:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts: list[str] = []
        for item in content:
            if isinstance(item, dict):
                text = item.get("text") or item.get("content")
                if isinstance(text, str):
                    parts.append(text)
            elif isinstance(item, str):
                parts.append(item)
        return " ".join(part for part in parts if part).strip() or None
    return None


def string_value(value: Any) -> str | None:
    if isinstance(value, str) and value:
        return value
    return None


def identity_values(obj: dict[str, Any]) -> list[str]:
    values: list[str] = []
    for key in ("id", "thread_id", "session_id"):
        value = string_value(obj.get(key))
        if value is not None and value not in values:
            values.append(value)
    return values


def add_aliases(record: MutableRecord, values: list[str]) -> None:
    record.aliases.update(value for value in values if value != record.thread_id)


def apply_thread_metadata(record: MutableRecord, obj: dict[str, Any]) -> None:
    thread_name = string_value(obj.get("thread_name"))
    if thread_name is not None:
        record.thread_name = thread_name
    parent_thread_id = string_value(obj.get("parent_thread_id"))
    if parent_thread_id is not None:
        record.parent_thread_id = parent_thread_id
    agent_role = string_value(obj.get("agent_role"))
    if agent_role is not None:
        record.agent_role = agent_role
    record.subagent = record.subagent or is_subagent_metadata(obj)


def is_subagent_source(source: Any) -> bool:
    if source == "subagent":
        return True
    if isinstance(source, dict):
        return bool(source.get("subagent"))
    return False


def is_subagent_metadata(obj: dict[str, Any]) -> bool:
    if is_subagent_source(obj.get("source")):
        return True
    agent_role = string_value(obj.get("agent_role"))
    return agent_role is not None and agent_role.casefold() == "subagent"


def record_from_index_line(
    obj: dict[str, Any],
    path: Path,
    line_number: int,
    warnings: list[str],
    fallback_timezone: tzinfo | None,
) -> MutableRecord | None:
    identities = identity_values(obj)
    thread_id = identities[0] if identities else None
    if thread_id is None:
        warnings.append(f"{path}:{line_number}: missing thread id; skipped record")
        return None
    path_hint = obj.get("path")
    archived = isinstance(path_hint, str) and path_hint.startswith("archived_sessions/")
    record = MutableRecord(thread_id=thread_id)
    record.merge_source(path, archived, "index")
    add_aliases(record, identities)
    if isinstance(path_hint, str):
        record.referenced_paths.add(path_hint)
    cwd = obj.get("cwd")
    if isinstance(cwd, str):
        record.cwd = cwd
    record.started_at = normalize_event_timestamp(
        record,
        warnings,
        path,
        line_number,
        parse_timestamp(obj.get("created_at") or obj.get("started_at")),
        fallback_timezone,
    )
    record.updated_at = normalize_event_timestamp(
        record,
        warnings,
        path,
        line_number,
        parse_timestamp(obj.get("updated_at") or obj.get("timestamp")),
        fallback_timezone,
    )
    apply_thread_metadata(record, obj)
    if record.thread_name is not None:
        record.index_name_line = line_number
    summary = obj.get("summary") or obj.get("title")
    if isinstance(summary, str):
        record.summaries.append(summary)
    return record


def payload_for(obj: dict[str, Any]) -> dict[str, Any]:
    payload = obj.get("payload")
    if isinstance(payload, dict):
        return payload
    return obj


def note_naive_timestamp(
    record: MutableRecord | None,
    warnings: list[str],
    path: Path,
    line_number: int,
    stamp: datetime | None,
) -> datetime | None:
    if stamp is None:
        return None
    if stamp.tzinfo is not None:
        return stamp
    warning = f"{path}:{line_number}: naive timestamp interpreted using filter timezone"
    warnings.append(warning)
    if record is not None:
        record.warnings.append(warning)
    return stamp


def normalize_event_timestamp(
    record: MutableRecord | None,
    warnings: list[str],
    path: Path,
    line_number: int,
    stamp: datetime | None,
    fallback_timezone: tzinfo | None,
) -> datetime | None:
    noted = note_naive_timestamp(record, warnings, path, line_number, stamp)
    if noted is not None and noted.tzinfo is None:
        return localize_naive(noted, fallback_timezone)
    return noted


def parse_jsonl(
    path: Path, include_archived: bool, fallback_timezone: tzinfo | None
) -> tuple[list[MutableRecord], list[str]]:
    archived = is_archived_path(path)
    if archived and not include_archived:
        return [], []

    warnings: list[str] = []
    records: list[MutableRecord] = []
    current: MutableRecord | None = None
    filename_id = id_from_filename(path)

    try:
        with open_transcript(path) as handle:
            for line_number, line in enumerate(handle, start=1):
                if not line.strip():
                    continue
                try:
                    obj = json.loads(line)
                except json.JSONDecodeError:
                    warnings.append(f"{path}:{line_number}: malformed JSON")
                    continue
                if not isinstance(obj, dict):
                    continue

                if path.name == "session_index.jsonl":
                    indexed = record_from_index_line(
                        obj, path, line_number, warnings, fallback_timezone
                    )
                    if indexed is not None:
                        records.append(indexed)
                    continue

                payload = payload_for(obj)
                event_time = parse_timestamp(
                    obj.get("timestamp") or payload.get("timestamp")
                )
                event_time = normalize_event_timestamp(
                    current, warnings, path, line_number, event_time, fallback_timezone
                )

                kind = obj.get("type")
                # Older transcripts can start with an untyped session header.
                session_meta = kind == "session_meta" or (
                    kind is None and "type" not in payload and "role" not in payload
                )
                identities = identity_values(payload) if session_meta else []
                if current is None:
                    thread_id = filename_id or (identities[0] if identities else None)
                    if thread_id is None:
                        warnings.append(
                            f"{path}:{line_number}: missing thread id; skipped record"
                        )
                        continue
                    current = MutableRecord(thread_id=thread_id)
                    current.merge_source(path, archived, "transcript")
                    if not identities:
                        current.evidence_types.add("filename_identity")
                    if event_time is None:
                        apply_filename_timestamp(current, path, fallback_timezone)

                if session_meta:
                    add_aliases(current, identities)
                    apply_thread_metadata(current, payload)
                if session_meta or kind == "turn_context":
                    cwd = payload.get("cwd")
                    if isinstance(cwd, str):
                        current.cwd = cwd
                current.started_at = earlier(current.started_at, event_time)
                current.updated_at = later(current.updated_at, event_time)

                role = payload.get("role")
                if role == "user":
                    text = extract_content_text(payload.get("content"))
                    if text:
                        current.user_prompts.append(text)

                summary = payload.get("summary") or payload.get("title")
                if isinstance(summary, str):
                    current.summaries.append(summary)
    except (OSError, UnicodeError) as exc:
        return [], [f"{path}: unreadable: {exc}"]

    if current is not None:
        current.warnings.extend(warnings)
        records.append(current)
    elif warnings:
        fallback_id = id_from_filename(path)
        if fallback_id is not None:
            record = MutableRecord(thread_id=fallback_id)
            record.merge_source(path, archived, "transcript")
            record.evidence_types.add("filename_identity")
            apply_filename_timestamp(record, path, fallback_timezone)
            record.warnings.extend(warnings)
            records.append(record)
    return records, warnings


def merge_records(records: list[MutableRecord]) -> dict[str, MutableRecord]:
    merged: list[MutableRecord] = []
    by_identity: dict[str, MutableRecord] = {}
    for record in records:
        identities = [record.thread_id, *sorted(record.aliases)]
        matches: list[MutableRecord] = []
        for identity in identities:
            match = by_identity.get(identity)
            if match is not None and all(match is not item for item in matches):
                matches.append(match)
        if not matches:
            target = record
            merged.append(target)
        else:
            target = matches[0]
            for other in matches[1:]:
                target.absorb(other)
                merged[:] = [item for item in merged if item is not other]
            target.absorb(record)
        for identity in [target.thread_id, *sorted(target.aliases)]:
            by_identity[identity] = target
    for record in merged:
        if record.active_transcript_sources and record.archived_transcript_sources:
            record.warnings.append("appears in active and archived sources")
        if record.active_transcript_sources > 1:
            record.warnings.append(
                "multiple active transcript sources: "
                f"{record.active_transcript_sources}"
            )
    return {record.thread_id: record for record in merged}


def normalize_path(value: str | None) -> str | None:
    if not value:
        return None
    return str(Path(value).expanduser())


def matches_cwd(record: MutableRecord, cwd: str | None) -> bool:
    if cwd is None:
        return True
    target = normalize_path(cwd)
    actual = normalize_path(record.cwd)
    return actual == target


def searchable_blob(record: MutableRecord) -> str:
    return "\n".join(
        [
            record.thread_id,
            record.thread_name or "",
            "\n".join(record.aliases),
            record.cwd or "",
            "\n".join(record.user_prompts),
            "\n".join(record.summaries),
            "\n".join(record.source_paths),
        ]
    )


def matches_query(record: MutableRecord, query: str | None) -> bool:
    if query is None:
        return True
    return query.casefold() in searchable_blob(record).casefold()


def normalize_stamp(
    record: MutableRecord, stamp: datetime, fallback_timezone: tzinfo | None
) -> datetime:
    if stamp.tzinfo is not None:
        return stamp
    warning = "naive timestamp interpreted using filter timezone"
    if warning not in record.warnings:
        record.warnings.append(warning)
    return localize_naive(stamp, fallback_timezone)


def matches_dates(
    record: MutableRecord,
    since: datetime | None,
    until: datetime | None,
    fallback_timezone: tzinfo | None,
    include_unknown_time: bool = False,
) -> bool:
    stamp = record.updated_at or record.started_at
    if stamp is None:
        return include_unknown_time or (since is None and until is None)
    stamp = normalize_stamp(record, stamp, fallback_timezone)
    if since is not None and stamp < since:
        return False
    if until is not None and stamp > until:
        return False
    return True


def score_record(record: MutableRecord, cwd: str | None, query: str | None) -> None:
    """Rank candidates within one search; weighted scores can exceed 100."""
    score = 0
    reasons: list[str] = list(record.matching_reasons)
    has_primary_evidence = "transcript" in record.evidence_types
    if not has_primary_evidence:
        reasons.append("index-only evidence")
        if not any("index-only evidence" in warning for warning in record.warnings):
            record.warnings.append("index-only evidence; referenced transcript absent")
    if cwd is not None and matches_cwd(record, cwd):
        score += 60 if has_primary_evidence else 20
        reasons.append("cwd exact match")
    if not record.archived and has_primary_evidence:
        score += 10
        reasons.append("active source")
    if not record.subagent and has_primary_evidence:
        score += 10
        reasons.append("main session")
    if query is not None and matches_query(record, query):
        score += 20
        reasons.append("query match")
    if record.user_prompts:
        score += 5
        reasons.append("has user prompts")
    record.score = score
    record.matching_reasons = reasons


def short_prompt(
    record: MutableRecord, show_prompts: bool
) -> tuple[str | None, str | None]:
    if not show_prompts or not record.user_prompts:
        return None, None
    first = record.user_prompts[0][:160]
    last = record.user_prompts[-1][:160]
    return first, last


def serialize_record(
    record: MutableRecord, show_prompts: bool, show_paths: bool
) -> dict[str, Any]:
    first_prompt, last_prompt = short_prompt(record, show_prompts)
    data: dict[str, Any] = {
        "thread_id": record.thread_id,
        "thread_name": record.thread_name,
        "aliases": sorted(
            alias for alias in record.aliases if alias != record.thread_id
        ),
        "cwd": record.cwd,
        "started_at": record.started_at.isoformat() if record.started_at else None,
        "updated_at": record.updated_at.isoformat() if record.updated_at else None,
        "archived": record.archived if "transcript" in record.evidence_types else None,
        "subagent": record.subagent,
        "parent_thread_id": record.parent_thread_id,
        "agent_role": record.agent_role,
        "source_paths": sorted(record.source_paths),
        "first_user_prompt": first_prompt,
        "last_user_prompt": last_prompt,
        "matching_reasons": record.matching_reasons,
        "match_score": record.score,
        "resume_command": f"codex resume {record.thread_id}",
        "fork_command": f"codex fork {record.thread_id}",
        "warnings": record.warnings,
    }
    if show_paths:
        data["referenced_paths"] = sorted(record.referenced_paths)
    return data


def build_filters(
    options: dict[str, Any],
    resolved_timezone_label: str,
    include_archived: bool,
    include_subagents: bool,
    limit: int,
    include_unknown_time: bool,
    show_paths: bool,
) -> dict[str, Any]:
    return {
        "codex_home": str(Path(options["codex_home"]).expanduser()),
        "cwd": options.get("cwd"),
        "since": options.get("since"),
        "until": options.get("until"),
        "timezone": resolved_timezone_label,
        "query": options.get("query"),
        "include_archived": include_archived,
        "include_subagents": include_subagents,
        "limit": limit,
        "include_unknown_time": include_unknown_time,
        "show_paths": show_paths,
    }


def scan(options: dict[str, Any]) -> dict[str, Any]:
    codex_home = Path(options["codex_home"]).expanduser()
    include_archived = bool(options.get("include_archived", False))
    include_subagents = bool(options.get("include_subagents", False))
    cwd = options.get("cwd")
    if cwd:
        cwd_path = Path(cwd).expanduser()
        cwd = str(cwd_path) if cwd_path.is_absolute() else os.path.abspath(cwd_path)
    query = options.get("query")
    include_unknown_time = bool(options.get("include_unknown_time", False))
    show_paths = bool(options.get("show_paths", False))
    timezone_option = options.get("timezone")
    resolved_timezone = timezone_from_option(timezone_option)
    resolved_timezone_label = timezone_option or str(datetime.now().astimezone().tzinfo)
    since = parse_boundary(options.get("since"), resolved_timezone)
    until = parse_boundary(options.get("until"), resolved_timezone, end_of_day=True)
    limit = positive_limit(options.get("limit", 20))
    show_prompts = bool(options.get("show_prompts", False))
    filters = build_filters(
        options,
        resolved_timezone_label,
        include_archived,
        include_subagents,
        limit,
        include_unknown_time,
        show_paths,
    )

    warnings: list[str] = []
    if not codex_home.exists():
        return {
            "codex_home": str(codex_home),
            "records": [],
            "warnings": [f"{codex_home} does not exist"],
            "filters": filters,
            "searched_paths": searched_paths(codex_home, include_archived),
        }

    parsed_records: list[MutableRecord] = []
    for path in candidate_paths(codex_home, include_archived):
        records, path_warnings = parse_jsonl(path, include_archived, resolved_timezone)
        parsed_records.extend(records)
        warnings.extend(path_warnings)

    merged = merge_records(parsed_records)
    filtered: list[MutableRecord] = []
    for record in merged.values():
        if record.archived and not include_archived:
            continue
        if record.subagent and not include_subagents:
            continue
        if not matches_cwd(record, cwd):
            continue
        if not matches_query(record, query):
            continue
        if not matches_dates(
            record,
            since,
            until,
            resolved_timezone,
            include_unknown_time,
        ):
            continue
        score_record(record, cwd, query)
        filtered.append(record)

    if not include_archived and any(
        not record.active_transcript_sources for record in filtered
    ):
        archived_ids = {
            id_from_filename(path)
            for suffix in ("*.jsonl", "*.jsonl.zst")
            for path in (codex_home / "archived_sessions").glob(suffix)
        }
        filtered = [
            record
            for record in filtered
            if record.active_transcript_sources
            or (
                record.thread_id not in archived_ids
                and record.aliases.isdisjoint(archived_ids)
            )
        ]

    floor = datetime.min.replace(tzinfo=UTC)
    filtered.sort(
        key=lambda item: (
            item.score,
            item.updated_at or item.started_at or floor,
            item.thread_id,
        ),
        reverse=True,
    )
    selected = filtered[:limit]
    return {
        "codex_home": str(codex_home),
        "records": [
            serialize_record(record, show_prompts, show_paths) for record in selected
        ],
        "warnings": warnings,
        "filters": filters,
        "searched_paths": searched_paths(codex_home, include_archived),
    }


def format_table(result: dict[str, Any]) -> str:
    lines = [f"codex_home: {result['codex_home']}"]
    for index, record in enumerate(result["records"], start=1):
        flags = []
        if record["archived"] is None:
            flags.append("archive-status-unknown")
        elif record["archived"]:
            flags.append("archived")
        if record["subagent"]:
            flags.append("subagent")
        if not flags:
            flags.append("active-main")
        if index > 1:
            lines.append("")
        lines.extend(
            [
                f"thread_id: {record['thread_id']}",
                f"thread_name: {record['thread_name'] or ''}",
                f"aliases: {', '.join(record['aliases']) or 'none'}",
                f"match_score: {record['match_score']}",
                f"flags: {', '.join(flags)}",
                f"cwd: {record['cwd'] or ''}",
                f"started_at: {record['started_at'] or ''}",
                f"updated_at: {record['updated_at'] or ''}",
                f"matching reasons: {', '.join(record['matching_reasons']) or 'none'}",
                "source paths:",
            ]
        )
        lines.extend(f"- {source_path}" for source_path in record["source_paths"])
        if record.get("referenced_paths"):
            lines.append("referenced paths:")
            lines.extend(f"- {path}" for path in record["referenced_paths"])
        lines.extend(
            [
                f"resume: {record['resume_command']}",
                f"fork: {record['fork_command']}",
            ]
        )
        if record.get("first_user_prompt") is not None:
            lines.append(f"first prompt: {record['first_user_prompt']}")
        if record.get("last_user_prompt") is not None:
            lines.append(f"last prompt: {record['last_user_prompt']}")
        if record["warnings"]:
            lines.append("record warnings:")
            lines.extend(f"- {warning}" for warning in record["warnings"])
    if result["warnings"]:
        lines.append("")
        lines.append("warnings:")
        lines.extend(f"- {warning}" for warning in result["warnings"])
    if not result["records"]:
        lines.append("")
        lines.append("searched paths:")
        lines.extend(f"- {path}" for path in result.get("searched_paths", []))
        lines.append("")
        lines.append(
            "No matching sessions found. Relax cwd, date, archive, subagent, or query filters."
        )
        lines.append("Manual check: codex resume --all")
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Find local Codex sessions safely.")
    parser.add_argument("--codex-home", type=Path, default=default_codex_home())
    parser.add_argument(
        "--cwd",
        help="Filter by working directory. Resolve relative paths from the current directory.",
    )
    parser.add_argument("--since")
    parser.add_argument("--until")
    parser.add_argument("--timezone", default=None)
    parser.add_argument("--query")
    parser.add_argument("--include-archived", action="store_true")
    parser.add_argument("--include-subagents", action="store_true")
    parser.add_argument(
        "--include-unknown-time",
        action="store_true",
        help="Include records without timestamps when using date filters.",
    )
    parser.add_argument("--limit", type=positive_limit_arg, default=20)
    parser.add_argument("--format", choices=["table", "json"], default="table")
    parser.add_argument("--show-prompts", action="store_true")
    parser.add_argument(
        "--show-paths",
        action="store_true",
        help="Show index-referenced paths in addition to source paths.",
    )
    return parser


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = build_parser()
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    parser_argv = sys.argv[1:] if argv is None else argv
    parser = build_parser()
    try:
        args = parser.parse_args(parser_argv)
        result = scan(vars(args))
    except ScannerInputError as exc:
        parser.error(str(exc))
        return 2
    if args.format == "json":
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        print(format_table(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
