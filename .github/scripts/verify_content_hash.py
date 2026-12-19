#!/usr/bin/env python3
"""Verify every source snapshot's content_sha256 seal.

content_sha256 in a source's SOURCE.yaml is the dir_hash of the source
directory: sha256 over its content files (excluding SOURCE.yaml itself
and __pycache__/*.pyc), in sorted relative-path order, feeding
relpath + NUL + raw bytes + NUL per file. Same algorithm as the local
content_hash.py used at ingestion time.

Why this runs in CI: on 2026-12-18 a clean-checkout audit found 41
sources whose recorded hash did not match the published tree (hashes
computed over CRLF working-tree bytes that git normalized to LF, and
snapshot files swallowed by unanchored .gitignore patterns). The local
clone verified clean, so only a fresh checkout exposed it. This step
makes that class of drift a red CI instead of a manual audit finding.

Exit 1 and name every mismatching source; exit 0 when all match.
"""

import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HASH_RE = re.compile(r"^content_sha256:\s*['\"]?([0-9a-f]{64})['\"]?\s*$", re.M)


def dir_hash(src: Path) -> str:
    h = hashlib.sha256()
    files = []
    for p in src.rglob("*"):
        if p.is_symlink():
            raise ValueError(f"{src}: symlink found, refusing to hash: {p}")
        if p.is_file():
            if "__pycache__" in p.relative_to(src).parts or p.suffix == ".pyc":
                continue
            files.append(p)
    for p in sorted(files, key=lambda x: x.relative_to(src).as_posix()):
        rel = p.relative_to(src).as_posix()
        if rel == "SOURCE.yaml":
            continue
        h.update(rel.encode("utf-8"))
        h.update(b"\x00")
        h.update(p.read_bytes())
        h.update(b"\x00")
    return h.hexdigest()


def main() -> int:
    targets = sorted(ROOT.glob("entries/**/sources/*/SOURCE.yaml"))
    errors = 0
    for sy in targets:
        m = HASH_RE.search(sy.read_text(encoding="utf-8"))
        rel = sy.parent.relative_to(ROOT).as_posix()
        if not m:
            print(f"MISSING content_sha256: {rel}")
            errors += 1
            continue
        want = dir_hash(sy.parent)
        if m.group(1) != want:
            print(f"MISMATCH {rel}: recorded {m.group(1)[:12]}... "
                  f"recomputed {want[:12]}...")
            errors += 1
    print(f"content_hash: {len(targets)} sources, {errors} errors")
    if errors:
        print("Fix: restore any snapshot files missing from the tree, or "
              "recompute content_sha256 over the published (LF) tree. "
              "Do not edit snapshot files to match a stale hash.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
