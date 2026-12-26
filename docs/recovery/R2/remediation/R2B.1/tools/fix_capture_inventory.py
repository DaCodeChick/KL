#!/usr/bin/env python3
"""R2B.1 F011 capture-association correction for CAPTURE-INVENTORY.json.

Reassigns candidate_id / candidate_ids only when BOTH the original
historical URL and the embedded (effective) capture_timestamp of a
candidate match a CDX capture. URL-only association (the original
build_manifests.py behaviour) assigned every capture of a URL to one
candidate, overwriting R2-S004 with R2-S005 and R2-S006 with R2-S007
and assigning all four kre/ captures to R2-S024.

The ExampleProgram capture (20080604082514) is shared by two raw
artifacts, the playback wrap R2-S004 and the id_ raw R2-S005, so
candidate_ids lists both; candidate_id retains the first match.

Usage:
    python3 fix_capture_inventory.py [--root DIR]
        --root defaults to docs/recovery/R2 (relative to the KL root).
        With --root, reads <root>/manifests/SOURCE-MANIFEST.json and
        rewrites <root>/manifests/CAPTURE-INVENTORY.json in place.
    python3 fix_capture_inventory.py --self-test
        Runs the same logic on an isolated fixture inside a temporary
        directory under this script's directory and removes it.

Offline only. No CDX or Wayback access. Raw artifacts untouched.
"""
import argparse
import json
import pathlib
import shutil
import sys
import tempfile


def associate(candidates, captures):
    """Return captures with candidate_ids / candidate_id added."""
    by_capture = {}
    for c in candidates:
        by_capture.setdefault(
            (c["original_historical_url"], c["capture_timestamp"]),
            []).append(c["candidate_id"])
    out = []
    for v in captures:
        ids = by_capture.get((v["original"], v["timestamp"]), [])
        nv = dict(v)
        nv["candidate_ids"] = ids
        nv["candidate_id"] = ids[0] if ids else None
        out.append(nv)
    return out


def fix(root):
    man = pathlib.Path(root) / "manifests"
    sm = json.loads((man / "SOURCE-MANIFEST.json").read_text())
    ci = json.loads((man / "CAPTURE-INVENTORY.json").read_text())
    ci["captures"] = associate(sm["candidates"], ci["captures"])
    (man / "CAPTURE-INVENTORY.json").write_text(
        json.dumps(ci, indent=1) + "\n")
    return ci


def self_test():
    here = pathlib.Path(__file__).resolve().parent
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="r2b1-fixture-", dir=here))
    try:
        man = tmp / "manifests"
        man.mkdir(parents=True)
        (man / "SOURCE-MANIFEST.json").write_text(json.dumps({
            "candidates": [
                {"candidate_id": "R2-S003",
                 "original_historical_url": "http://x/MFile.html",
                 "capture_timestamp": "20080605011111"},
                {"candidate_id": "R2-S004",
                 "original_historical_url": "http://x/ExampleProgram.kl.txt",
                 "capture_timestamp": "20080604082514"},
                {"candidate_id": "R2-S005",
                 "original_historical_url": "http://x/ExampleProgram.kl.txt",
                 "capture_timestamp": "20080604082514"},
                {"candidate_id": "R2-S024",
                 "original_historical_url": "http://x/kre/",
                 "capture_timestamp": "20071216052145"},
            ]}))
        (man / "CAPTURE-INVENTORY.json").write_text(json.dumps({
            "captures": [
                {"timestamp": "20080605011111", "original": "http://x/MFile.html"},
                {"timestamp": "20080605011122", "original": "http://x/MFile.html"},
                {"timestamp": "20080604082514", "original": "http://x/ExampleProgram.kl.txt"},
                {"timestamp": "20071115181625", "original": "http://x/kre/"},
                {"timestamp": "20071216052145", "original": "http://x/kre/"},
                {"timestamp": "20080215000452", "original": "http://x/kre/"},
            ]}))
        ci = fix(tmp)
        by_ts = {c["timestamp"]: c for c in ci["captures"]}
        assert by_ts["20080605011111"]["candidate_ids"] == ["R2-S003"]
        assert by_ts["20080605011122"]["candidate_id"] is None, "requested ts is not a capture"
        assert by_ts["20080604082514"]["candidate_ids"] == ["R2-S004", "R2-S005"]
        assert by_ts["20071115181625"]["candidate_id"] is None
        assert by_ts["20071216052145"]["candidate_ids"] == ["R2-S024"]
        assert by_ts["20080215000452"]["candidate_id"] is None
        print("fixture self-test OK: 6 captures, 4 assigned correctly, 2 null")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="docs/recovery/R2")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args(argv)
    if args.self_test:
        self_test()
        return 0
    ci = fix(args.root)
    assigned = [c for c in ci["captures"] if c.get("candidate_ids")]
    print(f"CAPTURE-INVENTORY: {len(ci['captures'])} captures, "
          f"{len(assigned)} with candidate_ids")
    return 0


if __name__ == "__main__":
    sys.exit(main())
