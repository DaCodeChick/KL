#!/usr/bin/env python3
"""R3 specification verification. Offline; reads only docs/specification/R3/ and the catalogue."""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
R3 = os.path.join(ROOT, "docs", "specification", "R3")
MAN = os.path.join(R3, "manifests")
fails = []

def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail and not ok else ""))
    if not ok:
        fails.append(name)

EXPECTED_DOCS = [f"{i:02d}" for i in range(21)]
for n in EXPECTED_DOCS:
    found = any(fn.startswith(n + "-") and fn.endswith(".md") for fn in os.listdir(R3))
    check(f"document {n} present", found)

def load(name):
    with open(os.path.join(MAN, name)) as f:
        return json.load(f)

rules = load("SPECIFICATION-RULES.json")["rules"]
ids = [r["id"] for r in rules]
check("rule IDs unique", len(ids) == len(set(ids)), f"{len(ids)} rules")
valid_src = {f"S{i:02d}" for i in range(1, 46)} | {"CX-01", "CX-02"}
bad = [r["id"] for r in rules if not set(r["sources"]) <= valid_src]
check("all rule sources valid (S01-S45, CX-01/02)", not bad, str(bad[:5]))
check("all rule IDs referenced in docs", all(
    any(re.search(rf"\b{re.escape(i)}\b", open(os.path.join(R3, fn)).read())
        for fn in os.listdir(R3) if fn.endswith(".md"))
    for i in ids))

disp = load("AMBIGUITY-DISPOSITIONS.json")["entries"]
check("63 ambiguity entries", len(disp) == 63)
open_entries = [e for e in disp if e["id"] not in ("AM-01", "AM-30", "AM-54")]
check("60 open entries dispositioned", len(open_entries) == 60)
allowed = {"EVIDENCE-RESOLVED", "PARTIALLY CLARIFIED", "UNRESOLVED — HISTORICAL CONTRADICTION",
           "UNRESOLVED — INSUFFICIENT EVIDENCE", "OWNER RECONSTRUCTION DECISION REQUIRED",
           "DEFERRED — ARCHITECTURE OR IMPLEMENTATION DECISION"}
check("exactly one valid disposition each", all(e["r3_disposition"] in allowed for e in open_entries))
check("AM-01/AM-30 preserved resolved", all(
    e["r3_disposition"].startswith("PRESERVED — RESOLVED") for e in disp if e["id"] in ("AM-01", "AM-30")))
check("AM-54 preserved merged", [e for e in disp if e["id"] == "AM-54"][0]["r3_disposition"].startswith("PRESERVED — MERGED"))

prod = load("GRAMMAR-PRODUCTIONS.json")["productions"]
check("grammar productions present", len(prod) >= 40, f"{len(prod)} productions")
check("grammar production names unique", len({p["name"] for p in prod}) == len(prod))
doc03 = open(os.path.join(R3, "03-formal-grammar.md")).read()
check("all grammar production names in doc 03", all(p["name"] in doc03 for p in prod))

contras = load("CONTRADICTION-REGISTER.json")["contradictions"]
check("15 contradictions", len(contras) == 15)
decs = load("OWNER-DECISIONS.json")["decisions"]
check("13 owner decisions", len(decs) == 13)
conf = load("CONFORMANCE-REQUIREMENTS.json")["requirements"]
check("conformance requirements present", len(conf) >= 10)
tm = load("TRACEABILITY-MATRIX.json")
check("traceability covers all rules", len(tm["traceability"]) == len(rules))
check("housekeeping entries recorded", {h["id"] for h in tm["housekeeping"]} == {"HK-01", "HK-02"})

bad_ext = []
for dp, _, fns in os.walk(R3):
    for fn in fns:
        if fn.endswith((".ts", ".js", ".json.lock")) or fn in ("package.json", "tsconfig.json"):
            bad_ext.append(os.path.join(dp, fn))
check("no implementation/dependency files under docs/specification/R3/", not bad_ext, str(bad_ext))

print()
print("ALL CHECKS PASS" if not fails else f"{len(fails)} CHECK(S) FAILED: {fails}")
sys.exit(1 if fails else 0)
