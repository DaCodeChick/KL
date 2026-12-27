#!/usr/bin/env python3
"""R2F independent closure verification (offline, read-only).
Recomputes the material R2E claims from primary evidence;
does not modify project files and performs no network access."""
import json, pathlib, re, subprocess, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[4]
FAILS = []
def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (f"  {detail}" if detail and not cond else ""))
    if not cond: FAILS.append(name)
def load(p): return json.loads(pathlib.Path(p).read_text())
def git(*a): return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True)
def unchanged(base, *paths): return git("diff", "--quiet", base, "--", *paths).returncode == 0
def check_manifest(name, manifest, base):
    r = subprocess.run(["sha256sum", "-c", manifest], cwd=base, capture_output=True, text=True)
    ok = r.stdout.count(": OK"); total = sum(1 for l in pathlib.Path(base, manifest).read_text().splitlines() if l.strip())
    check(name, ok == total and ok > 0, f"{ok}/{total}")

# integrity
check_manifest("R2 raw 26", "manifests/RAW-SHA256.txt", ROOT / "docs/recovery/R2")
check_manifest("R2 derived 54", "manifests/DERIVED-SHA256.txt", ROOT / "docs/recovery/R2")
check_manifest("R2C raw 1", "manifests/RAW-SHA256.txt", ROOT / "docs/recovery/R2C")
check_manifest("R2C derived 1", "manifests/DERIVED-SHA256.txt", ROOT / "docs/recovery/R2C")
check("R2E commit scope: 25 files (15 M + 10 A)", len(git("diff", "--name-status", "91c5e06..0abad67").stdout.splitlines()) == 25)
check("immutable sets untouched by R2E", unchanged("91c5e06", "docs/recovery/R2/raw", "docs/recovery/R2/derived", "docs/recovery/R2C/raw", "docs/recovery/R2C/derived", "docs/reference", "docs/research", "docs/audit", "AGENTS.md"))
check("R2/R2C retrieval logs unchanged since R2/R2C", unchanged("eb7d536", "docs/recovery/R2/manifests/RETRIEVAL-LOG.jsonl") and unchanged("3d53a4a", "docs/recovery/R2C/manifests/RETRIEVAL-LOG.jsonl"))
check("KL-old clean", subprocess.run(["git", "-C", str(pathlib.Path.home() / "Documents/GitHub/KL-old"), "status", "--porcelain"], capture_output=True, text=True).stdout == "")

# F001: R2E exact searches
er = [json.loads(l) for l in (ROOT / "docs/recovery/R2E/manifests/RETRIEVAL-LOG.jsonl").read_text().splitlines()]
exp = [(f"R2E-OP-{i:03d}", f) for i, f in enumerate(
    ["HaxialCompiler_a16_MSWin.zip", "HaxialCompiler_a17_MSWin.zip", "HaxialCompiler_a18_MSWin.zip",
     "HaxialCompiler_a19_MSWin.zip", "HaxialCompiler_a20_MSWin.zip", "HaxialCompiler_a21_MSWin.zip",
     "HaxialCompiler-0-23-MSWin.zip", "HaxialCompiler-0-24-MSWin.zip", "HaxialCompiler-0-25-MSWin.zip",
     "HaxialCompiler-0-26-MSWin.zip"], 1)]
check("F001: 10 distinct exact ops with expected ids/filenames",
      all(any(r["operation_id"] == op and r["requested_url_or_query"] == f'"{fn}"' for r in er) for op, fn in exp))
check("F001: 10 distinct provider response ids", len({r.get("provider_response_id") for r in er[:10]}) == 10)
ev = load(ROOT / "docs/recovery/R2E/manifests/SEARCH-EVIDENCE.json")
check("F001: evidence matches log (10, urls, null counts)",
      len(ev["exact_filename_searches"]) == 10 and
      all(ev["exact_filename_searches"][i]["result_urls"] == er[i]["result_urls"] and ev["exact_filename_searches"][i]["result_count"] is None for i in range(10)))
rows = [json.loads(l) for l in (ROOT / "docs/recovery/R2C/manifests/RETRIEVAL-LOG.jsonl").read_text().splitlines()]
check("F001: R2C has exactly the 3 prior exact .zip searches",
      sorted({r["requested_url_or_query"] for r in rows if r["requested_url_or_query"].startswith('"') and r["requested_url_or_query"].endswith('.zip"')}) ==
      ['"HaxialCompiler-0-27-MSWin.zip"', '"HaxialCompiler_a15_MSWin.zip"', '"HaxialCompiler_a22_MSWin.zip"'])
inv = load(ROOT / "docs/recovery/R2C/manifests/DISTRIBUTION-INVENTORY.json")
check("F001: inventory 13 files, 10 R2E-attributed, none overclaiming R2C exact",
      len(inv["distributions"]) == 13 and sum(1 for e in inv["distributions"] if e["r2e_follow_up"]["operation_id"]) == 10 and
      all("exact quoted filename (web search, R2C)" not in e["search_channels"] for e in inv["distributions"] if e["r2e_follow_up"]["operation_id"]))

# F003: AM-31 + totals
rep06 = (ROOT / "docs/recovery/R2/reports/06-ambiguity-impact-assessment.md").read_text()
am31 = [l for l in rep06.splitlines() if l.startswith("| AM-31 |")][0]
check("F003: AM-31 cites R2-S016, question/disposition/class preserved",
      am31.split("|")[5].strip() == "R2-S016" and "TBool" in am31.split("|")[2] and "PARTIALLY RESOLVED" in am31 and "NO NEW EVIDENCE" in am31)
mrows = [l for l in rep06.splitlines() if re.match(r"\| AM-\d+ \|", l)]
check("F003: R2 matrix 60 rows, totals 12/3/5/40", len(mrows) == 60 and Counter(l.split("|")[8].strip() for l in mrows) == {"PARTIALLY CLARIFYING": 12, "CORROBORATING": 3, "CONTEXTUAL ONLY": 5, "NO NEW EVIDENCE": 40})
s016 = (ROOT / "docs/recovery/R2/derived/markdown/R2-kre-variables-20081121030500.md").read_text()
s017 = (ROOT / "docs/recovery/R2/derived/markdown/R2-compiler-attrib-types-20080605083935.md").read_text()
check("F003: historical TBool evidence (present in S016, absent in S017)", s016.count("TBool") > 0 and s017.count("TBool") == 0)
reg = (ROOT / "docs/research/15-ambiguity-register.md").read_text()
check("F003: register 63 rows, unchanged since R2D", len([l for l in reg.splitlines() if re.match(r"\| AM-\d+ \|", l)]) == 63 and unchanged("91c5e06", "docs/research/15-ambiguity-register.md"))

# F004/F005
check("F004: no exclusivity wording in corrected R2C reports/manifests",
      "only via" not in (ROOT / "docs/recovery/R2C/reports/05-documentation-and-hclibdoc-recovery.md").read_text() and
      "material only" not in (ROOT / "docs/recovery/R2C/reports/11-recovery-verdict-and-pending-targets.md").read_text() and
      "Distribution-bundled HCLibDoc only" not in (ROOT / "docs/recovery/R2C/manifests/TARGET-INVENTORY.json").read_text())
check("F005: R2C accounting recomputed 48/36/4/1/7, 8206, 0 retries, null bytes",
      len(rows) == 48 and Counter(r["operation_type"] for r in rows) == {"SEARCH": 36, "GET": 7, "ARCHIVE_SEARCH": 4, "CDX": 1} and
      sum(r.get("stored_artifact_bytes") or 0 for r in rows) == 8206 and all(r.get("retry_of") is None for r in rows) and
      all(r.get("transferred_response_body_bytes") is None for r in rows))
check("F005: 16% qualified as record-count estimate", "record count only" in (ROOT / "docs/recovery/R2C/reports/11-recovery-verdict-and-pending-targets.md").read_text())
check("F005: R2E 14 records, 16 invocations claimed, 0 retries, no artifacts",
      len(er) == 14 and load(ROOT / "docs/recovery/R2E/manifests/RECOVERY-STATE.json")["external_tool_invocations"] == 16 and
      all(r.get("retry_of") is None for r in er))

# F006/F007/F008
gen = (ROOT / "docs/recovery/R2/tools/build_manifests.py").read_text()
check("F006: enrichments encoded in generator", '"S09"], ["AM-02"],' in gen and "Raw filename is the legacy retrieval filename." in gen and "CDX digest differs from the R1 capture." in gen)
check("F007: range notation present, hyphen shorthand gone from current reports",
      "HaxialCompiler_a{15–22}_MSWin.zip" in (ROOT / "docs/recovery/R2/reports/05-language-compiler-runtime-evidence.md").read_text() and
      "HaxialCompiler_a15" not in (ROOT / "docs/recovery/R2/reports/05-language-compiler-runtime-evidence.md").read_text())
sm = load(ROOT / "docs/recovery/R2C/manifests/SOURCE-MANIFEST.json")["candidates"][0]
check("F008: claim-relative scope present; licensing/confidence unchanged",
      "claim_relative_evidence_scope" in sm and sm["licensing_classification"] == "PUBLIC DOWNLOAD PERMITTED; REDISTRIBUTION UNESTABLISHED" and sm["provenance_confidence"] == "MODERATE")
check("F002: R2C-S001 raw/derived unchanged since R2C", unchanged("3d53a4a", "docs/recovery/R2C/raw", "docs/recovery/R2C/derived"))
check("no new candidates in R2E", load(ROOT / "docs/recovery/R2E/manifests/RECOVERY-STATE.json")["new_candidates"] == 0)

print("\n" + ("ALL CHECKS PASS" if not FAILS else f"{len(FAILS)} FAILURES: {FAILS}"))
sys.exit(1 if FAILS else 0)
