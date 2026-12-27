#!/usr/bin/env python3
"""Verify the admitted historical evidence catalogue (read-only,
offline). Distinguishes locally-available retained artifacts
from clean-clone absence (authorized OD-R2-001 disposition)."""
import hashlib, json, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
CAT = ROOT / "docs/reference/catalogue"
FAILS = []
def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (f"  {detail}" if detail and not cond else ""))
    if not cond: FAILS.append(name)
def load(n): return json.loads((CAT / n).read_text())
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

src = load("SOURCE-CATALOGUE.json"); docs = src["documents"]
rep = load("REPRESENTATION-CATALOGUE.json")["representations"]
idm = load("IDENTIFIER-MAP.json")
ids = [d["source_id"] for d in docs]
check("47 documents (45 primary S01-S45 + 2 contextual)", len(docs) == 47 and sorted(ids) == sorted([f"S{i:02d}" for i in range(1, 46)] + ["CX-01", "CX-02"]))
check("identifier uniqueness", len(set(ids)) == len(ids))
check("S01-S26 preserved in order", idm["original_identifiers"] == [f"S{i:02d}" for i in range(1, 27)])
check("permanent primary S27-S45 sequential", idm["permanent_primary"] == [f"S{i:02d}" for i in range(27, 46)])
check("all 27 temporary ids mapped", set(idm["temporary_to_permanent"]) == {f"R2-S{i:03d}" for i in range(1, 27)} | {"R2C-S001"})
check("duplicates map to underlying documents",
      idm["temporary_to_permanent"]["R2-S004"] == "S26" and idm["temporary_to_permanent"]["R2-S017"] == "S24" and
      idm["temporary_to_permanent"]["R2-S018"] == "S09" and idm["temporary_to_permanent"]["R2-S019"] == "S11")
check("secondary candidates in CX namespace",
      idm["temporary_to_permanent"]["R2-S025"] == "CX-01" and idm["temporary_to_permanent"]["R2C-S001"] == "CX-02")
check("every representation references a known document", all(r["source_id"] in set(ids) for r in rep))
check("104 representations", len(rep) == 104, str(len(rep)))
check("contextual evidence restricted", all("Context" in d["evidence_use_restrictions"] or "context" in d["evidence_use_restrictions"] for d in docs if d["source_id"].startswith("CX")))

missing, mismatched, local_ok, local_absent = [], [], 0, 0
KL_OLD = pathlib.Path.home() / "Documents/GitHub/KL-old"
for r in rep:
    p = (KL_OLD / r["path"][len("KL-old/"):]) if r["path"].startswith("KL-old/") else (ROOT / r["path"])
    if "LOCAL-ONLY" in r["availability"]:
        if p.exists():
            local_ok += 1
            if sha(p) != r["sha256"]: mismatched.append(r["representation_id"])
        else:
            local_absent += 1
        continue
    if not p.exists():
        missing.append(r["representation_id"])
    elif "sha256" in r and sha(p) != r["sha256"]:
        mismatched.append(r["representation_id"])
check("tracked representation files present", not missing, str(missing))
check("available representation hashes match", not mismatched, str(mismatched))
check("local-only retained artifacts accounted (present or clean-clone absent)", local_ok + local_absent == 2, f"present={local_ok} absent={local_absent}")
check("R2C-S001 tracked originals removed from current tree",
      not (ROOT / "docs/recovery/R2C/raw/other/R2C-S001-wine-devel-msg05887-20011027.html").exists() and
      not (ROOT / "docs/recovery/R2C/derived/text/R2C-S001-wine-devel-msg05887-20011027.txt").exists())
check("local retention directory ignored by Git",
      subprocess.run(["git", "check-ignore", "-q", "docs/recovery/R2C/local-retention/R2C-S001-wine-devel-msg05887-20011027.html"], cwd=ROOT).returncode == 0)
# admission accounting from the admission matrix
mat = (ROOT / "docs/research/admission/R2/01-candidate-admission-matrix.md").read_text()
check("admission matrix: 20 primary / 5 retention / 2 secondary",
      mat.count("RECOMMENDED PRIMARY EVIDENCE") == 21 and mat.count("RETENTION / DUPLICATE") == 6 and mat.count("SECONDARY CONTEXT ONLY") == 3)  # +1 each in totals lines
check("ambiguity register unchanged (63 rows)",
      len([l for l in (ROOT / "docs/research/15-ambiguity-register.md").read_text().splitlines() if l.startswith("| AM-")]) == 63)
check("AM-31 seven-occurrences wording", "seven `TBool` occurrences across four lines" in (ROOT / "docs/recovery/R2/reports/06-ambiguity-impact-assessment.md").read_text())
check("KL-old clean", subprocess.run(["git", "-C", str(pathlib.Path.home() / "Documents/GitHub/KL-old"), "status", "--porcelain"], capture_output=True, text=True).stdout == "")

print("\n" + ("ALL CHECKS PASS" if not FAILS else f"{len(FAILS)} FAILURES: {FAILS}"))
sys.exit(1 if FAILS else 0)
