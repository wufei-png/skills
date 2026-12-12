"""Optional output-local journal for serial Studio WAV batches."""

import hashlib
import json
import sqlite3
from contextlib import closing, contextmanager
from pathlib import Path


class Stop(Exception):
    pass


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def matches_file(output, cid, record):
    path = Path(record["path"])
    return (
        record["id"] == cid
        and path.parent == output
        and not path.is_symlink()
        and path.is_file()
        and sha256(path) == record["sha256"]
    )


def batch_status(output, name):
    path = output / ".suno-studio.sqlite3"
    if path.is_symlink() or not path.is_file():
        raise Stop("Missing or invalid local batch journal")
    with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as db:
        db.execute("BEGIN")
        saved = db.execute(
            "SELECT selection FROM batches WHERE name=?", (name,)
        ).fetchone()
        if not saved:
            raise Stop("Unknown batch")
        items = []
        for cid in json.loads(saved[0]):
            row = db.execute(
                "SELECT status,record FROM downloads WHERE id=?", (cid,)
            ).fetchone()
            item = {"id": cid, "status": row[0] if row else "unattempted"}
            if row:
                record = json.loads(row[1])
                for field in ("path", "sha256", "staging_directory", "counter_change"):
                    if field in record:
                        item[field] = record[field]
                if row[0] == "downloaded":
                    item["file_matches"] = matches_file(output, cid, record)
            items.append(item)
        return {"status": "local-snapshot", "batch": name, "items": items}


class Batch:
    def __init__(self, db, output, name):
        self.db = db
        self.output = output
        self.name = name

    def prepare(self, ids, counters, resume):
        self.db.executescript("""
            CREATE TABLE IF NOT EXISTS batches (
                name TEXT PRIMARY KEY, selection TEXT NOT NULL, counters TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS downloads (
                id TEXT PRIMARY KEY, batch TEXT NOT NULL, status TEXT NOT NULL, record TEXT NOT NULL
            );
        """)
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            saved = self.db.execute(
                "SELECT selection,counters FROM batches WHERE name=?", (self.name,)
            ).fetchone()
            if resume:
                if not saved:
                    raise Stop("No saved batch to resume in this output directory")
                if json.loads(saved[0]) != ids:
                    raise Stop(
                        "Selection changed. Resume with the same ordered song IDs"
                    )
                if json.loads(saved[1]) != counters:
                    raise Stop(
                        "Counters changed since the snapshot. Reconcile before proceeding"
                    )
            elif saved:
                raise Stop(
                    "Batch already exists. Use --resume with its original selection"
                )
            else:
                self.db.execute(
                    "INSERT INTO batches VALUES (?, ?, ?)",
                    (self.name, json.dumps(ids), json.dumps(counters)),
                )

        # Validate every reusable file before the first new provider call.
        remaining, reused = [], []
        for cid in ids:
            saved = self.db.execute(
                "SELECT status,record FROM downloads WHERE id=?", (cid,)
            ).fetchone()
            if not saved:
                remaining.append(cid)
                continue
            if saved[0] != "downloaded":
                raise Stop(
                    f"Unresolved attempt for {cid}. Inspect the journal and staging before any retry"
                )
            record = json.loads(saved[1])
            if not matches_file(self.output, cid, record):
                raise Stop(
                    f"Missing or changed WAV for {cid}. Reconcile the saved file"
                )
            reused.append(
                {
                    "status": "verified-existing",
                    "id": cid,
                    "path": record["path"],
                    "sha256": record["sha256"],
                }
            )
        return remaining, reused

    def reserve(self, cid, staging, counters):
        # Commit before contacting the provider. A process exit leaves a visible,
        # unresolved attempt. Another writer cannot claim the same song.
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            if self.db.execute(
                "SELECT 1 FROM downloads WHERE status='pending'"
            ).fetchone():
                raise Stop(
                    "A download is active or interrupted. Reconcile its pending record first"
                )
            if self.db.execute("SELECT 1 FROM downloads WHERE id=?", (cid,)).fetchone():
                raise Stop("Another writer claimed this song. Check the saved batch")
            self.db.execute(
                "INSERT INTO downloads VALUES (?, ?, 'pending', ?)",
                (
                    cid,
                    self.name,
                    json.dumps(
                        {"staging_directory": str(staging), "counters_before": counters}
                    ),
                ),
            )

    def finish(self, record):
        with self.db:
            saved = self.db.execute(
                "UPDATE downloads SET status=?, record=? WHERE id=? AND batch=? AND status='pending'",
                (record["status"], json.dumps(record), record["id"], self.name),
            )
            if saved.rowcount != 1:
                raise Stop("Missing pending record. Reconcile before resuming")


@contextmanager
def open_batch(output, name, resume):
    if name is None:
        yield None
        return
    path = output / ".suno-studio.sqlite3"
    if path.is_symlink() or (resume and not path.is_file()):
        raise Stop("Missing or invalid local batch journal")
    with closing(sqlite3.connect(path)) as db:
        yield Batch(db, output, name)
