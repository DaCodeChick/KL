#!/usr/bin/env python3
"""Phase R2 bounded historical recovery fetcher.

Standard library only. All state, logs and artifacts live inside
docs/recovery/R2/. Enforces the R2 budget (300 external HTTP
requests, 150 candidate artifacts, 1 GiB downloaded, <=2 retries
per retrieval, <=3 concurrent requests -- calls are sequential
here, so concurrency is 1).

Every HTTP request is appended to manifests/RETRIEVAL-LOG.jsonl
and counted in manifests/RECOVERY-STATE.json. Nothing is written
outside the R2 workspace. No downloaded file is ever executed.

Usage:
  r2_fetch.py init
  r2_fetch.py cdx <prefix-url> <discovery-out.json> [limit]
  r2_fetch.py fetch <url> <raw-relative-path> <purpose> [modifier]
      modifier: '' (Wayback playback) or 'id_' (raw archived copy)
  r2_fetch.py status
"""
import hashlib, json, os, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]  # docs/recovery/R2
MANIFESTS = ROOT / "manifests"
LOG = MANIFESTS / "RETRIEVAL-LOG.jsonl"
STATE = MANIFESTS / "RECOVERY-STATE.json"
BUDGET = {"max_requests": 300, "max_artifacts": 150,
          "max_bytes": 1 << 30, "max_retries": 2,
          "max_concurrent": 3}
UA = "KL-R2-Historical-Recovery/1.0 (offline research; contact via repository)"


def now_iso():
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def load_state():
    if STATE.exists():
        return json.loads(STATE.read_text())
    return {"started_utc": now_iso(), "request_count": 0,
            "artifact_count": 0, "downloaded_bytes": 0,
            "next_candidate_id": 1, "limits": BUDGET, "pending_targets": []}


def save_state(s):
    MANIFESTS.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(s, indent=2, sort_keys=True) + "\n")


def log_entry(**kw):
    MANIFESTS.mkdir(parents=True, exist_ok=True)
    with LOG.open("a") as fh:
        fh.write(json.dumps(kw, sort_keys=True) + "\n")


def guard(state):
    if state["request_count"] >= BUDGET["max_requests"]:
        raise SystemExit("BUDGET EXCEEDED: request limit reached; refusing further requests")
    if state["downloaded_bytes"] >= BUDGET["max_bytes"]:
        raise SystemExit("BUDGET EXCEEDED: byte limit reached")


def http_get(url, purpose, state, retries=BUDGET["max_retries"]):
    """GET url, logging every attempt. Returns (status, headers, body)."""
    last = None
    for attempt in range(retries + 1):
        guard(state)
        state["request_count"] += 1
        t0 = time.time()
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as resp:
                body = resp.read()
                headers = dict(resp.headers)
                status = resp.status
            log_entry(requested_url=url, purpose=purpose,
                      retrieval_timestamp=now_iso(), response_status=status,
                      capture_timestamp=None, result_classification="HTTP_OK",
                      candidate_id=None, local_artifact_path=None,
                      content_hash=hashlib.sha256(body).hexdigest(),
                      error=None, retry_count=attempt, latency_seconds=round(time.time() - t0, 3))
            return status, headers, body
        except urllib.error.HTTPError as e:
            try:
                body = e.read()
            except Exception:
                body = b""
            log_entry(requested_url=url, purpose=purpose,
                      retrieval_timestamp=now_iso(), response_status=e.code,
                      capture_timestamp=None, result_classification="HTTP_ERROR",
                      candidate_id=None, local_artifact_path=None,
                      content_hash=hashlib.sha256(body).hexdigest() if body else None,
                      error=str(e), retry_count=attempt, latency_seconds=round(time.time() - t0, 3))
            last = (e.code, {}, body)
            if e.code in (429, 503) and attempt < retries:
                time.sleep(5 * (attempt + 1))
                continue
            return last
        except Exception as e:  # URLError, timeout, etc.
            log_entry(requested_url=url, purpose=purpose,
                      retrieval_timestamp=now_iso(), response_status=None,
                      capture_timestamp=None, result_classification="NETWORK_ERROR",
                      candidate_id=None, local_artifact_path=None,
                      content_hash=None, error=repr(e), retry_count=attempt,
                      latency_seconds=round(time.time() - t0, 3))
            last = (None, {}, b"")
            if attempt < retries:
                time.sleep(3 * (attempt + 1))
                continue
            return last
    return last


def do_cdx(prefix, out_rel, limit):
    state = load_state()
    params = {"url": prefix, "output": "json", "fl": "timestamp,original,statuscode,mimetype,digest,length,redirect",
              "filter": "statuscode:200", "collapse": "digest", "limit": str(limit)}
    url = "https://web.archive.org/cdx/search/cdx?" + urllib.parse.urlencode(params)
    status, headers, body = http_get(url, f"CDX prefix discovery: {prefix}", state)
    save_state(state)
    if status != 200:
        print(f"CDX failed status={status} prefix={prefix}")
        return 1
    rows = json.loads(body.decode("utf-8", "replace"))
    out = ROOT / out_rel
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"prefix": prefix, "retrieved_utc": now_iso(),
                               "http_status": status, "header": rows[0] if rows else None,
                               "captures": rows[1:] if len(rows) > 1 else []}, indent=1) + "\n")
    print(f"CDX {prefix}: {len(rows)-1 if rows else 0} captures -> {out_rel}")
    return 0


def do_fetch(url, raw_rel, purpose, modifier=""):
    state = load_state()
    dest = (ROOT / raw_rel).resolve()
    if ROOT.resolve() not in dest.parents and dest != ROOT.resolve():
        raise SystemExit(f"Refusing write outside R2 workspace: {dest}")
    if dest.exists():
        print(f"Already present, not re-fetching: {raw_rel}")
        return 0
    if state["artifact_count"] >= BUDGET["max_artifacts"]:
        raise SystemExit("BUDGET EXCEEDED: artifact limit reached")
    if modifier:
        fetch_url = f"https://web.archive.org/web/{modifier}{url}" if not url.startswith("https://web.archive.org/") else url
    else:
        fetch_url = url
    status, headers, body = http_get(fetch_url, purpose, state)
    if status != 200 or not body:
        print(f"Fetch failed status={status} url={fetch_url}")
        save_state(state)
        return 1
    if state["downloaded_bytes"] + len(body) > BUDGET["max_bytes"]:
        print("Byte budget would be exceeded; refusing to store")
        save_state(state)
        return 1
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(body)
    state["artifact_count"] += 1
    state["downloaded_bytes"] += len(body)
    save_state(state)
    # annotate the last log line with artifact path/hash (append correction record)
    log_entry(requested_url=fetch_url, purpose=purpose + " [stored]",
              retrieval_timestamp=now_iso(), response_status=status,
              capture_timestamp=None, result_classification="STORED",
              candidate_id=None, local_artifact_path=raw_rel,
              content_hash=hashlib.sha256(body).hexdigest(),
              error=None, retry_count=0, byte_size=len(body),
              mime_type=headers.get("Content-Type", headers.get("content-type")))
    print(f"Stored {len(body)} bytes -> {raw_rel} sha256={hashlib.sha256(body).hexdigest()}")
    return 0


def main():
    if len(sys.argv) < 2:
        print(__doc__); return 2
    cmd = sys.argv[1]
    if cmd == "init":
        MANIFESTS.mkdir(parents=True, exist_ok=True)
        if not STATE.exists():
            save_state(load_state())
        if not LOG.exists():
            LOG.write_text("")
        print("R2 state initialised")
        return 0
    if cmd == "status":
        print(json.dumps(load_state(), indent=2))
        return 0
    if cmd == "cdx" and len(sys.argv) >= 4:
        return do_cdx(sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 5000)
    if cmd == "fetch" and len(sys.argv) >= 5:
        return do_fetch(sys.argv[2], sys.argv[3], sys.argv[4],
                        sys.argv[5] if len(sys.argv) > 5 else "")
    print(__doc__); return 2


if __name__ == "__main__":
    sys.exit(main())
