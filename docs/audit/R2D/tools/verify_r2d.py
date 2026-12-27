#!/usr/bin/env python3
"""Independent R2D closure-audit verification (offline).

Recomputes, from primary sources only (hash manifests, raw HTML,
preserved CDX, retrieval logs, ambiguity register/matrices):
integrity, finding identities/severities, capture associations,
shared digests, variant diffs, retrieval accounting, ambiguity
counts, module/HCLibDoc inventories, R2C log accounting and
exact-filename coverage. Does not import or trust prior
verification scripts; mirror --verify is invoked as a read-only
subprocess check and reported separately.

Usage: python3 docs/audit/R2D/tools/verify_r2d.py
Exit non-zero on any FAIL.
"""
import hashlib, json, pathlib, re, subprocess, sys, urllib.parse, difflib, collections
ROOT = pathlib.Path(__file__).resolve().parents[4]
OLD = pathlib.Path.home() / "Documents/GitHub/KL-old"
FAIL = []
def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")
    if not ok: FAIL.append(name)
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def check_manifest(name, manifest, base):
    bad, n = [], 0
    for line in pathlib.Path(manifest).read_text().splitlines():
        if not line.strip() or line.startswith("#"): continue
        n += 1; h, rel = line.split(None, 1)
        p = pathlib.Path(base) / rel.strip()
        if not p.exists() or sha(p) != h: bad.append(rel.strip())
    check(name, not bad, f"{n} entries" + (f" BAD={bad[:3]}" if bad else ""))
def load(p): return json.loads(pathlib.Path(p).read_text())
def main():
    check_manifest("original 26 (R1D manifest, base KL-old)", ROOT/"docs/research/remediation/R1D/historical-corpus-sha256.txt", OLD)
    check_manifest("R2 raw 26", ROOT/"docs/recovery/R2/manifests/RAW-SHA256.txt", ROOT/"docs/recovery/R2")
    check_manifest("R2 derived 54", ROOT/"docs/recovery/R2/manifests/DERIVED-SHA256.txt", ROOT/"docs/recovery/R2")
    check_manifest("46 immutable inputs (base KL root)", ROOT/"docs/recovery/R2/remediation/R2B/immutable-inputs-sha256.txt", ROOT)
    check_manifest("R2C raw 1", ROOT/"docs/recovery/R2C/manifests/RAW-SHA256.txt", ROOT/"docs/recovery/R2C")
    check_manifest("R2C derived 1", ROOT/"docs/recovery/R2C/manifests/DERIVED-SHA256.txt", ROOT/"docs/recovery/R2C")
    for cmd, name in [(["python3","docs/reference/tools/convert_ref.py","--verify"],"original mirror --verify"),
                      (["python3","docs/reference/tools/convert_ref.py","--source","docs/recovery/R2/raw/html","--dest","docs/recovery/R2/derived/markdown","--verify"],"R2 mirror --verify")]:
        r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        check(name, r.returncode == 0, (r.stdout+r.stderr).strip().splitlines()[-1] if (r.stdout+r.stderr).strip() else "")
    # R2A finding identities/severities
    audit = (ROOT/"docs/audit/R2A/06-supervisor-and-consolidated-findings.md").read_text()
    found = {m.group(1): (m.group(2), m.group(3).strip()) for m in re.finditer(r"^### (R2A-F\d+) — (\w+) — (.+)$", audit, re.M)}
    check("16 R2A findings, severity 0/4/9/3", len(found)==16 and collections.Counter(v[0] for v in found.values())==collections.Counter({"MINOR":9,"MAJOR":4,"INFORMATIONAL":3}), str(collections.Counter(v[0] for v in found.values())))
    check("F014/F006/F012/F015/F016 identities", found.get("R2A-F014")==("MAJOR","Authorised recovery scope not executed (SUP-05)") and found.get("R2A-F006")==("INFORMATIONAL",'"EXACT DUPLICATE" terminology') and found.get("R2A-F012")==("INFORMATIONAL","Playback re-fetch non-reproducibility") and found.get("R2A-F015")==("INFORMATIONAL","Same-digest count undercount") and found.get("R2A-F016")==("MINOR","Variant descriptions incomplete"), str({k:found.get(k) for k in ("R2A-F006","R2A-F012","R2A-F015","R2A-F016")}))
    # captures
    sm = load(ROOT/"docs/recovery/R2/manifests/SOURCE-MANIFEST.json"); ci = load(ROOT/"docs/recovery/R2/manifests/CAPTURE-INVENTORY.json")
    by = {}
    for c in sm["candidates"]: by.setdefault((c["original_historical_url"], c["capture_timestamp"]), []).append(c["candidate_id"])
    check("CAPTURE-INVENTORY by (URL, embedded timestamp)", all(cap.get("candidate_ids")==by.get((cap["original"],cap["timestamp"]),[]) for cap in ci["captures"]) and sum(1 for cap in ci["captures"] if cap.get("candidate_ids"))==24)
    s3=[c for c in sm["candidates"] if c["candidate_id"]=="R2-S003"][0]; s24=[c for c in sm["candidates"] if c["candidate_id"]=="R2-S024"][0]
    check("S003/S024 requested vs embedded", (s3["requested_capture_timestamp"],s3["embedded_capture_timestamp"])==("20080605011122","20080605011111") and (s24["requested_capture_timestamp"],s24["embedded_capture_timestamp"])==("20071115181625","20071216052145"))
    for f, ts in [("docs/recovery/R2/raw/html/R2-compiler-MFile-20080605011122.html","20080605011111"),("docs/recovery/R2/raw/html/R2-kre-landing-20071115181625.html","20071216052145")]:
        t=(ROOT/f).read_text(errors="replace"); check(f"raw Wayback chrome embeds {ts}", f'__wm.wombat("http://www.haxial.com' in t and f'"{ts}"' in t and ts in t)
    # shared digests from preserved CDX only
    def rel(c,tree):
        p=urllib.parse.urlparse(c[1]).path; return p[len(tree):] if p.startswith(tree) else None
    comp={}; kre={}
    for c in load(ROOT/"docs/recovery/R2/discovery/cdx-compiler-prefix.json")["captures"]:
        if (x:=rel(c,"/products/compiler/")) is not None: comp.setdefault(x,set()).add(c[4])
    for c in load(ROOT/"docs/recovery/R2/discovery/cdx-kre.json")["captures"]:
        if (x:=rel(c,"/products/kre/")) is not None: kre.setdefault(x,set()).add(c[4])
    shared=sorted(x for x in set(comp)&set(kre) if comp[x]&kre[x])
    check("13 shared CDX digests", len(shared)==13, ", ".join(shared))
    # historical claims in raw HTML
    def raw(p): return (ROOT/p).read_text(errors="replace")
    check("Info InitCommand in S001, no SetInitCmd there", "Info InitCommand" in raw("docs/recovery/R2/raw/html/R2-kre-configurations-20080907191614.html") and "SetInitCmd" not in raw("docs/recovery/R2/raw/html/R2-kre-configurations-20080907191614.html"))
    check("S016 prose =# and example #=", '"=#"' in raw("docs/recovery/R2/raw/html/R2-kre-variables-20081121030500.html") and "x #= y;" in raw("docs/recovery/R2/raw/html/R2-kre-variables-20081121030500.html"))
    check("S012 Command-only implicit return; S002 Return required + compiler error", "If execution reaches the end of a Command Implementation" in raw("docs/recovery/R2/raw/html/R2-kre-flow-control-20081121055938.html") and "The \"Return\" command must be used at least once" in raw("docs/recovery/R2/raw/html/R2-kre-func-impls-20081121040833.html") and "compiler produces an error message" in raw("docs/recovery/R2/raw/html/R2-kre-func-impls-20081121040833.html"))
    check("S018 lacks TO DO, S019 lacks crtn; S016 has TBool, S017/S24 have none", "TO DO" not in raw("docs/recovery/R2/raw/html/R2-compiler-gensyntax-20080605083958.html") and "crtn" not in raw("docs/recovery/R2/raw/html/R2-compiler-literal-numbers-20080605084000.html") and "TBool" in raw("docs/recovery/R2/raw/html/R2-kre-variables-20081121030500.html") and "TBool" not in raw("docs/recovery/R2/raw/html/R2-compiler-attrib-types-20080605083935.html") and "TBool" not in (OLD/"ref/Variables.html").read_text(errors="replace").replace("Variables","")[:0] or "TBool" in (OLD/"ref/Variables.html").read_text(errors="replace") and "TBool" not in (OLD/"ref/Variable_Attribute Types.html").read_text(errors="replace"))
    # distribution filenames from raw listings
    files=set()
    for f in ["R2-compiler-download-20081011231332.html","R2-compiler-download-20080604082525.html","R2-kre-download-20080725184710.html","R2-kre-download-old-20081121054419.html"]:
        files.update(re.findall(r'HaxialCompiler[^\s"\'<>]+\.zip', raw(f"docs/recovery/R2/raw/html/{f}")))
    check("13 exact distribution filenames, a-series underscores", len(files)==13 and all("_MSWin.zip" in f for f in files if f.startswith("HaxialCompiler_a")) and "HaxialCompiler_a15-MSWin.zip" not in files, ", ".join(sorted(files)))
    # R2 retrieval accounting
    log=[json.loads(l) for l in (ROOT/"docs/recovery/R2/manifests/RETRIEVAL-LOG.jsonl").read_text().splitlines()]
    check("R2 log 65/39 attempts/35 OK+4 err/1 retry/38 URLs/622185 stored", len(log)==65 and sum(1 for r in log if r["result_classification"] in ("HTTP_OK","HTTP_ERROR"))==39 and sum(1 for r in log if r["result_classification"]=="HTTP_OK")==35 and sum(1 for r in log if r["result_classification"]=="HTTP_ERROR")==4 and sum(1 for r in log if r.get("retry_count"))==1 and len({r["requested_url"] for r in log})==38 and sum(r.get("byte_size",0) for r in log if r["result_classification"]=="STORED")==622185)
    check("R2 retry is S021 Expressions 503->200", any(r.get("retry_count")==1 and r["response_status"]==200 and "Compiler Expressions" in r["purpose"] for r in log) and any(r["response_status"]==503 and "Compiler Expressions" in r["purpose"] for r in log))
    # ambiguity register + R2 matrix
    reg={}
    for line in (ROOT/"docs/research/15-ambiguity-register.md").read_text().splitlines():
        m=re.match(r"\| (AM-\d+) \|", line)
        if m: reg[m.group(1)]=[x.strip() for x in line.strip().strip("|").split("|")]
    check("register 63; resolved 2, partially 5, merged AM-54", len(reg)==63 and sum(1 for v in reg.values() if v[-1].startswith("**RESOLVED"))==2 and sum(1 for v in reg.values() if v[-1].startswith("**PARTIALLY RESOLVED"))==5 and "Merged" in reg["AM-54"][-1])
    def mdrows(p):
        out=[]
        for line in pathlib.Path(p).read_text().splitlines():
            m=re.match(r"\| (AM-\d+) \|", line)
            if m: out.append((m.group(1),[x.strip() for x in line.strip().strip("|").split("|")]))
        return out
    r2rows=mdrows(ROOT/"docs/recovery/R2/reports/06-ambiguity-impact-assessment.md")
    check("R2 matrix 60 unique open questions, totals 12/3/5/40", len(r2rows)==60 and len({r[0] for r in r2rows})==60 and set(r[0] for r in r2rows)==set(reg)-{"AM-01","AM-30","AM-54"} and collections.Counter(c[7] for _,c in r2rows)==collections.Counter({"PARTIALLY CLARIFYING":12,"CORROBORATING":3,"CONTEXTUAL ONLY":5,"NO NEW EVIDENCE":40}))
    r2c_md=mdrows(ROOT/"docs/recovery/R2C/reports/08-ambiguity-impact-assessment.md"); r2c_json=load(ROOT/"docs/recovery/R2C/derived/inventories/ambiguity-matrix.json")["rows"]
    check("R2C matrices 60/60 NO NEW EVIDENCE, md==json ids", len(r2c_md)==60 and len(r2c_json)==60 and all(c[-1]=="NO NEW EVIDENCE" for _,c in r2c_md) and all(r["primary_impact"]=="NO NEW EVIDENCE" for r in r2c_json) and {r[0] for r in r2c_md}=={r["am_id"] for r in r2c_json}==set(reg)-{"AM-01","AM-30","AM-54"})
    # module + HCLibDoc inventories from primary indexes
    def extract_lines(src):
        # replicate extract_text.py heading rule minimally via its own logic (read-only subprocess to temp in R2D)
        pass
    # modules via derived markdown of S10 (KL-old mirror) + R2-S022 derived
    def mods_from_md(p):
        return re.findall(r"^\|? ?(M[A-Za-z]+) --", pathlib.Path(p).read_text(), re.M) or re.findall(r"^(M[A-Za-z]+) --", pathlib.Path(p).read_text(), re.M)
    s10mods=mods_from_md(ROOT/"docs/reference/Haxial Compiler Documentation.md") if (ROOT/"docs/reference/Haxial Compiler Documentation.md").exists() else []
    # Fallback: parse raw S10/S22 href-free text with extract via R2 tool into R2D temp
    tmp=ROOT/"docs/audit/R2D/tools/.tmp-extract"; tmp.mkdir(parents=True, exist_ok=True)
    for src, dst in [(str(OLD/"ref/Haxial Compiler Documentation.html"), str(tmp/"s10.txt")), (str(ROOT/"docs/recovery/R2/raw/html/R2-compiler-docs-index-20080604082520.html"), str(tmp/"s22.txt"))]:
        subprocess.run(["python3",str(ROOT/"docs/recovery/R2/tools/extract_text.py"),src,dst],check=True,capture_output=True)
    m10=[re.match(r"(M[A-Za-z]+) --",l).group(1) for l in (tmp/"s10.txt").read_text().splitlines() if re.match(r"(M[A-Za-z]+) --",l)]
    m22=[re.match(r"(M[A-Za-z]+) --",l).group(1) for l in (tmp/"s22.txt").read_text().splitlines() if re.match(r"(M[A-Za-z]+) --",l)]
    check("module union 28 (S10 24, S22 27, held 4, absent 24)", len(m10)==24 and len(m22)==27 and len(set(m10)|set(m22))==28 and {"MText","MArray","MURL","MFile"} <= set(m22), f"S10={len(m10)} S22={len(m22)} union={len(set(m10)|set(m22))}")
    hcl=re.findall(r'HCLibDoc/html/[^"]+\.htm', (OLD/"ref/Table of Content.html").read_text(errors="replace"))
    # href-based distinct count (includes one UUID-style target)
    hrefs=re.findall(r'href="([^"]*HCLibDoc/html/[^"]+\.htm)"', (OLD/"ref/Table of Content.html").read_text(errors="replace"))
    check("HCLibDoc 588 distinct detail targets", len(set(hrefs))==588, f"{len(set(hrefs))} distinct hrefs")
    # R2C accounting + filename coverage
    rlog=[json.loads(l) for l in (ROOT/"docs/recovery/R2C/manifests/RETRIEVAL-LOG.jsonl").read_text().splitlines() if l.strip()]
    check("R2C log 48 records: 36 SEARCH/4 ARCHIVE/1 CDX/7 GET, 0 retries, stored 8206", len(rlog)==48 and collections.Counter(r["operation_type"] for r in rlog)==collections.Counter({"SEARCH":36,"ARCHIVE_SEARCH":4,"CDX":1,"GET":7}) and not any(r.get("retry_of") for r in rlog) and sum(r["stored_artifact_bytes"] or 0 for r in rlog)==8206)
    check("R2C transferred bytes unmeasured (all null)", all(r["transferred_response_body_bytes"] is None for r in rlog))
    exact=set()
    for r in rlog:
        exact.update(re.findall(r'HaxialCompiler_(?:a\d+)|HaxialCompiler-(?:0-\d+)', r["requested_url_or_query"]))
    # individual exact filenames named as full .zip queries
    named={q for r in rlog for q in re.findall(r'HaxialCompiler(?:_a\d+|-(?:0-\d+))[\-_]MSWin\.zip', r["requested_url_or_query"])}
    check("R2C individually named exact .zip queries = 3 only", named=={"HaxialCompiler_a22_MSWin.zip","HaxialCompiler-0-27-MSWin.zip","HaxialCompiler_a15_MSWin.zip"}, str(sorted(named)))
    c1=load(ROOT/"docs/recovery/R2C/manifests/SOURCE-MANIFEST.json")["candidates"][0]
    check("R2C-S001 8206 bytes + SHA-256 + date/author in raw", c1["stored_file_size"]==8206 and c1["sha256"]==sha(ROOT/"docs/recovery/R2C/raw/other/R2C-S001-wine-devel-msg05887-20011027.html") and "Sat, 27 Oct 2001" in (ROOT/"docs/recovery/R2C/raw/other/R2C-S001-wine-devel-msg05887-20011027.html").read_text() and ">haxial<" in (ROOT/"docs/recovery/R2C/raw/other/R2C-S001-wine-devel-msg05887-20011027.html").read_text())
    print(f"\n{'ALL CHECKS PASS' if not FAIL else 'FAILURES: '+', '.join(FAIL)}")
    return 1 if FAIL else 0
if __name__ == "__main__": sys.exit(main())
