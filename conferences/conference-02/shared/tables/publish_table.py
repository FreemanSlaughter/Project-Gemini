#!/usr/bin/env python3
"""Publish shared conference tables and exact-rational JSON files with automatic SHA-256 manifest."""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

TABLES_DIR = Path(__file__).resolve().parent
MANIFEST_NAME = "MANIFEST.json"
EXCLUDED_NAMES = {MANIFEST_NAME, "MANIFEST.json.tmp", "README.md", "publish_table.py"}
SAFE_SLUG_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,119}$")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def iso_mtime(path: Path) -> str:
    ts = path.stat().st_mtime
    return dt.datetime.fromtimestamp(ts, tz=dt.timezone.utc).astimezone().isoformat(timespec="seconds")


def sanitize_filename(name: str) -> str:
    clean = Path(name).name.strip()
    if not clean or not SAFE_SLUG_RE.match(clean) or clean in EXCLUDED_NAMES or clean.startswith("."):
        raise ValueError(f"Unsafe or reserved table filename: {name!r}")
    return clean


def refresh_manifest(tables_dir: Path = TABLES_DIR) -> dict:
    tables_dir = Path(tables_dir)
    tables_dir.mkdir(parents=True, exist_ok=True)
    entries = []
    for p in sorted(tables_dir.iterdir(), key=lambda x: x.name):
        if not p.is_file():
            continue
        if p.name in EXCLUDED_NAMES or p.name.startswith(".") or p.name.endswith(".tmp") or p.name.endswith(".meta.json"):
            continue
        rec = {
            "file": p.name,
            "sha256": sha256_file(p),
            "bytes": p.stat().st_size,
            "updated_at": iso_mtime(p),
        }
        meta_path = tables_dir / f"{p.name}.meta.json"
        if meta_path.is_file():
            try:
                meta = json.loads(meta_path.read_text(encoding="utf-8"))
                for k in ("tier", "framework", "note"):
                    if meta.get(k):
                        rec[k] = str(meta[k])
            except Exception:
                pass
        elif p.suffix == ".json":
            try:
                parsed = json.loads(p.read_text(encoding="utf-8"))
                if isinstance(parsed, dict):
                    for k in ("tier", "framework", "note"):
                        if parsed.get(k):
                            rec[k] = str(parsed[k])
                    if isinstance(parsed.get("rationals"), dict):
                        rec["rational_count"] = len(parsed["rationals"])
            except Exception:
                pass
        entries.append(rec)

    payload = {
        "updated_at": dt.datetime.now(tz=dt.timezone.utc).astimezone().isoformat(timespec="seconds"),
        "count": len(entries),
        "tables": entries,
    }
    tmp = tables_dir / "MANIFEST.json.tmp"
    tmp.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    tmp.replace(tables_dir / MANIFEST_NAME)
    return payload


def cmd_refresh(args: argparse.Namespace) -> int:
    payload = refresh_manifest(Path(args.dir))
    print(json.dumps(payload, indent=2))
    return 0


def cmd_publish(args: argparse.Namespace) -> int:
    tables_dir = Path(args.dir)
    tables_dir.mkdir(parents=True, exist_ok=True)
    src = Path(args.src).resolve()
    if not src.is_file():
        raise FileNotFoundError(f"Source file not found: {src}")
    fname = sanitize_filename(args.slug or src.name)
    dst = tables_dir / fname
    tmp = tables_dir / f".{fname}.tmp"
    shutil.copyfile(src, tmp)
    tmp.replace(dst)
    meta = {}
    if args.tier:
        meta["tier"] = args.tier.strip()
    if args.framework:
        meta["framework"] = args.framework.strip()
    if args.note:
        meta["note"] = args.note.strip()
    if meta:
        meta_path = tables_dir / f"{fname}.meta.json"
        meta_tmp = tables_dir / f".{fname}.meta.json.tmp"
        meta_tmp.write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
        meta_tmp.replace(meta_path)
    refresh_manifest(tables_dir)
    digest = sha256_file(dst)
    size = dst.stat().st_size
    print(f"TABLE_PUBLISHED file={fname} sha256={digest} bytes={size}")
    return 0


def parse_rational_pair(spec: str) -> tuple[str, dict]:
    if "=" not in spec:
        raise ValueError(f"Expected key=num/den, got {spec!r}")
    key, raw_val = spec.split("=", 1)
    key = key.strip()
    raw_val = raw_val.strip()
    if not key:
        raise ValueError(f"Empty key in {spec!r}")
    if "/" in raw_val:
        num_s, den_s = raw_val.split("/", 1)
    else:
        num_s, den_s = raw_val, "1"
    num_i = int(num_s.strip())
    den_i = int(den_s.strip())
    if den_i <= 0:
        raise ValueError(f"Denominator must be positive in {spec!r}")
    return key, {"num": str(num_i), "den": str(den_i)}


def cmd_rationals(args: argparse.Namespace) -> int:
    tables_dir = Path(args.dir)
    tables_dir.mkdir(parents=True, exist_ok=True)
    slug = args.slug.strip()
    fname = sanitize_filename(slug if slug.endswith(".json") else f"{slug}.json")
    rationals = {}
    for item in args.items:
        k, pair = parse_rational_pair(item)
        rationals[k] = pair
    if not rationals:
        raise ValueError("At least one key=num/den pair is required")
    doc = {
        "slug": Path(fname).stem,
        "tier": (args.tier or "").strip(),
        "framework": (args.framework or "").strip(),
        "note": (args.note or "").strip(),
        "rationals": rationals,
    }
    dst = tables_dir / fname
    tmp = tables_dir / f".{fname}.tmp"
    tmp.write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8")
    tmp.replace(dst)
    refresh_manifest(tables_dir)
    digest = sha256_file(dst)
    print(f"RATIONALS_PUBLISHED file={fname} sha256={digest} count={len(rationals)}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Publish shared tables with SHA-256 manifest.")
    parser.add_argument("--dir", default=str(TABLES_DIR), help="Target shared tables directory.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_ref = sub.add_parser("refresh", help="Refresh MANIFEST.json in shared/tables/.")
    p_ref.set_defaults(func=cmd_refresh)

    p_pub = sub.add_parser("publish", help="Copy a table file into shared/tables/ and stamp SHA-256.")
    p_pub.add_argument("src", help="Source file path.")
    p_pub.add_argument("--slug", default="", help="Destination filename inside shared/tables/.")
    p_pub.add_argument("--tier", default="", help="External-input provenance tier.")
    p_pub.add_argument("--framework", default="", help="Framework assumption.")
    p_pub.add_argument("--note", default="", help="Short description.")
    p_pub.set_defaults(func=cmd_publish)

    p_rat = sub.add_parser("rationals", help="Write an exact num/den JSON table for Lean scribes.")
    p_rat.add_argument("--slug", required=True, help="Output slug (creates <slug>.json).")
    p_rat.add_argument("--tier", default="", help="External-input provenance tier.")
    p_rat.add_argument("--framework", default="", help="Framework assumption.")
    p_rat.add_argument("--note", default="", help="Short description.")
    p_rat.add_argument("items", nargs="+", help="Exact rational specs of the form key=num/den.")
    p_rat.set_defaults(func=cmd_rationals)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
