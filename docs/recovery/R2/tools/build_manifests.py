#!/usr/bin/env python3
"""Build R2 manifests from RETRIEVAL-LOG.jsonl (STORED entries).

Assigns candidate IDs in retrieval order, computes hashes/sizes
from disk, and writes SOURCE-MANIFEST.json, RAW-SHA256.txt,
DERIVED-SHA256.txt, URL-INVENTORY.json, CAPTURE-INVENTORY.json,
DUPLICATE-MAP.json and RECOVERY-STATE.json (budget update).
Classifications below are hand-assessed per candidate and are
recorded, not inferred by the script.
"""
import hashlib, json, pathlib
from datetime import datetime, timezone

ROOT = pathlib.Path(__file__).resolve().parents[1]
MAN = ROOT / "manifests"

# raw_rel -> (title, original_url, capture_ts, classification, confidence,
#             related_R1, related_AM, duplicate_class, notes)
ASSESS = {
 "raw/html/R2-kre-configurations-20080907191614.html": ("Configurations (KRE)",
   "http://www.haxial.com/products/kre/docs/configurations.html", "20080907191614",
   "PRIMARY - ORIGINAL HAXIAL PUBLICATION", "HIGH", [], ["AM-14", "AM-15"],
   "DISTINCT HISTORICAL DOCUMENT",
   "Only known Configurations page; under /kre/ only. No compiler-path capture in CDX."),
 "raw/html/R2-kre-func-impls-20081121040833.html": ("Function Implementations (KRE)",
   "http://www.haxial.com/products/kre/docs/func-impls.html", "20081121040833",
   "PRIMARY - ORIGINAL HAXIAL PUBLICATION", "HIGH", ["S02"], ["AM-09", "AM-48", "AM-24", "AM-05", "AM-17"],
   "DISTINCT HISTORICAL DOCUMENT",
   "Only known Function Implementations page; under /kre/ only."),
 "raw/html/R2-compiler-MFile-20080605011122.html": ("MFile Module (contents)",
   "http://www.haxial.com:80/products/compiler/docs/MFile.html", "20080605011122",
   "PRIMARY - ORIGINAL HAXIAL PUBLICATION", "HIGH", ["S26"], [],
   "DISTINCT HISTORICAL DOCUMENT",
   "Contents list only (11 commands); not in R1 corpus. Supports S26 MFile usage."),
 "raw/other/R2-ExampleProgram.kl.txt-20080604082514": ("ExampleProgram.kl.txt (Wayback playback wrap)",
   "http://www.haxial.com:80/products/compiler/ExampleProgram.kl.txt", "20080604082514",
   "PRIMARY - ORIGINAL HAXIAL PUBLICATION", "HIGH", ["S26"], ["AM-15"],
   "ARCHIVE-INFRASTRUCTURE VARIANT",
   "Playback response wraps the text file in Wayback HTML; see id_ capture for raw text."),
 "raw/other/R2-ExampleProgram.kl.txt-20080604082514-id_.txt": ("ExampleProgram.kl.txt (id_ raw)",
   "http://www.haxial.com:80/products/compiler/ExampleProgram.kl.txt", "20080604082514",
   "PRIMARY - ORIGINAL HAXIAL PUBLICATION", "HIGH", ["S26"], ["AM-15"],
   "FORMATTING VARIANT",
   "Content identical to S26 after CRLF and leading/trailing blank-line normalisation (267 content lines). Not raw-byte identity."),
 "raw/html/R2-compiler-download-20081011231332.html": ("Compiler download directory (2008-10-11)",
   "http://www.haxial.com:80/products/compiler/download/", "20081011231332",
   "PRIMARY - ORIGINAL HAXIAL PUBLICATION", "HIGH", [], ["AM-14"],
   "DISTINCT HISTORICAL DOCUMENT",
   "Directory listing: HaxialCompiler-0-23..0-27-MSWin.zip (2008). No zip captures in CDX."),
 "raw/html/R2-compiler-download-20080604082525.html": ("Compiler download directory (2008-06-04)",
   "http://www.haxial.com:80/products/compiler/download/", "20080604082525",
   "PRIMARY - ORIGINAL HAXIAL PUBLICATION", "HIGH", [], ["AM-14"],
   "DISTINCT HISTORICAL DOCUMENT",
   "Directory listing: HaxialCompiler_a{15–17}_MSWin.zip (range notation)."),
 "raw/html/R2-kre-download-20080725184710.html": ("KRE download directory",
   "http://www.haxial.com/products/kre/download/", "20080725184710",
   "PRIMARY - ORIGINAL HAXIAL PUBLICATION", "HIGH", [], ["AM-14"],
   "DISTINCT HISTORICAL DOCUMENT", "Same 0-23..0-25 listing as compiler/download."),
 "raw/html/R2-kre-download-old-20081121054419.html": ("KRE download/old directory",
   "http://www.haxial.com/products/kre/download/old/", "20081121054419",
   "PRIMARY - ORIGINAL HAXIAL PUBLICATION", "HIGH", [], ["AM-14"],
   "DISTINCT HISTORICAL DOCUMENT", "Lists HaxialCompiler_a{15–22}_MSWin.zip (range notation)."),
 "raw/html/R2-kre-cmd-impls-20081121022402.html": ("Command Implementations (KRE variant)",
   "http://www.haxial.com/products/kre/docs/cmd-impls.html", "20081121022402",
   "PRIMARY - ORIGINAL HAXIAL PUBLICATION", "HIGH", ["S03"], ["AM-12"],
   "SUBSTANTIVE HISTORICAL VARIANT",
   "Adds 'Options for Command Implementations': Inline, Unchecked, OverloadName, Export, Import, Stub, Predefined."),
 "raw/html/R2-kre-expressions-20080907193003.html": ("Expressions (KRE variant)",
   "http://www.haxial.com/products/kre/docs/expressions.html", "20080907193003",
   "PRIMARY - ORIGINAL HAXIAL PUBLICATION", "HIGH", ["S07"], ["AM-33"],
   "SUBSTANTIVE HISTORICAL VARIANT",
   "Reference-function catalogue (EqualRef/EqualTarget/IsNullRef/EqualNull/Deref...) in Expressions itself; no pointer-function symbols."),
 "raw/html/R2-kre-flow-control-20081121055938.html": ("Flow Control (KRE variant)",
   "http://www.haxial.com/products/kre/docs/flow-control.html", "20081121055938",
   "PRIMARY - ORIGINAL HAXIAL PUBLICATION", "HIGH", ["S08"], ["AM-50", "AM-48", "AM-63"],
   "SUBSTANTIVE HISTORICAL VARIANT",
   "Adds While/EndWhile and Early Return; Switch section substantively unchanged (still MORE INFO TO BE WRITTEN)."),
 "raw/html/R2-kre-philos-and-adv-20080907191720.html": ("Design Philosophy and Advantages (KRE variant)",
   "http://www.haxial.com/products/kre/docs/philos-and-adv.html", "20080907191720",
   "PRIMARY - ORIGINAL HAXIAL PUBLICATION", "HIGH", ["S05"], ["AM-11"],
   "SUBSTANTIVE HISTORICAL VARIANT",
   "Audience wording and C/C++ criticism differ from R1 S05 (the R1-only 'Educational institutions' line is absent in this capture); no new language rules."),
 "raw/html/R2-kre-records-tuples-20081121014653.html": ("Records and Tuples (KRE variant)",
   "http://www.haxial.com/products/kre/docs/records-tuples.html", "20081121014653",
   "PRIMARY - ORIGINAL HAXIAL PUBLICATION", "HIGH", ["S19"], ["AM-10", "AM-05", "AM-24"],
   "SUBSTANTIVE HISTORICAL VARIANT",
   "Much fuller: Create command/function, dot access, UnchangingSize/unnullable rules, embedded-type reference restriction."),
 "raw/html/R2-kre-references-20081121055343.html": ("References (KRE variant)",
   "http://www.haxial.com/products/kre/docs/references.html", "20081121055343",
   "PRIMARY - ORIGINAL HAXIAL PUBLICATION", "HIGH", ["S21"], ["AM-03", "AM-33"],
   "SUBSTANTIVE HISTORICAL VARIANT",
   "No OLD INFO banner; new reference model + reference-function catalogue (MakeRef/TargetOf/GetTargetSize/EqualNull...)."),
 "raw/html/R2-kre-variables-20081121030500.html": ("Variables (KRE variant)",
   "http://www.haxial.com/products/kre/docs/variables.html", "20081121030500",
   "PRIMARY - ORIGINAL HAXIAL PUBLICATION", "HIGH", ["S25"], ["AM-63", "AM-24", "AM-17"],
   "SUBSTANTIVE HISTORICAL VARIANT",
   "Capitalised forms; SetRef/SetPtr shortcut is contradictory in the historical source itself: prose uses \"=#\" while the following example uses \"x #= y;\" (R2A-OBS-01). Still Increment/incr only (no inc)."),
 "raw/html/R2-compiler-attrib-types-20080605083935.html": ("Variable/Attribute Types (early capture)",
   "http://www.haxial.com:80/products/compiler/docs/attrib-types.html", "20080605083935",
   "PRIMARY - ORIGINAL HAXIAL PUBLICATION", "HIGH", ["S24"], [],
   "EXACT-EXTRACTED-BODY DUPLICATE",
   "Extracted body identical to R1 S24 (205 lines, ratio 1.000); raw playback bytes differ. CDX digest differs from the R1 capture."),
 "raw/html/R2-compiler-gensyntax-20080605083958.html": ("General Syntax (early capture)",
   "http://www.haxial.com:80/products/compiler/docs/gensyntax.html", "20080605083958",
   "PRIMARY - ORIGINAL HAXIAL PUBLICATION", "HIGH", ["S09"], ["AM-02"],
   "SUBSTANTIVE HISTORICAL VARIANT (ONE-LINE CONTENT DIFFERENCE)", "Extracted body differs by 1 line from R1 S09: this capture lacks the **** TO DO **** proposing removal of { } comments. One-line substantive content variant (not formatting)."),
 "raw/html/R2-compiler-literal-numbers-20080605084000.html": ("Literal Numbers (early capture)",
   "http://www.haxial.com:80/products/compiler/docs/literal-numbers.html", "20080605084000",
   "PRIMARY - ORIGINAL HAXIAL PUBLICATION", "HIGH", ["S11"], [],
   "SUBSTANTIVE HISTORICAL VARIANT (ONE-LINE CONTENT DIFFERENCE)", "Extracted body differs by 1 line from R1 S11: this capture lacks the crtn character name (0x000D Carriage return) in one listing. One-line substantive content variant (not formatting)."),
 "raw/html/R2-compiler-literal-text-20080605084007.html": ("Literal/Quoted Text (early capture)",
   "http://www.haxial.com:80/products/compiler/docs/literal-text.html", "20080605084007",
   "PRIMARY - ORIGINAL HAXIAL PUBLICATION", "HIGH", ["S12"], [],
   "SUBSTANTIVE HISTORICAL VARIANT",
   "This captured representation lacks the Configured Literal Text Sequences section present in the R1 S12 captured representation. Authorship/revision order is undetermined; capture date is not authorship date."),
 "raw/html/R2-compiler-expressions-20080605083715.html": ("Expressions (early capture)",
   "http://www.haxial.com:80/products/compiler/docs/expressions.html", "20080605083715",
   "PRIMARY - ORIGINAL HAXIAL PUBLICATION", "HIGH", ["S07"], ["AM-33"],
   "SUBSTANTIVE HISTORICAL VARIANT", "This captured representation differs from R1 S07: pointer-symbol table entries (LessPtr <# etc.) and pointer-related Equal wording and closing References/Pointers sentences are present in R1 S07 and absent here; a reference-function catalogue (EqualRef, EqualTarget, IsNullRef, Deref, Deref2, ...) and a 'Defining Your Own Functions' section (undecided whether user functions would be implemented) are present here and absent in R1 S07; setting examples use lowercase 'set' here vs 'Set'/'set' in R1 S07. No revision order established."),
 "raw/html/R2-compiler-docs-index-20080604082520.html": ("Compiler Documentation index (early capture)",
   "http://www.haxial.com:80/products/compiler/docs/", "20080604082520",
   "PRIMARY - ORIGINAL HAXIAL PUBLICATION", "HIGH", ["S10"], [],
   "SUBSTANTIVE HISTORICAL VARIANT",
   "Module list differs from the R1 S10 captured representation: MFile is listed as present here; MImage, MWindow and MNetwork are to-be-added here (absent from R1 S10); MSocket is present in R1 S10 and absent here. This index capture also lacks links present in R1 S10 for Configurations, Function Implementations, Pointers, Command and Function References, Measurement Units, Criticisms of Other Languages, and the Standard Library Reference (Table of Content). Descriptions of MURL, MGUI, MCLI, MJPEG and MRegex differ in wording. No revision order established."),
 "raw/html/R2-compiler-landing-20081011045229.html": ("Haxial Compiler landing page",
   "http://www.haxial.com:80/products/compiler/", "20081011045229",
   "PRIMARY - ORIGINAL HAXIAL PUBLICATION", "HIGH", [], ["AM-14", "AM-15"],
   "DISTINCT HISTORICAL DOCUMENT",
   "Beta status, MSWin-only, SDK requirement, invocation: HaxialCompiler.exe \"ExampleProgram.kl\" CfgFC."),
 "raw/html/R2-kre-landing-20071115181625.html": ("KRE landing page",
   "http://www.haxial.com:80/products/kre/", "20071115181625",
   "PRIMARY - ORIGINAL HAXIAL PUBLICATION", "HIGH", [], ["AM-03", "AM-14", "AM-15"],
   "DISTINCT HISTORICAL DOCUMENT",
   "KRE = KDX Runtime Environment / KDX 2; KLCompiler.exe + KRE.exe, TestProgram.kl, .kex output."),
 "raw/html/R2-secondary-technowiki-history.html": ("Haxial KDX - History (technowiki)",
   "https://kdx.technowiki.info/history.php", None,
   "SECONDARY - RETROSPECTIVE", "MODERATE", [], [],
   "DISTINCT HISTORICAL DOCUMENT",
   "Third-party retrospective; contextual only (KRE/KDX 2, alpha releases, cessation 1 Jul-3 Aug 2009)."),
 "raw/html/R2-haxial-home-cessation-20090803062008.html": ("Haxial Software home page (cessation)",
   "http://www.haxial.com:80/", "20090803062008",
   "PRIMARY - ORIGINAL HAXIAL PUBLICATION", "HIGH", [], [],
   "DISTINCT HISTORICAL DOCUMENT",
   "Company unable to continue; software no longer distributed/sold; ownership transfer offered."),
}

def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

def main():
    stored = []
    for line in (MAN / "RETRIEVAL-LOG.jsonl").read_text().splitlines():
        e = json.loads(line)
        if e.get("result_classification") == "STORED":
            stored.append(e)
    # deduplicate by local_artifact_path (fetch writes one STORED line each)
    seen = {}
    for e in stored:
        seen[e["local_artifact_path"]] = e
    candidates = []
    for i, rel in enumerate(sorted(seen, key=lambda r: seen[r]["retrieval_timestamp"]), 1):
        cid = f"R2-S{i:03d}"
        e = seen[rel]
        p = ROOT / rel
        a = ASSESS.get(rel)
        if a is None:
            raise SystemExit(f"No assessment recorded for {rel}")
        (title, orig, cap, cls, conf, r1, ams, dup, notes) = a
        derived = f"derived/markdown/{pathlib.Path(rel).stem}.md" if rel.endswith(".html") else None
        if derived and not (ROOT / derived).exists():
            derived = None
        # R2B correction (F011): for R2-S003/R2-S024 the ASSESS cap is the
        # *requested* timestamp; the embedded/CDX capture differs. Record both
        # so capture_timestamp is always the embedded capture.
        embedded_caps = {
            "raw/html/R2-compiler-MFile-20080605011122.html": "20080605011111",
            "raw/html/R2-kre-landing-20071115181625.html": "20071216052145",
        }
        effective_cap = embedded_caps.get(rel, cap)
        entry = {
            "candidate_id": cid, "historical_title": title,
            "original_historical_url": orig, "retrieval_url": e["requested_url"],
            "capture_timestamp": effective_cap, "retrieval_timestamp": e["retrieval_timestamp"],
            "local_raw_path": rel, "local_derived_path": derived,
            "sha256": sha(p), "byte_size": p.stat().st_size,
            "mime_type": e.get("mime_type"),
            "source_classification": cls, "provenance_confidence": conf,
            "related_r1_sources": r1, "related_r2_candidates": [],
            "relevant_am_identifiers": ams, "duplicate_classification": dup,
            "known_limitations": notes}
        if effective_cap != cap:
            entry["requested_capture_timestamp"] = cap
            entry["embedded_capture_timestamp"] = effective_cap
            # R2B correction (F011): preserve the hand-applied note in
            # known_limitations so regeneration does not drop it.
            entry["known_limitations"] = (
                notes + f" R2B: capture_timestamp corrected to the embedded/CDX capture ({effective_cap}); "
                f"retrieval_url records the requested timestamp ({cap}). Raw filename is the legacy retrieval filename.")
        candidates.append(entry)
    # cross-reference related candidates sharing an original URL / R1 source
    for c in candidates:
        c["related_r2_candidates"] = [o["candidate_id"] for o in candidates
            if o is not c and (o["original_historical_url"] == c["original_historical_url"]
                               or set(o["related_r1_sources"]) & set(c["related_r1_sources"]))]
    (MAN / "SOURCE-MANIFEST.json").write_text(json.dumps(
        {"generated_utc": datetime.now(timezone.utc).isoformat(),
         "candidates": candidates}, indent=2) + "\n")
    # RAW-SHA256.txt
    lines = [f"{c['sha256']}  {c['local_raw_path']}" for c in candidates]
    (MAN / "RAW-SHA256.txt").write_text("\n".join(lines) + "\n")
    # DERIVED-SHA256.txt: all files under derived/ (deterministic, sorted)
    dlines = []
    for p in sorted(ROOT.rglob("*")):
        if p.is_file() and "derived" in p.relative_to(ROOT).parts:
            dlines.append(f"{sha(p)}  {p.relative_to(ROOT).as_posix()}")
    (MAN / "DERIVED-SHA256.txt").write_text("\n".join(dlines) + "\n")
    # URL-INVENTORY.json from LINK-MAP + CDX distinct originals
    linkmap = json.loads((ROOT.parents[2] / "docs/reference/LINK-MAP.json").read_text())
    urls = {}
    for l in linkmap["links"]:
        urls.setdefault(l["historical_destination"], {"sources": set(), "local_resolution": l["local_resolution"]})
        urls[l["historical_destination"]]["sources"].add(l["source"])
    for f in sorted((ROOT / "discovery").glob("cdx-*.json")):
        for cap in json.loads(f.read_text())["captures"]:
            urls.setdefault(cap[1], {"sources": set(), "local_resolution": "cdx-only"})
            urls[cap[1]]["sources"].add(f"CDX:{f.name}")
    (MAN / "URL-INVENTORY.json").write_text(json.dumps(
        {"distinct_historical_destinations": len(urls),
         "urls": [{"historical_destination": k, "local_resolution": v["local_resolution"],
                   "referenced_by": sorted(v["sources"])} for k, v in sorted(urls.items())]},
        indent=1) + "\n")
    # CAPTURE-INVENTORY.json from the three main CDX files
    caps = {}
    for name in ["cdx-compiler-prefix.json", "cdx-kre.json", "cdx-haxial-root.json"]:
        for cap in json.loads((ROOT / "discovery" / name).read_text())["captures"]:
            key = (cap[0], cap[1])
            caps.setdefault(key, {"timestamp": cap[0], "original": cap[1],
                                  "statuscode": cap[2], "mimetype": cap[3],
                                  "digest": cap[4], "length": cap[5]})
    # R2B.1 (F011): associate a candidate with a CDX capture only when BOTH
    # the original URL and the embedded (effective) capture timestamp match.
    # Associating by URL alone assigned every capture of a URL to one
    # candidate (overwriting e.g. R2-S004 with R2-S005 and R2-S006 with
    # R2-S007, and assigning all four kre/ captures to R2-S024). The
    # ExampleProgram capture is shared by two raw artifacts (playback
    # wrap R2-S004 and id_ raw R2-S005), so candidate_ids lists all
    # matches; candidate_id retains the first match for compatibility.
    cand_by_capture = {}
    for c in candidates:
        cand_by_capture.setdefault(
            (c["original_historical_url"], c["capture_timestamp"]), []).append(c["candidate_id"])
    for v in caps.values():
        ids = cand_by_capture.get((v["original"], v["timestamp"]), [])
        v["candidate_ids"] = ids
        v["candidate_id"] = ids[0] if ids else None
    (MAN / "CAPTURE-INVENTORY.json").write_text(json.dumps(
        {"distinct_digest_captures_in_main_indexes": len(caps),
         "note": "Built from CDX queries with collapse=digest, statuscode:200; "
                 "same-digest captures under /compiler/ and /kre/ are one content. "
                 "candidate_ids is assigned only when original URL AND embedded capture "
                 "timestamp both match a candidate (R2B.1); unassigned captures have null. No final response URL is recorded by the fetcher.",
         "captures": sorted(caps.values(), key=lambda x: (x["original"], x["timestamp"]))},
        indent=1) + "\n")
    # DUPLICATE-MAP.json
    (MAN / "DUPLICATE-MAP.json").write_text(json.dumps(
        {"candidates": [{"candidate_id": c["candidate_id"],
                         "related_r1_sources": c["related_r1_sources"],
                         "duplicate_classification": c["duplicate_classification"],
                         "related_r2_candidates": c["related_r2_candidates"],
                         "notes": c["known_limitations"]} for c in candidates],
         "same_digest_compiler_kre_pages_not_fetched": [
            "MArray.html", "MText.html", "MURL.html", "arith-overflow.html",
            "attrib-types.html (2009-07 digest ABJT...)", "errors.html",
            "gensyntax.html",
            "literal-numbers.html (2009-04 digest VCX...)", "literal-text.html (2009-02 digest N6B...)",
            "oper-prec.html", "refsubsets.html", "translate.html",
            "docs index (digest MACWSGTMOBEUU3NJIGHRMV7UZP53SDCY)"],
         "same_digest_note": "13 shared basenames (12 documentation pages + docs index) share a CDX digest across the compiler and KRE trees in the preserved status-200, digest-collapsed CDX indexes. Shared digest establishes identical archived payload, not identical Wayback playback bytes. The shared digest is a property of a specific capture in each tree: for attrib-types, literal-numbers and literal-text the shared digest is the later capture in each tree (ABJT..., VCX..., N6B...), not the R2-S017/R2-S019/R2-S020 candidate captures; gensyntax shares the early JX4J... digest."},
        indent=1) + "\n")
    # RECOVERY-STATE.json (budget from fetch tool state, candidate allocation added)
    state = json.loads((MAN / "RECOVERY-STATE.json").read_text())
    state.update({"next_candidate_id": len(candidates) + 1,
                  "candidates_assigned": [c["candidate_id"] for c in candidates],
                  "last_updated_utc": datetime.now(timezone.utc).isoformat(),
                  "pending_targets": [
                      "HCLibDoc html/*.htm detail pages (588): no status-200 CDX capture in the recorded queries; 2 sampled fetches returned 404. Targeted follow-up in R2C only.",
                      "HaxialCompiler-*.zip distributions: directory listings recovered; no status-200 CDX captures for any listed .zip in the recorded queries. Targeted follow-up in R2C only.",
                      "Module pages: 24 absent in the union inventory (28 names, 4 held): no status-200 CDX captures found in the recorded queries. Targeted follow-up in R2C only.",
                      "Compiler-path configurations.html / func-impls.html: no status-200 CDX captures in the recorded queries (KRE versions recovered)",
                      "S17 op-pref-form.gif: no CDX captures found in the recorded queries"]})
    (MAN / "RECOVERY-STATE.json").write_text(json.dumps(state, indent=2, sort_keys=True) + "\n")
    print(f"{len(candidates)} candidates; {len(dlines)} derived files")

if __name__ == "__main__":
    main()
