#!/usr/bin/env python3
"""Pinned generator/checker toolchain versions.

The catalog generator (gen_catalog.py + catalog_json.py) and the local
layout checker (check_layout.py) live outside the repo; CI re-implements
their rules inline. tools/TOOLCHAIN.json pins the expected sha256 of
each external copy so local regen and CI cannot silently drift apart.

Usage:
  python3 tools/check_toolchain.py                 # manifest sanity (CI)
  python3 tools/check_toolchain.py --local-dir DIR # verify local copies
A hash mismatch is a hard error: update the tool and the pin together,
in the same commit, after re-running the full validation suite.
"""
import argparse, hashlib, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--local-dir", help="directory holding external tool copies")
    args = ap.parse_args()
    manifest = json.loads((ROOT / "tools/TOOLCHAIN.json").read_text())
    errors = []
    for name, pin in manifest["tools"].items():
        if len(pin.get("sha256", "")) != 64:
            errors.append(f"{name}: bad sha256 pin")
        if pin.get("location") == "repo":
            p = ROOT / pin["path"]
            if not p.is_file():
                errors.append(f"{name}: missing {pin['path']}")
            elif hashlib.sha256(p.read_bytes()).hexdigest() != pin["sha256"]:
                errors.append(f"{name}: repo copy hash != pin (update pin with the change)")
        elif args.local_dir:
            p = Path(args.local_dir) / name
            if not p.is_file():
                errors.append(f"{name}: not found in {args.local_dir}")
            elif hashlib.sha256(p.read_bytes()).hexdigest() != pin["sha256"]:
                errors.append(f"{name}: local copy hash != pin "
                              f"(local regen and CI rules may have drifted)")
    if errors:
        print("\n".join(errors)); return 1
    print(f"OK toolchain pin {manifest['toolchain_version']} "
          f"({len(manifest['tools'])} tools)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
