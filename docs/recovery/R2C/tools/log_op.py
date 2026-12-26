#!/usr/bin/env python3
"""Append one operation record to the R2C retrieval log.

Usage:
  python3 log_op.py --type SEARCH --target "HaxialCompiler_a15_MSWin.zip" \
      --request "HaxialCompiler_a15_MSWin.zip" --outcome NO_RELEVANT_RESULT \
      --status 200 --bytes 0 --note "..."
  python3 log_op.py --type GET --target R2C-S001 --request URL ...

The log is append-only. Records are JSON lines; the caller supplies
measured values only. Unknown values are recorded as null.
"""
import argparse, json, pathlib, uuid
from datetime import datetime, timezone

LOG = pathlib.Path(__file__).resolve().parents[1] / "manifests" / "RETRIEVAL-LOG.jsonl"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--type", required=True)
    ap.add_argument("--target", required=True)
    ap.add_argument("--request", required=True)
    ap.add_argument("--outcome", required=True)
    ap.add_argument("--status", type=int, default=None)
    ap.add_argument("--bytes", type=int, default=None, help="transferred response-body bytes, if measurable")
    ap.add_argument("--stored-bytes", type=int, default=None)
    ap.add_argument("--candidate", default=None)
    ap.add_argument("--retry-of", default=None)
    ap.add_argument("--note", default="")
    ap.add_argument("--final-url", default=None)
    a = ap.parse_args()
    rec = {
        "operation_id": "R2C-OP-" + uuid.uuid4().hex[:12],
        "utc_timestamp": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "operation_type": a.type,
        "recovery_target": a.target,
        "requested_url_or_query": a.request,
        "http_method": "GET" if a.type in ("GET", "HEAD", "CDX") else None,
        "http_status": a.status,
        "final_response_url": a.final_url,
        "transferred_response_body_bytes": a.bytes,
        "stored_artifact_bytes": a.stored_bytes,
        "retry_of": a.retry_of,
        "outcome": a.outcome,
        "candidate_id": a.candidate,
        "accounting_limitations": "Web-search and fetch-tool responses do not expose raw transferred byte counts; byte fields are null unless measured locally.",
        "note": a.note,
    }
    with LOG.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(rec) + "\n")
    print(rec["operation_id"], a.outcome)

if __name__ == "__main__":
    main()
