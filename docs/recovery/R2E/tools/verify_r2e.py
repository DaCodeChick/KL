#!/usr/bin/env python3
"""R2E self-verification (deterministic, read-only). Recomputes the
claims R2E makes about its own corrections; does not modify files.
Prior-phase utilities (verify_r2b1 / verify_r2c / verify_r2d) assert
superseded document contents and are expected to differ where R2E
authorized a correction; this script checks the corrected state."""
import hashlib, json, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
FAILS = []
def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (f"  {detail}" if detail and not cond else ""))
    if not cond: FAILS.append(name)
def load(p): return json.loads(pathlib.Path(p).read_text())
def check_manifest(name, manifest, base):
    r = subprocess.run(["sha256sum", "-c", manifest], cwd=base, capture_output=True, text=True)
    ok = r.stdout.count(": OK"); total = sum(1 for l in pathlib.Path(base, manifest).read_text().splitlines() if l.strip())
    check(name, ok == total and ok > 0, f"{ok}/{total}")

check_manifest("R2 raw 26", "manifests/RAW-SHA256.txt", ROOT / "docs/recovery/R2")
check_manifest("R2 derived 54", "manifests/DERIVED-SHA256.txt", ROOT / "docs/recovery/R2")
check_manifest("R2C raw 1", "manifests/RAW-SHA256.txt", ROOT / "docs/recovery/R2C")
check_manifest("R2C derived 1", "manifests/DERIVED-SHA256.txt", ROOT / "docs/recovery/R2C")

# R2E retrieval log: 10 distinct exact-filename searches + 4 archive ops
rows = [json.loads(l) for l in (ROOT / "docs/recovery/R2E/manifests/RETRIEVAL-LOG.jsonl").read_text().splitlines()]
exact = [r for r in rows if r["operation_type"] == "SEARCH" and r["requested_url_or_query"].startswith('"')]
check("R2E 14 operations", len(rows) == 14, str(len(rows)))
check("R2E exactly 10 exact-filename searches", len(exact) == 10)
check("R2E exact queries distinct & quoted", len({r["requested_url_or_query"] for r in exact}) == 10)
check("R2E no relevant results (all NO_RELEVANT_RESULT)", all(r["outcome"] == "NO_RELEVANT_RESULT" for r in rows))
check("R2E transferred bytes null, not zero", all(r.get("transferred_response_body_bytes") is None for r in rows))

ev = load(ROOT / "docs/recovery/R2E/manifests/SEARCH-EVIDENCE.json")
check("SEARCH-EVIDENCE 10 entries", len(ev["exact_filename_searches"]) == 10)
check("SEARCH-EVIDENCE result_count null everywhere", all(s["result_count"] is None for s in ev["exact_filename_searches"]))
cov = load(ROOT / "docs/recovery/R2E/manifests/DISTRIBUTION-COVERAGE.json")
check("combined coverage: 13 filenames", len(cov["filenames"]) == 13)
check("combined coverage: 10 R2E ops + 3 R2C-only", sum(1 for f in cov["filenames"] if f["r2e_operation"]) == 10)

# AM-31 correction; totals preserved
rep06 = (ROOT / "docs/recovery/R2/reports/06-ambiguity-impact-assessment.md").read_text()
am31 = [l for l in rep06.splitlines() if l.startswith("| AM-31 |")][0]
check("AM-31 cites R2-S016, not R2-S017", "R2-S016" in am31 and "R2-S017" not in am31.split("|")[4])
check("AM-31 states S24 has no TBool", "no `TBool`" in am31)
check("AM-31 keeps NO NEW EVIDENCE", "NO NEW EVIDENCE" in am31)
rows60 = [l for l in rep06.splitlines() if re.match(r"\| AM-\d+ \|", l)]
check("R2 ambiguity matrix still 60 rows", len(rows60) == 60, str(len(rows60)))
check("R2 impact totals 12/3/5/40",
      rep06.count("PARTIALLY CLARIFYING") >= 12 and "12" in rep06)  # totals recomputed by verify_r2b1/r2d on the table below
from collections import Counter
cls = Counter(l.split("|")[8].strip() for l in rows60)
check("R2 impact totals recomputed 12/3/5/40", cls == {"PARTIALLY CLARIFYING": 12, "CORROBORATING": 3, "CONTEXTUAL ONLY": 5, "NO NEW EVIDENCE": 40}, str(cls))

# filename notation
bad = re.findall(r"a15[–\-].{0,8}-MSWin|a15\.\.a1[57]-MSWin|a15\.\.a22 MSWin", (ROOT / "docs/recovery/R2/reports/05-language-compiler-runtime-evidence.md").read_text())
check("R2 report 05: no ambiguous a-series shorthand", not bad, str(bad))
check("range notation used", "HaxialCompiler_a{15" in (ROOT / "docs/recovery/R2/reports/05-language-compiler-runtime-evidence.md").read_text())

# distribution inventory: no exact-search overclaim for the 10
inv = load(ROOT / "docs/recovery/R2C/manifests/DISTRIBUTION-INVENTORY.json")
check("inventory: 13 distributions", len(inv["distributions"]) == 13)
check("inventory: 10 have R2E operation ids", sum(1 for e in inv["distributions"] if e["r2e_follow_up"]["operation_id"]) == 10)
check("inventory: 10 do not claim R2C exact search", all("exact quoted filename (web search, R2C)" not in e["search_channels"] for e in inv["distributions"] if e["r2e_follow_up"]["operation_id"]))
check("inventory: R2E note present", "r2e_correction_note" in inv)

# exclusivity / accounting wording
r05 = (ROOT / "docs/recovery/R2C/reports/05-documentation-and-hclibdoc-recovery.md").read_text()
r11 = (ROOT / "docs/recovery/R2C/reports/11-recovery-verdict-and-pending-targets.md").read_text()
check("F004: no 'only via' / 'material only' exclusivity", "only via" not in r05 and "material only" not in r11)
check("F004: qualified wording present", "most promising identified remaining recovery avenues" in r05 and "most promising identified remaining recovery avenues" in r11)
check("F005: '16%' qualified as record-count estimate", "record count only" in r11 and "not verified" in r11)
rs = load(ROOT / "docs/recovery/R2C/manifests/RECOVERY-STATE.json")
check("F005: RECOVERY-STATE http_attempts_note present", "http_attempts_note" in rs["budget_consumption"])

# F008 claim-relative scope; licensing unchanged
sm = load(ROOT / "docs/recovery/R2C/manifests/SOURCE-MANIFEST.json")["candidates"][0]
check("F008: claim_relative_evidence_scope present", "claim_relative_evidence_scope" in sm)
check("F008: licensing classification unchanged", sm["licensing_classification"] == "PUBLIC DOWNLOAD PERMITTED; REDISTRIBUTION UNESTABLISHED")
check("F008: provenance confidence MODERATE", sm["provenance_confidence"] == "MODERATE")
check("F008: admission recommendation SECONDARY CONTEXT ONLY", "SECONDARY CONTEXT ONLY" in sm["claim_relative_evidence_scope"]["admission_recommendation"])

# F006 generator encodes enrichments
gen = (ROOT / "docs/recovery/R2/tools/build_manifests.py").read_text()
check("F006: gensyntax AM-02 encoded", '"S09"], ["AM-02"],' in gen)
check("F006: capture-correction note encoded", "Raw filename is the legacy retrieval filename." in gen)
check("F006: S017 CDX sentence encoded", "CDX digest differs from the R1 capture." in gen)

# immutability spot checks
check("R2C retrieval log unchanged since R2C", subprocess.run(["git", "diff", "--quiet", "3d53a4a", "--", "docs/recovery/R2C/manifests/RETRIEVAL-LOG.jsonl"], cwd=ROOT).returncode == 0)
check("R2 retrieval log unchanged since R2", subprocess.run(["git", "diff", "--quiet", "eb7d536", "--", "docs/recovery/R2/manifests/RETRIEVAL-LOG.jsonl"], cwd=ROOT).returncode == 0)
check("KL-old clean", subprocess.run(["git", "-C", str(pathlib.Path.home() / "Documents/GitHub/KL-old"), "status", "--porcelain"], capture_output=True, text=True).stdout == "")
check("no candidate admitted / no new R2E candidate", load(ROOT / "docs/recovery/R2E/manifests/RECOVERY-STATE.json")["new_candidates"] == 0)

print("\n" + ("ALL CHECKS PASS" if not FAILS else f"{len(FAILS)} FAILURES: {FAILS}"))
sys.exit(1 if FAILS else 0)
