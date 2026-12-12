#!/usr/bin/env python3
"""Summarize local feedback and ID-bound Suno form readbacks without network access."""

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path
from uuid import UUID

SIGNALS = {"selected", "liked", "rejected", "heard", "created", "unplayed"}
OBSERVATIONS = {"instrumentation", "vocals", "rhythm", "style"}
CONTROLS = {
    "instrumental": bool,
    "maxMode": bool,
    "weirdnessPercent": int,
    "styleInfluencePercent": int,
    "model": str,
    "vocalGender": str,
}


def clip_id(value):
    try:
        return str(UUID(value))
    except (ValueError, TypeError, AttributeError):
        raise ValueError("Each output must have a Suno clip UUID") from None


def objects(value, field):
    if not isinstance(value, list) or not all(isinstance(v, dict) for v in value):
        raise ValueError(f"{field} must be an array of objects")
    return value


def readback(receipt):
    form = receipt.get("form_readback")
    if not isinstance(form, dict):
        raise ValueError("A receipt requires a form_readback object")
    present = receipt.get("readback_fields_present", list(form))
    if not isinstance(present, list) or not all(isinstance(s, str) for s in present):
        raise ValueError("Invalid readback_fields_present")
    values = {}
    for name, kind in {**CONTROLS, "styles": str}.items():
        val = form.get(name)
        if name not in present or val is None:
            continue
        if type(val) is not kind or (kind is int and not 0 <= val <= 100):
            raise ValueError(f"Invalid readback for {name}")
        if kind is str and not val.strip():
            continue
        values[name] = val
    return values


def consensus(forms):
    agreed, conflicts = {}, []
    for key in sorted({k for form in forms for k in form}):
        values = {form[key] for form in forms if key in form}
        if len(values) == 1:
            agreed[key] = values.pop()
        else:
            conflicts.append(key)
    return agreed, conflicts


def summarize(records, receipts, terms, liked_export=False):
    terms = list(dict.fromkeys(terms))
    by_id = defaultdict(list)
    for receipt in objects(receipts, "receipts"):
        outputs = receipt.get("output_ids")
        if not isinstance(outputs, list) or not outputs:
            raise ValueError("Expected explicit receipt output_ids")
        fields = readback(receipt)
        for output in outputs:
            by_id[clip_id(output)].append(fields)

    groups = {}
    seen = set()
    works = defaultdict(set)
    conflicts = {}
    for row in objects(records, "records"):
        cid = clip_id(row.get("clip_id"))
        if cid in seen:
            raise ValueError(
                "Duplicate clip ID. Resolve repeated feedback before counting."
            )
        seen.add(cid)
        signal = row.get("signal", "liked" if liked_export else None)
        if not isinstance(signal, str) or signal not in SIGNALS:
            raise ValueError("Supply an explicit feedback signal for every clip")
        if liked_export and signal != "liked":
            raise ValueError("A likes-only export cannot contain other signals")
        group = groups.setdefault(
            signal,
            {
                "clips": 0,
                "clips_with_work_id": 0,
                "known_works": 0,
                "with_readback": 0,
                "with_displayed_styles": 0,
                "with_readback_styles": 0,
                "controls": {},
                "observations": {},
                "listening_coverage": Counter(),
                "style_mentions": {
                    term: {"readback": [], "displayed": []} for term in terms
                },
            },
        )
        group["clips"] += 1
        work = row.get("work_id")
        if work is not None:
            if not isinstance(work, str) or not work.strip():
                raise ValueError("work_id must be a nonempty string")
            works[signal].add(work.strip())
            group["known_works"] = len(works[signal])
            group["clips_with_work_id"] += 1
        forms = list(by_id.get(cid, []))
        for receipt in objects(row.get("id_bound_receipts", []), "id_bound_receipts"):
            if "output_ids" in receipt:
                ids = receipt["output_ids"]
                if not isinstance(ids, list) or cid not in {clip_id(c) for c in ids}:
                    raise ValueError("Prejoined receipt does not contain this clip")
            forms.append(readback(receipt))
        fields, disputed = consensus(forms)
        if disputed:
            conflicts[cid] = disputed
        group["with_readback"] += bool(forms)
        for name in CONTROLS:
            if name not in fields:
                continue
            bucket = group["controls"].setdefault(
                name, {"known": 0, "counts": Counter()}
            )
            bucket["known"] += 1
            val = fields[name]
            bucket["counts"][json.dumps(val) if type(val) is bool else str(val)] += 1

        page = row.get("current_detail_page", {})
        if not isinstance(page, dict):
            raise ValueError("Expected a current_detail_page object")
        displayed = page.get("styles_displayed")
        for source, style in (
            ("readback", fields.get("styles")),
            ("displayed", displayed),
        ):
            if isinstance(style, str) and style.strip():
                group[f"with_{source}_styles"] += 1
                for term in terms:
                    if term.casefold() in style.casefold():
                        group["style_mentions"][term][source].append(cid)

        notes = row.get("listening", {})
        if not isinstance(notes, dict) or set(notes) - OBSERVATIONS:
            raise ValueError("Invalid listening dimensions")
        if notes and signal in {"created", "unplayed"}:
            raise ValueError("Listening notes require listening evidence")
        for dimension, tags in notes.items():
            if not isinstance(tags, list) or not all(
                isinstance(tag, str) and tag.strip() for tag in tags
            ):
                raise ValueError("Listening tags must be nonempty strings in arrays")
            if tags:
                group["listening_coverage"][dimension] += 1
            observed = group["observations"].setdefault(dimension, {})
            for tag in sorted({s.strip().casefold() for s in tags}):
                observed.setdefault(tag, []).append(cid)

    return {
        "unique_clips": len(seen),
        "groups": groups,
        "conflicting_fields": conflicts,
        "unmatched_receipt_outputs": len(by_id.keys() - seen),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("feedback", type=Path)
    parser.add_argument(
        "--receipts", type=Path, help="JSON array of output IDs and form readbacks"
    )
    parser.add_argument(
        "--liked-export",
        action="store_true",
        help="All feedback records come from a likes-only list",
    )
    parser.add_argument(
        "--term",
        action="append",
        default=[],
        help="Literal Styles substring to count separately per source",
    )
    args = parser.parse_args()
    try:
        data = json.loads(args.feedback.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or any(not term.strip() for term in args.term):
            raise ValueError("Expected a feedback object and nonempty search terms")
        receipts = (
            json.loads(args.receipts.read_text(encoding="utf-8"))
            if args.receipts
            else []
        )
        report = summarize(data.get("records"), receipts, args.term, args.liked_export)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
