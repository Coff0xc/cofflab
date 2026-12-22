#!/usr/bin/env python3
"""Parse-check docs/data/osv.json with the real osv-scanner.

The export is a wrapper ({items: [OSV record, ...]}), which
osv-scanner does not read directly. This check therefore
repackages every record into osv-scanner's offline database
layout (<cache>/osv-scalibr/<ecosystem>/all.zip, one <id>.json
per record, the same layout OSV publishes), builds a CycloneDX
probe SBOM from every affected entry that records concrete
versions, and runs `osv-scanner scan source --offline` against
that local database. A record the scanner cannot parse, an
ecosystem database it cannot load, or a probe package that
matches nothing where a match is recorded all surface here
instead of in a downstream consumer.

Exit codes: osv-scanner exits 1 when vulnerabilities are
found (expected: the probe is built from vulnerable versions);
0/1 are accepted, anything else fails. The check also fails
when fewer than half of the probe records match, which would
mean the export stopped being machine-matchable (name or
version encoding drift), not merely that a few scoped names
use percent-encoding the scanner normalizes differently.
Records without concrete versions or ranges cannot be probed
by matching; they are still packaged into the database, so
the scanner parses them on load.
"""
import argparse, collections, json, os, subprocess, sys, tempfile, zipfile
from pathlib import Path

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", default=".")
    ap.add_argument("--osv-scanner", default="osv-scanner",
                    help="path to the osv-scanner binary")
    a = ap.parse_args()
    repo = Path(a.repo)
    doc = json.loads((repo / "docs/data/osv.json").read_text())
    records = doc["items"]
    bad = []
    by_eco = collections.defaultdict(dict)
    probes = {}   # purl -> record id
    for r in records:
        if not r.get("id") or not r.get("affected"):
            bad.append(r.get("id") or "<no id>"); continue
        for aff in r["affected"]:
            pkg = aff.get("package") or {}
            if not pkg.get("ecosystem") or not pkg.get("name") or not pkg.get("purl"):
                bad.append(r["id"]); continue
            by_eco[pkg["ecosystem"]][r["id"]] = r
            for ver in aff.get("versions") or []:
                probes.setdefault(pkg["purl"], (r["id"], pkg["name"], ver))
    if bad:
        print(f"FAIL: {len(bad)} records missing id/affected/package fields: {bad[:10]}")
        return 1
    with tempfile.TemporaryDirectory(prefix="cofflab-osv-") as td:
        td = Path(td)
        for eco, recs in by_eco.items():
            d = td / "cache/osv-scalibr" / eco
            d.mkdir(parents=True)
            with zipfile.ZipFile(d / "all.zip", "w") as z:
                for rid, r in recs.items():
                    z.writestr(rid + ".json", json.dumps(r))
        comps = [{"type": "library", "name": name, "version": ver, "purl": purl}
                 for purl, (_rid, name, ver) in sorted(probes.items())]
        sbom = td / "bom.cdx.json"
        sbom.write_text(json.dumps({"bomFormat": "CycloneDX",
                                    "specVersion": "1.5", "version": 1,
                                    "components": comps}))
        out = td / "out.json"
        env = dict(os.environ,
                   OSV_SCANNER_LOCAL_DB_CACHE_DIRECTORY=str(td / "cache"))
        proc = subprocess.run(
            [a.osv_scanner, "scan", "source", "--offline",
             "--format", "json", f"--output-file={out}",
             "-L", str(sbom)],
            env=env, capture_output=True, text=True, timeout=600)
        sys.stderr.write(proc.stderr)
        if proc.returncode not in (0, 1):
            print(f"FAIL: osv-scanner exit {proc.returncode}")
            return 1
        result = json.loads(out.read_text())
    matched = set()
    for res in result.get("results", []):
        for p in res.get("packages", []):
            for v in p.get("vulnerabilities", []):
                matched.add(v["id"])
    probe_ids = {rid for rid, _n, _v in probes.values()}
    hit = probe_ids & matched
    print(f"osv records={len(records)} ecosystems="
          f"{ {e: len(r) for e, r in sorted(by_eco.items())} }")
    print(f"probe packages={len(comps)} probe records={len(probe_ids)} "
          f"matched={len(hit)} unmatched={len(probe_ids - hit)}")
    if probe_ids and len(hit) * 2 < len(probe_ids):
        print("FAIL: under half of probe records matched; export is "
              "not machine-matchable")
        return 1
    print("OK: osv-scanner parsed the export and matched the probe")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
