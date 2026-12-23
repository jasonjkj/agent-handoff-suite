#!/usr/bin/env python3
"""Stamp factory references into instance copies; check drift.

Stamp line (first line of generated file):
  > 生成物 · 源 skills/business-skill-factory/references/<name>.md @ <sha12> <YYYY-MM-DD> · 漂移以源为准

Usage:
  python stamp_refs.py stamp --src PATH --dst PATH [--date YYYY-MM-DD]
  python stamp_refs.py check --src PATH --dst PATH
  python stamp_refs.py check-pair --factory-refs DIR --instance-refs DIR

Exit 0 = ok; 1 = drift or error.
"""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
from datetime import date
from pathlib import Path

STAMP_RE = re.compile(
    r"^>\s*生成物\s*·\s*源\s+(?P<rel>\S+)\s+@\s+(?P<sha>[0-9a-f]{12})\s+(?P<day>\d{4}-\d{2}-\d{2})\s*·\s*漂移以源为准\s*$"
)

FACTORY_REL_PREFIX = "skills/business-skill-factory/references/"


def sha12_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()[:12]


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def strip_existing_stamp(text: str) -> str:
    lines = text.splitlines(keepends=True)
    if not lines:
        return text
    first = lines[0].lstrip("\ufeff")
    if STAMP_RE.match(first.rstrip("\r\n")):
        rest = lines[1:]
        if rest and rest[0].strip() == "":
            rest = rest[1:]
        return "".join(rest)
    return text


def make_stamp(rel: str, sha: str, day: str) -> str:
    return f"> 生成物 · 源 {rel} @ {sha} {day} · 漂移以源为准\n\n"


def cmd_stamp(src: Path, dst: Path, day: str | None, rel: str | None) -> int:
    if not src.is_file():
        print(f"error: source not found: {src}", file=sys.stderr)
        return 1
    body = strip_existing_stamp(read_text(src))
    raw = body.encode("utf-8")
    sha = sha12_bytes(raw)
    if rel is None:
        rel = FACTORY_REL_PREFIX + src.name
    stamp_day = day or date.today().isoformat()
    write_text(dst, make_stamp(rel, sha, stamp_day) + body)
    print(f"stamped {dst} <- {rel} @{sha} {stamp_day}")
    return 0


def parse_stamp(dst_text: str) -> tuple[str, str, str] | None:
    lines = dst_text.splitlines()
    if not lines:
        return None
    m = STAMP_RE.match(lines[0].lstrip("\ufeff").strip())
    if not m:
        return None
    return m.group("rel"), m.group("sha"), m.group("day")


def cmd_check(src: Path, dst: Path, rel: str | None = None) -> int:
    if not src.is_file():
        print(f"error: source not found: {src}", file=sys.stderr)
        return 1
    if not dst.is_file():
        print(f"error: dest not found: {dst}", file=sys.stderr)
        return 1
    src_body = strip_existing_stamp(read_text(src))
    expect = sha12_bytes(src_body.encode("utf-8"))
    parsed = parse_stamp(read_text(dst))
    if parsed is None:
        print(f"DRIFT {dst}: missing or invalid stamp header")
        return 1
    got_rel, got_sha, _day = parsed
    expect_rel = rel if rel is not None else FACTORY_REL_PREFIX + src.name
    if got_rel != expect_rel:
        print(f"DRIFT {dst}: rel={got_rel} expected={expect_rel}")
        return 1
    if got_sha != expect:
        print(f"DRIFT {dst}: stamp={got_sha} source={expect}")
        return 1
    # body after stamp should match source body
    dst_body = strip_existing_stamp(read_text(dst))
    if dst_body != src_body:
        print(f"DRIFT {dst}: body differs from source (stamp sha matched — unexpected)")
        return 1
    print(f"ok {dst} @{got_sha}")
    return 0


def cmd_check_pair(factory_refs: Path, instance_refs: Path) -> int:
    names = ("docs-record-crud.md", "suite-and-process.md")
    rc = 0
    for name in names:
        src = factory_refs / name
        dst = instance_refs / name
        if not dst.is_file():
            print(f"skip missing instance file: {dst}")
            continue
        if cmd_check(src, dst) != 0:
            rc = 1
    return rc


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("stamp", help="write stamped copy")
    s.add_argument("--src", type=Path, required=True)
    s.add_argument("--dst", type=Path, required=True)
    s.add_argument("--date", default=None, help="YYYY-MM-DD (default today)")
    s.add_argument("--rel", default=None, help="source path shown in stamp")

    c = sub.add_parser("check", help="compare one pair")
    c.add_argument("--src", type=Path, required=True)
    c.add_argument("--dst", type=Path, required=True)
    c.add_argument("--rel", default=None, help="source path shown in stamp (default: factory prefix + src name)")

    cp = sub.add_parser("check-pair", help="check both factory refs into instance refs")
    cp.add_argument("--factory-refs", type=Path, required=True)
    cp.add_argument("--instance-refs", type=Path, required=True)

    args = p.parse_args(argv)
    if args.cmd == "stamp":
        return cmd_stamp(args.src, args.dst, args.date, args.rel)
    if args.cmd == "check":
        return cmd_check(args.src, args.dst, args.rel)
    if args.cmd == "check-pair":
        return cmd_check_pair(args.factory_refs, args.instance_refs)
    return 1


if __name__ == "__main__":
    sys.exit(main())
