#!/usr/bin/env python3
"""Plan or create a local Suno archive from per-clip folders, or verify an existing archive."""

import argparse
import hashlib
import json
import os
import shutil
import unicodedata
from collections import defaultdict
from pathlib import Path
from uuid import UUID

AUDIO = {".mp3", ".wav", ".flac", ".m4a", ".ogg", ".opus", ".aiff"}
COVER = {".jpg", ".jpeg", ".png", ".webp"}
LYRICS = {".md", ".txt", ".lrc"}
SCHEMA = "suno-archive-organizer.v1"


def digest(source):
    if isinstance(source, bytes):
        return hashlib.sha256(source).hexdigest()
    with source.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def json_object(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    require(isinstance(data, dict), f"Expected a JSON object in {path.name}")
    return data


def staging_entries(root, legacy):
    require(root.is_dir(), "Expected a staging directory")
    if legacy:
        # Existing v1 archives may also contain unrelated full-length masters.
        for bucket in ("Liked", "Other"):
            start = root / bucket
            require(not start.is_symlink(), "Unexpected symlink in archive")
            if not start.exists():
                continue
            for current, dirs, files in os.walk(start, onerror=raise_error):
                require(
                    not any((Path(current) / d).is_symlink() for d in dirs),
                    "Unexpected symlink in archive",
                )
                if "metadata.json" in files:
                    yield Path(current)
                else:
                    for name in files:
                        item = Path(current) / name
                        if item.suffix.lower() in AUDIO:
                            raise ValueError(f"Missing legacy metadata in {current}")
                        if item.suffix.lower() in COVER:
                            require(
                                item.is_file()
                                and not item.is_symlink()
                                and item.stat().st_size,
                                "Invalid shared artwork",
                            )
                            yield item
        return
    for item in sorted(root.iterdir()):
        if item.name.startswith("."):
            continue
        require(
            item.is_dir() and not item.is_symlink(),
            f"Expected a clip directory at {item}",
        )
        yield item


def raise_error(error):
    raise error


def clip_files(folder):
    files = {}
    for p in folder.iterdir():
        if p.name.startswith("."):
            continue
        require(
            p.is_file() and not p.is_symlink(), f"Expected regular files in {folder}"
        )
        suffix = p.suffix.lower()
        kind = next(
            (
                name
                for name, exts in (
                    ("metadata", {".json"}),
                    ("audio", AUDIO),
                    ("cover", COVER),
                    ("lyrics", LYRICS),
                )
                if suffix in exts
            ),
            None,
        )
        require(
            kind and kind not in files, f"Unsupported or ambiguous asset in {folder}"
        )
        require(kind == "lyrics" or p.stat().st_size, f"Empty asset in {folder}")
        files[kind] = p
    require("metadata" in files and "audio" in files, f"Incomplete clip in {folder}")
    return files


def optional_text(data, key):
    value = data.get(key)
    require(value is None or isinstance(value, str), f"Expected text for {key}")
    return value


def add_asset(sources, src):
    extension = ".txt" if isinstance(src, bytes) else src.suffix.lower()
    key = digest(src) + extension
    sources.setdefault(key, src)
    return key


def build(root, legacy):
    sources, clips, artwork = {}, {}, {}
    originals = {}
    masters = root / "originals-full"
    if legacy and masters.exists():
        require(
            masters.is_dir() and not masters.is_symlink(), "Invalid originals directory"
        )
        for master in masters.iterdir():
            if master.suffix.lower() in AUDIO:
                require(
                    master.is_file() and not master.is_symlink(),
                    "Expected a regular original",
                )
                originals[digest(master)] = master
    groups = defaultdict(list)
    for folder in staging_entries(root, legacy):
        if folder.is_file():
            # Preserve shared artwork without guessing which versions use it.
            artwork[folder.relative_to(root).as_posix()] = add_asset(sources, folder)
            continue
        files = clip_files(folder)
        data = json_object(files.pop("metadata"))
        if legacy:
            require(
                data.get("schema_version") == "suno-archive.v1", "Expected a v1 archive"
            )
            raw = data.get("suno_raw")
            classification = data.get("classification")
            require(
                isinstance(raw, dict) and isinstance(classification, dict),
                "Incomplete archive metadata",
            )
            album = optional_text(classification, "album_name")
            work = optional_text(classification, "song_group_title")
        else:
            raw = data
            album = optional_text(raw, "album")
            work = optional_text(raw, "work")
        cid = str(UUID(str(raw.get("id"))))
        require(cid not in clips, f"Duplicate clip ID {cid}")
        title = optional_text(raw, "title")
        meta = raw.get("metadata") or {}
        require(isinstance(meta, dict), "Invalid clip metadata")
        liked = raw.get("is_liked")
        selected = raw.get("release_candidate")
        require(
            all(v is None or type(v) is bool for v in (liked, selected)),
            "Invalid like or candidate flag",
        )
        lyrics = optional_text(meta, "prompt")
        if "lyrics" not in files and lyrics is not None:
            files["lyrics"] = lyrics.encode("utf-8")

        assets = {kind: add_asset(sources, src) for kind, src in files.items()}
        if legacy:
            audio = data.get("audio")
            origin = data.get("source")
            require(
                isinstance(origin, dict) and origin.get("song_id") == raw["id"],
                "Legacy clip ID mismatch",
            )
            require(
                isinstance(audio, dict) and isinstance(audio.get("sha256"), str),
                "Missing legacy audio checksum",
            )
            old_hash = audio["sha256"]
            if old_hash != assets["audio"][:64]:
                require(
                    old_hash in originals,
                    f"Legacy audio checksum mismatch for {cid}, original unavailable",
                )
                original = originals[old_hash]
                key = old_hash + original.suffix.lower()
                sources.setdefault(key, original)
                assets["original_audio"] = key
        clips[cid] = {
            "title": title,
            "created_at": optional_text(raw, "created_at"),
            "album": album,
            "liked": liked,
            "release_candidate": selected,
            "model": optional_text(raw, "model_name"),
            "styles": optional_text(meta, "tags"),
            "exclude": optional_text(meta, "negative_tags"),
            "assets": assets,
        }
        label = (work or title or "").strip() or cid
        label = " ".join(unicodedata.normalize("NFKC", label).casefold().split())
        groups[(album or "", label)].append(cid)

    require(clips, "No clips found")
    if legacy and (root / "manifest.json").exists():
        index = root / "manifest.json"
        require(not index.is_symlink(), "Unexpected manifest symlink")
        songs = json_object(index).get("songs")
        require(
            isinstance(songs, list) and len(songs) == len(clips),
            "Legacy manifest size mismatch",
        )
        expected = {s["id"]: s["sha256"] for s in songs}
        actual = {
            cid: item["assets"].get("original_audio", item["assets"]["audio"])[:64]
            for cid, item in clips.items()
        }
        require(expected == actual, "Legacy manifest and clip folders disagree")
    index = []
    for (album, label), ids in sorted(groups.items()):
        variants = sorted(ids, key=lambda key: (clips[key]["created_at"] or "", key))
        index.append({"album": album or None, "work": label, "variants": variants})
    manifest = {
        "schema": SCHEMA,
        "clips": clips,
        "shared_artwork": artwork,
        "groups": index,
        "release_candidates": sorted(
            k for k, v in clips.items() if v["release_candidate"]
        ),
    }
    return manifest, sources


def summary(manifest):
    audio = [c["assets"]["audio"] for c in manifest["clips"].values()]
    return {
        "clips": len(audio),
        "groups": len(manifest["groups"]),
        "duplicate_audio": len(audio) - len(set(audio)),
        "shared_artwork": len(manifest["shared_artwork"]),
        "clip_covers": sum("cover" in c["assets"] for c in manifest["clips"].values()),
        "lyric_files": sum("lyrics" in c["assets"] for c in manifest["clips"].values()),
        "alternate_originals": sum(
            "original_audio" in c["assets"] for c in manifest["clips"].values()
        ),
        "release_candidates": len(manifest["release_candidates"]),
    }


def verify(root):
    index = root / "manifest.json"
    check = root / "manifest.sha256"
    objects = root / "objects"
    require(
        not any(p.is_symlink() for p in (index, check, objects)), "Unexpected symlink"
    )
    require(check.read_text().strip() == digest(index), "Manifest checksum mismatch")
    manifest = json_object(index)
    require(
        manifest.get("schema") == SCHEMA
        and isinstance(manifest.get("clips"), dict)
        and manifest["clips"],
        "Invalid archive manifest",
    )
    expected = set()
    extensions = {
        "audio": AUDIO,
        "original_audio": AUDIO,
        "cover": COVER,
        "lyrics": LYRICS,
    }

    def expect(key, kind):
        require(
            isinstance(key, str)
            and Path(key).name == key
            and Path(key).suffix in extensions[kind],
            "Invalid asset name",
        )
        expected.add(key)

    require(isinstance(manifest.get("shared_artwork"), dict), "Invalid artwork index")
    for key in manifest["shared_artwork"].values():
        expect(key, "cover")
    for clip in manifest["clips"].values():
        assets = clip["assets"]
        require(
            isinstance(assets, dict) and "audio" in assets, "Missing audio reference"
        )
        for kind, key in assets.items():
            expect(key, kind)
    require(
        {p.name for p in objects.iterdir()} == expected, "Missing or unexpected objects"
    )
    for key in sorted(expected):
        path = objects / key
        require(
            path.is_file() and not path.is_symlink() and digest(path) == path.stem,
            "Asset checksum mismatch",
        )
    return summary(manifest)


def write(root, manifest, sources):
    root.mkdir(mode=0o700, parents=True, exist_ok=False)
    objects = root / "objects"
    objects.mkdir()
    for key, source in sources.items():
        target = objects / key
        with target.open("xb") as stream:
            if isinstance(source, bytes):
                stream.write(source)
            else:
                with source.open("rb") as incoming:
                    shutil.copyfileobj(incoming, stream)
    index = root / "manifest.json"
    with index.open("x", encoding="utf-8") as stream:
        json.dump(manifest, stream, ensure_ascii=False, sort_keys=True, indent=2)
        stream.write("\n")
    with (root / "manifest.sha256").open("x") as stream:
        stream.write(digest(index) + "\n")
    return verify(root)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="staging folder or archive to verify")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--write", type=Path, metavar="NEW_DIRECTORY")
    group.add_argument("--verify", action="store_true")
    parser.add_argument(
        "--legacy", action="store_true", help="read a suno-archive.v1 Liked/Other tree"
    )
    args = parser.parse_args()
    try:
        if args.verify:
            require(not args.legacy, "--legacy applies only to input staging")
            report = {"status": "verified", **verify(args.source)}
        else:
            manifest, sources = build(args.source, args.legacy)
            if args.write:
                require(
                    not args.write.resolve().is_relative_to(args.source.resolve()),
                    "Choose a destination outside the source",
                )
                report = {
                    "status": "written-and-verified",
                    **write(args.write, manifest, sources),
                }
            else:
                report = {
                    "status": "planned",
                    **summary(manifest),
                    "unique_assets": len(sources),
                }
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(str(error))
    print(json.dumps(report))


if __name__ == "__main__":
    main()
