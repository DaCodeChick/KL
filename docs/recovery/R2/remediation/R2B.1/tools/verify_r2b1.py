#!/usr/bin/env python3
"""Deterministic offline verification for Phase R2B.1.

Checks integrity baselines, finding identities/severities, capture
associations, shared-digest inventory, S018/S019/S021/S022
classifications, the 60-row ambiguity matrix against the accepted
register, impact totals, and stale-claim absence. Prints one line
per check and exits non-zero on any failure.

Usage: python3 verify_r2b1.py [--root KL_ROOT]
Default root is the repository root (three levels up from this file).
"""
import argparse, hashlib, json, pathlib, re, subprocess, sys
from collections import Counter

FAILURES = []

def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")
    if not ok:
        FAILURES.append(name)

def sha256(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

def check_manifest(name, manifest, base):
    ok, bad = True, []
    for line in pathlib.Path(manifest).read_text().splitlines():
        if not line.strip():
            continue
        h, rel = line.split(None, 1)
        p = pathlib.Path(base) / rel.strip()
        if not p.exists() or sha256(p) != h:
            ok, bad = False, bad + [rel]
    check(name, ok, f"{len([l for l in pathlib.Path(manifest).read_text().splitlines() if l.strip()])} entries" + (f" BAD={bad[:3]}" if bad else ""))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(pathlib.Path(__file__).resolve().parents[6]))
    args = ap.parse_args()
    root = pathlib.Path(args.root)
    r2 = root / "docs/recovery/R2"
    old = pathlib.Path.home() / "Documents/GitHub/KL-old"

    # --- integrity ---
    check_manifest("original 26 historical sources", root / "docs/research/remediation/R1D/historical-corpus-sha256.txt", old)
    check_manifest("R2 raw 26", r2 / "manifests/RAW-SHA256.txt", r2)
    check_manifest("R2 derived 54", r2 / "manifests/DERIVED-SHA256.txt", r2)
    check_manifest("R2B immutable inputs 46", r2 / "remediation/R2B/immutable-inputs-sha256.txt", root)
    for cmd, name in [
        (["python3", "docs/reference/tools/convert_ref.py", "--verify"], "original mirror --verify"),
        (["python3", "docs/reference/tools/convert_ref.py", "--source", "docs/recovery/R2/raw/html", "--dest", "docs/recovery/R2/derived/markdown", "--verify"], "R2 mirror --verify"),
    ]:
        r = subprocess.run(cmd, cwd=root, capture_output=True, text=True)
        check(name, r.returncode == 0, (r.stdout + r.stderr).strip().splitlines()[-1] if (r.stdout + r.stderr).strip() else "")
    r = subprocess.run(["git", "diff", "0c91031c5f5f975f2beb2b7f0098c841dd25796d", "--", "docs/audit/R2A/"], cwd=root, capture_output=True, text=True)
    check("R2A audit unchanged from baseline", r.stdout == "" and r.returncode == 0)
    check("R2A audit clean in worktree", subprocess.run(["git", "status", "--porcelain", "--", "docs/audit/R2A/"], cwd=root, capture_output=True, text=True).stdout == "")

    # --- finding identities / severities (from committed audit) ---
    audit = (root / "docs/audit/R2A/06-supervisor-and-consolidated-findings.md").read_text()
    expected = {
        "F001": ("Unsupported historical chronology (SUP-01)", "MAJOR"), "F002": ("`Info SetInitCmd` misnamed", "MINOR"),
        "F003": ("`=#` / `#=` contradiction unreported (SUP-03)", "MINOR"), "F004": ("Implicit return overgeneralised", "MINOR"),
        "F005": ('"FORMATTING VARIANT" misclassifications', "MINOR"), "F006": ('"EXACT DUPLICATE" terminology', "INFORMATIONAL"),
        "F007": ("Ambiguity-impact assessment misalignments and coverage gaps", "MAJOR"),
        "F008": ("Module accounting conflation (SUP-04)", "MINOR"), "F009": ("Overstated negative archive conclusions (SUP-02)", "MAJOR"),
        "F010": ("Request/byte accounting misstatements (SUP-06)", "MINOR"),
        "F011": ("Capture-timestamp traceability (requested ≠ embedded)", "MINOR"),
        "F012": ("Playback re-fetch non-reproducibility", "INFORMATIONAL"),
        "F013": ("Derived frontmatter provenance defects", "MINOR"),
        "F014": ("Authorised recovery scope not executed (SUP-05)", "MAJOR"),
        "F015": ("Same-digest count undercount", "INFORMATIONAL"),
        "F016": ("Variant descriptions incomplete", "MINOR"),
    }
    found = {}
    for m in re.finditer(r"^### (R2A-F\d+) — (\w+) — (.+)$", audit, re.M):
        found["F" + m.group(1)[5:]] = (m.group(3).strip(), m.group(2))
    check("all 16 finding identities+severities in audit", found == expected, f"{len(found)} found")
    sev = Counter(v[1] for v in found.values())
    check("severity totals 0/4/9/3", sev == Counter({"MINOR": 9, "MAJOR": 4, "INFORMATIONAL": 3}), str(dict(sev)))

    # --- capture inventory ---
    sm = json.loads((r2 / "manifests/SOURCE-MANIFEST.json").read_text())
    ci = json.loads((r2 / "manifests/CAPTURE-INVENTORY.json").read_text())
    by_cap = {}
    for c in sm["candidates"]:
        by_cap.setdefault((c["original_historical_url"], c["capture_timestamp"]), []).append(c["candidate_id"])
    bad = [c for c in ci["captures"] if c.get("candidate_ids") != by_cap.get((c["original"], c["timestamp"]), [])]
    check("CAPTURE-INVENTORY by (URL, embedded timestamp)", not bad, f"{sum(1 for c in ci['captures'] if c.get('candidate_ids'))} assigned captures")
    s003 = [c for c in sm["candidates"] if c["candidate_id"] == "R2-S003"][0]
    s024 = [c for c in sm["candidates"] if c["candidate_id"] == "R2-S024"][0]
    check("S003 requested/embedded", (s003["requested_capture_timestamp"], s003["embedded_capture_timestamp"]) == ("20080605011122", "20080605011111"))
    check("S024 requested/embedded", (s024["requested_capture_timestamp"], s024["embedded_capture_timestamp"]) == ("20071115181625", "20071216052145"))

    # --- shared digest from preserved CDX ---
    def load(n): return json.loads((r2 / "discovery" / n).read_text())["captures"]
    import urllib.parse
    def rel(c, tree):
        p = urllib.parse.urlparse(c[1]).path
        return p[len(tree):] if p.startswith(tree) else None
    comp, kre = {}, {}
    for c in load("cdx-compiler-prefix.json"):
        if (x := rel(c, "/products/compiler/")) is not None: comp.setdefault(x, set()).add(c[4])
    for c in load("cdx-kre.json"):
        if (x := rel(c, "/products/kre/")) is not None: kre.setdefault(x, set()).add(c[4])
    shared = sorted(x for x in set(comp) & set(kre) if comp[x] & kre[x])
    check("shared-digest inventory = 13", len(shared) == 13, ", ".join(shared))
    check("shared includes gensyntax + index + attrib/literal-*",
          {"docs/gensyntax.html", "docs/", "docs/attrib-types.html", "docs/literal-numbers.html", "docs/literal-text.html"} <= set(shared))

    # --- classifications ---
    dup = {c["candidate_id"]: c["duplicate_classification"] for c in json.loads((r2 / "manifests/DUPLICATE-MAP.json").read_text())["candidates"]}
    check("S017 EXACT-EXTRACTED-BODY DUPLICATE", dup["R2-S017"] == "EXACT-EXTRACTED-BODY DUPLICATE")
    check("S018/S019 one-line substantive", dup["R2-S018"] == dup["R2-S019"] == "SUBSTANTIVE HISTORICAL VARIANT (ONE-LINE CONTENT DIFFERENCE)")
    check("S021/S022 substantive", dup["R2-S021"] == dup["R2-S022"] == "SUBSTANTIVE HISTORICAL VARIANT")
    check("no MINOR HISTORICAL CONTENT VARIANT remains", "MINOR HISTORICAL CONTENT VARIANT" not in (r2 / "manifests/DUPLICATE-MAP.json").read_text())

    # --- ambiguity register + matrix ---
    reg = (root / "docs/research/15-ambiguity-register.md").read_text()
    reg_ids = set(re.findall(r"^\| (AM-\d+) \|", reg, re.M))
    check("register has 63 entries", len(reg_ids) == 63, str(len(reg_ids)))
    rep06 = (r2 / "reports/06-ambiguity-impact-assessment.md").read_text()
    rows = re.findall(r"^\| (AM-\d+) \|", rep06, re.M)
    open_ids = sorted(reg_ids - {"AM-01", "AM-30", "AM-54"}, key=lambda x: int(x[3:]))
    check("matrix exactly 60 unique rows = open questions", len(rows) == 60 and sorted(set(rows), key=lambda x: int(x[3:])) == open_ids, f"{len(rows)} rows")
    impacts = Counter()
    for line in rep06.splitlines():
        m = re.match(r"^\| (AM-\d+) \|", line)
        if m:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 8:
                impacts[cells[7]] += 1
    check("impact totals sum to 60", sum(impacts.values()) == 60, str(dict(impacts)))
    check("impact totals PC12/CORR3/CONTEXT5/NO-NEW40", impacts == Counter({"PARTIALLY CLARIFYING": 12, "CORROBORATING": 3, "CONTEXTUAL ONLY": 5, "NO NEW EVIDENCE": 40}), str(dict(impacts)))
    check("AM-40 is variadic comparisons", "Variadic comparisons" in rep06 and "AM-40" in rep06)
    check("AM-05/AM-46 not misattributed", "not definitions/embedding" in rep06 and "CONTEXTUAL ONLY" in rep06)
    check("OBS-01/02/03 preserved", all(x in rep06 for x in ["R2A-OBS-01", "R2A-OBS-02", "R2A-OBS-03"]))

    # --- stale claims (outside correction-notice context) ---
    stale = []
    for p in list((r2 / "reports").glob("*.md")) + list((r2 / "remediation/R2B").glob("*.md")):
        prev = ""
        for i, line in enumerate(p.read_text().splitlines(), 1):
            if re.search(r"1×500|independently evolving documentation|MINOR HISTORICAL CONTENT VARIANT|11 supported \+ 49", line) and "correction" not in (line + prev).lower():
                stale.append(f"{p.name}:{i}: {line.strip()[:80]}")
            prev = line
    check("no stale 500/minor/independent/11-49 claims", not stale, "; ".join(stale[:3]))

    # --- retrieval accounting ---
    log = [json.loads(l) for l in (r2 / "manifests/RETRIEVAL-LOG.jsonl").read_text().splitlines()]
    check("retrieval log 65 rows / 39 attempts / 4 errors / 1 retry",
          len(log) == 65 and sum(1 for r in log if r["result_classification"] in ("HTTP_OK", "HTTP_ERROR")) == 39
          and sum(1 for r in log if r["result_classification"] == "HTTP_ERROR") == 4
          and sum(1 for r in log if r.get("retry_count")) == 1)
    check("stored bytes 622185", sum(c["byte_size"] for c in sm["candidates"]) == 622185)

    print(f"\n{'ALL CHECKS PASS' if not FAILURES else 'FAILURES: ' + ', '.join(FAILURES)}")
    return 1 if FAILURES else 0

if __name__ == "__main__":
    sys.exit(main())
