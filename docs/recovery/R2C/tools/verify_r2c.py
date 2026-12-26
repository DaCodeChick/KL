#!/usr/bin/env python3
"""Deterministic verification for Phase R2C.

Checks: pre-existing integrity baselines, R2C artifact hashes,
candidate inventory, retrieval-log accounting, ambiguity matrix
(60 rows, exclusive totals), distribution inventory (13 exact
filenames), and R2C-only modification scope.

Usage: python3 verify_r2c.py
"""
import hashlib, json, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
R2C = ROOT / "docs/recovery/R2C"
FAILURES = []

def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")
    if not ok:
        FAILURES.append(name)

def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

def check_manifest(name, manifest, base):
    ok, bad = True, []
    for line in pathlib.Path(manifest).read_text().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        h, rel = line.split(None, 1)
        p = pathlib.Path(base) / rel.strip()
        if not p.exists() or sha(p) != h:
            ok, bad = False, bad + [rel]
    check(name, ok, f"BAD={bad}" if bad else "")

def main():
    r2 = ROOT / "docs/recovery/R2"
    check_manifest("original 26 historical sources",
                   ROOT / "docs/research/remediation/R1D/historical-corpus-sha256.txt",
                   pathlib.Path.home() / "Documents/GitHub/KL-old")
    check_manifest("R2 raw 26", r2 / "manifests/RAW-SHA256.txt", r2)
    check_manifest("R2 derived 54", r2 / "manifests/DERIVED-SHA256.txt", r2)
    check_manifest("46 immutable inputs", r2 / "remediation/R2B/immutable-inputs-sha256.txt", ROOT)
    r = subprocess.run(["python3", "docs/recovery/R2/remediation/R2B.1/tools/verify_r2b1.py"],
                       cwd=ROOT, capture_output=True, text=True)
    check("verify_r2b1.py", r.returncode == 0 and "ALL CHECKS PASS" in r.stdout)
    check_manifest("R2C raw 1", R2C / "manifests/RAW-SHA256.txt", R2C)
    check_manifest("R2C derived 1", R2C / "manifests/DERIVED-SHA256.txt", R2C)
    check("quarantine empty inventory",
          "No quarantined artifacts" in (R2C / "manifests/QUARANTINE-SHA256.txt").read_text())

    src = json.loads((R2C / "manifests/SOURCE-MANIFEST.json").read_text())
    ids = [c["candidate_id"] for c in src["candidates"]]
    check("candidate identifiers sequential", ids == ["R2C-S001"], str(ids))
    check("no primary candidates", all(c["provenance_classification"].startswith("SECONDARY") for c in src["candidates"]))

    rows = [json.loads(l) for l in (R2C / "manifests/RETRIEVAL-LOG.jsonl").read_text().splitlines() if l.strip()]
    check("retrieval log non-empty", len(rows) > 0, f"{len(rows)} operations")
    check("retrieval log unique operation ids", len({r["operation_id"] for r in rows}) == len(rows))
    check("stored bytes accounted", sum(r["stored_artifact_bytes"] or 0 for r in rows) == 8206)

    dist = json.loads((R2C / "manifests/DISTRIBUTION-INVENTORY.json").read_text())
    check("13 exact distribution filenames", len(dist["distributions"]) == 13)
    check("a-series use underscores", all("_MSWin.zip" in d["filename"] for d in dist["distributions"] if d["filename"].startswith("HaxialCompiler_a")))

    m = json.loads((R2C / "derived/inventories/ambiguity-matrix.json").read_text())
    check("ambiguity matrix exactly 60 rows", len(m["rows"]) == 60 and len({r["am_id"] for r in m["rows"]}) == 60)
    check("ambiguity totals", all(r["primary_impact"] == "NO NEW EVIDENCE" for r in m["rows"]))

    status = subprocess.run(["git", "status", "--porcelain"], cwd=ROOT, capture_output=True, text=True).stdout
    outside = [l for l in status.splitlines() if l.strip() and "docs/recovery/R2C/" not in l]
    check("modifications confined to R2C", not outside, f"outside={outside[:3]}" if outside else "")
    print("\n" + ("ALL CHECKS PASS" if not FAILURES else f"FAILURES: {FAILURES}"))
    return 1 if FAILURES else 0

if __name__ == "__main__":
    sys.exit(main())
