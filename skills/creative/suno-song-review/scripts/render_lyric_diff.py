"""Read a JSON array of lyric proposals from stdin and write the HTML diff to the output path.

Supply id, song, section, before, after, reason, tradeoff and listen_for as strings.
Include the full phrase or stanza in before and after.
"""

import argparse
import json
import sys
from difflib import unified_diff
from html import escape
from pathlib import Path
from tempfile import NamedTemporaryFile

PAGE = """<!doctype html>
<html lang="zh-CN"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>歌词改动待审</title>
<style>
body{max-width:52rem;margin:2rem auto;padding:0 1rem;color:#202624;
font:1rem/1.6 system-ui,sans-serif}article{margin:2rem 0;border-top:1px solid #bbb}
pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#f5f6f5;padding:.75rem}
del,ins{display:inline-block;width:100%;text-decoration:none}
del{color:#7b1821;background:#ffe6e9}ins{color:#145635;background:#dcf5e5}
dt{font-weight:650}dd{margin:0 0 .5rem;white-space:pre-wrap}
</style><main><h1>歌词改动待审</h1>
"""


def render(rows):
    if not isinstance(rows, list):
        raise ValueError("expected an array of proposals")
    articles = []
    seen = set()
    for index, row in enumerate(rows, 1):
        fields = (
            "id",
            "song",
            "section",
            "before",
            "after",
            "reason",
            "tradeoff",
            "listen_for",
        )
        if not isinstance(row, dict) or any(
            not isinstance(row.get(k), str) for k in fields
        ):
            raise ValueError(
                f"proposal {index} requires text fields {', '.join(fields)}"
            )
        if any(not row[k].strip() for k in fields if k not in ("before", "after")):
            raise ValueError(f"proposal {index} has an empty label or review note")
        proposal_id = row["id"]
        if proposal_id in seen:
            raise ValueError(f"duplicate proposal ID: {proposal_id}")
        seen.add(proposal_id)
        before, after = row["before"].splitlines(), row["after"].splitlines()
        if before == after:
            raise ValueError(f"{proposal_id} has no changed lines")
        # Full context gives a single hunk. Remove the two file headers and its hunk header.
        diff = list(
            unified_diff(before, after, n=max(len(before), len(after)), lineterm="")
        )[3:]
        lines = []
        for line in diff:
            text = escape(line)
            tag = {"-": "del", "+": "ins"}.get(line[:1])
            lines.append(f"<{tag}>{text}</{tag}>" if tag else text)
        heading = " · ".join(escape(row[k]) for k in ("id", "song", "section"))
        notes = "".join(
            f"<dt>{label}</dt><dd>{escape(row[key])}</dd>"
            for label, key in (
                ("理由", "reason"),
                ("取舍", "tradeoff"),
                ("试听点", "listen_for"),
            )
        )
        diff_html = "\n".join(lines)
        articles.append(
            f"<article><h2>{heading}</h2><pre>{diff_html}</pre><dl>{notes}</dl></article>"
        )
    return (
        PAGE
        + ("\n".join(articles) or "<p>本轮没有待审改词。</p>")
        + "\n</main></html>\n"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    target = parser.parse_args().output
    temp_path = None
    try:
        html = render(json.load(sys.stdin))
        with NamedTemporaryFile(
            "w", encoding="utf-8", dir=target.parent, delete=False
        ) as temp:
            temp_path = Path(temp.name)
            temp.write(html)
        temp_path.replace(target)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")
    finally:
        if temp_path:
            temp_path.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
