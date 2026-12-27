# 02 — R2A Finding Closure Matrix

Authority: `docs/audit/R2A/06-supervisor-and-consolidated-findings.md`
for all identifiers, titles, severities, defects, and remediation
requirements. All 16 headings were extracted and checked
independently (`tools/verify_r2d.py`). Original severity totals
recomputed: **CRITICAL 0, MAJOR 4, MINOR 9, INFORMATIONAL 3**.

Dispositions are independent closure judgements, not remediation
self-assessments. `CLOSED — ORIGINAL AUDIT CORRECTION` is not used:
no finding required correction of the original audit itself.

## 1. All 16 findings

| Finding | Exact original title | Sev. | R2B action | R2B.1 action | R2C action | Current evidence (independent) | Disposition |
|---|---|---|---|---|---|---|---|
| R2A-F001 | Unsupported historical chronology (SUP-01) | MAJOR | Chronology wording purged from reports/manifests/`build_manifests.py`; AM-23 claim withdrawn | Verified; no residual | None needed | Reports 03/04/06/09/10 use captured-representation language; stale searches find only correction notices; AM-23 row is NO NEW EVIDENCE with explicit non-chronology rationale. | **CLOSED** |
| R2A-F002 | `Info SetInitCmd` misnamed | MINOR | Reports 05, 06 corrected | Verified | None | Raw R2-S001 contains `Info InitCommand` (heading + examples), no `SetInitCmd`; reports 05/06 and AM-15 row preserve the distinct S26 `SetInitCmd`. | **CLOSED** |
| R2A-F003 | `=#` / `#=` contradiction unreported (SUP-03) | MINOR | Both forms recorded; R2A-OBS-01 | Verified | None | Raw R2-S016: prose `"=#"`, example `x #= y;`. Reports 04/05/06 and DUPLICATE-MAP record both; no canonical form selected anywhere. | **CLOSED** |
| R2A-F004 | Implicit return overgeneralised | MINOR | Reports 05, 06 qualified | Verified | None | Raw R2-S012: implicit return only "end of a Command Implementation"; raw R2-S002: `Return` must be used at least once in Function Implementations, compiler error otherwise. Report 05 §5 states both. | **CLOSED** |
| R2A-F005 | "FORMATTING VARIANT" misclassifications | MINOR | Reclassified (initially as "MINOR … VARIANT") | Renamed to SUBSTANTIVE HISTORICAL VARIANT (ONE-LINE CONTENT DIFFERENCE); aggregate recomputed as 12 | None | Independently reproduced: S018 differs by exactly the `**** TO DO ****` curly-bracket line (99 vs 100, ratio 0.995); S019 by exactly `crtn` (188/188, ratio 0.995). Classifications in manifests/reports match. | **CLOSED** |
| R2A-F006 | "EXACT DUPLICATE" terminology | INFORMATIONAL | Manifest value already `EXACT-EXTRACTED-BODY DUPLICATE` (attributed wrongly to shared digests) | Identity/severity corrected; extracted-body vs raw-byte distinction stated in reports 03/04/08 | None | S017 extracted body identical to S24 (205 lines, ratio 1.000, independently reproduced); raw bytes and CDX digests differ. Terminology is now qualified everywhere it appears. | **CLOSED** |
| R2A-F007 | Ambiguity-impact assessment misalignments and coverage gaps | MAJOR | Binary 11/49 rewrite (with AM-05/AM-46 errors, AM-40 mislabel) | Complete 60-row matrix in report `06` (12/3/5/40) | R2C 60-row matrix (all NO NEW EVIDENCE) | Matrix completeness, question/disposition fidelity (58/60 verbatim; AM-24/AM-50 paraphrased but recognisable), and totals independently verified. **Residual defect:** AM-31 row cites R2-S017/S24 for `TBool` statements that exist only in S25/R2-S016 (see `04` §3, R2D-F003). Classification (NO NEW EVIDENCE) remains defensible, but the evidence cell is wrong, so the remediation is not fully closed. | **PARTIALLY CLOSED** |
| R2A-F008 | Module accounting conflation (SUP-04) | MINOR | Union 28/4/24 recorded | Verified | R2C report 05 repeats union | Independently extracted module lists: S10 24 names, S22 27 names, union 28; held MText/MArray/MURL (R1) + MFile (R2-S003 contents only); absent 24. Both the R1-only (24/3/21) and union (28/4/24) inventories are stated separately. | **CLOSED** |
| R2A-F009 | Overstated negative archive conclusions (SUP-02) | MAJOR | Negatives qualified to recorded query scope | Verified | R2C negatives mostly qualified; one exclusivity overstatement remains (R2D-F004) | R2 reports 00/02/07/09/10 state status-200/digest-collapsed, recorded-query scope throughout; R2A unfiltered-CDX results incorporated. The R2C "only via…" phrasing is an R2C defect, not a failure of the R2 qualification. | **CLOSED** |
| R2A-F010 | Request/byte accounting misstatements (SUP-06) | MINOR | Counts corrected (retry initially misstated as 500/S012) | Corrected to 503, R2-S021 Expressions | None | Independently recomputed from `RETRIEVAL-LOG.jsonl`: 65 rows, 39 attempts (35 HTTP_OK + 4 errors: 2×404, 1×403, 1×503), 1 retry (503→200, R2-S021), 38 unique requested URLs, 622,185 stored-artifact bytes only; 35 HTTP_OK = 9 CDX + 26 artifact fetches. | **CLOSED** |
| R2A-F011 | Capture-timestamp traceability (requested ≠ embedded) | MINOR | Manifest/catalogue corrected; `CAPTURE-INVENTORY.json` not yet fixed | By-(URL, embedded timestamp) association; `build_manifests.py` fixed | None | Raw Wayback chrome embeds `20080605011111` (S003) and `20071216052145` (S024); manifests record both requested and embedded values; CAPTURE-INVENTORY assigns exactly 24 captures, shared ExampleProgram capture for S004+S005, S025 unassigned; isolated regeneration reproduces associations. | **CLOSED** |
| R2A-F012 | Playback re-fetch non-reproducibility | INFORMATIONAL | Attributed wrongly to ExampleProgram.kl equivalence | Identity corrected; qualification added to reports 03, 08 | None | Reports distinguish stored-response SHA-256 integrity, non-reproducible future playback, CDX digest stability, and extracted-body equality. No new playback download was performed (correctly, per R2D instruction). | **CLOSED** |
| R2A-F013 | Derived frontmatter provenance defects | MINOR | `r2b_fix_derived_metadata.py` corrected 24 files | Verified; no derived file modified in R2B.1 | None | S025 front matter now carries the live third-party URL, empty Wayback fields, and correction note; all 24 derived files carry the R2-specific provenance note; `DERIVED-SHA256.txt` 54/54 and mirror `--verify` pass. | **CLOSED** |
| R2A-F014 | Authorised recovery scope not executed (SUP-05) | MAJOR | Bounded R2C handoff only (deferred) | Remains deferred | Investigation executed (48 log records, 1 candidate) | Meaningful investigation occurred across all six categories, but only 3 of 13 exact distribution filenames have individually logged exact searches; the distribution inventory overclaims per-file exact searches (see `05`). Bundled-documentation was legitimately blocked by distribution absence. | **PARTIALLY CLOSED** |
| R2A-F015 | Same-digest count undercount | INFORMATIONAL | 13-basename correction performed under wrong label | Identity corrected; list re-verified from preserved CDX; specific-capture qualification added | None | Independently recomputed from `cdx-compiler-prefix.json` + `cdx-kre.json`: exactly 13 shared basenames (12 pages + docs index), with the attrib-types/literal-numbers/literal-text shared digests belonging to later captures, not the candidate captures. | **CLOSED** |
| R2A-F016 | Variant descriptions incomplete | MINOR | S022 links partially added; S021 left vague | Complete S021/S022 descriptions in report `04` §6, manifests, `build_manifests.py` | None | Independently verified presence/absence: S021 pointer-symbol table absent, reference catalogue + "Defining Your Own Functions" (undecided) present; S022 link/module/description differences exactly as described (47 vs 51 lines, ratio 0.776). | **CLOSED** |

## 2. Final closure totals (recomputed)

| Disposition | Count | Findings |
|---|---:|---|
| CLOSED | 14 | F001, F002, F003, F004, F005, F006, F008, F009, F010, F011, F012, F013, F015, F016 |
| PARTIALLY CLOSED | 2 | F007, F014 |
| OPEN | 0 | — |
| BLOCKED — INDEPENDENT VERIFICATION UNAVAILABLE | 0 | — |
| CLOSED — ORIGINAL AUDIT CORRECTION | 0 | — |
| **Total** | **16** | |

This supersedes the remediation self-assessment of 15 remediated /
1 deferred: F007 is not fully closed (AM-31 evidence cell) and F014
is only partially closed (R2C coverage traceability).

## 3. R2B.1 supervisor findings (all independently verified)

| Finding | Subject | Disposition | Independent basis |
|---|---|---|---|
| R2B-SUP-01 | Incorrect finding identities/severities (F006, F012, F015, F016) | **CLOSED** | All 16 headings extracted from R2A `06`; corrected R2B `01` matches exactly (verified by `verify_r2d.py`); disposition totals recomputed 15/1 in R2B.1's own terms, 14 closed + 2 partial in R2D terms. |
| R2B-SUP-02 | Incomplete capture inventory reconciliation | **CLOSED** | By-(URL, embedded timestamp) association verified against all 2,357 captures; 24 assigned; shared S004/S005 capture; S025 unassigned; fixture self-test passes; isolated regeneration reproduces associations. |
| R2B-SUP-03 | Incomplete S021/S022 variant descriptions | **CLOSED** | Presence/absence checks against raw HTML and `extract_text.py` diffs reproduce the `04` §6 descriptions exactly (see F016). |
| R2B-SUP-04 | Incorrect AM-05 / AM-46 mappings | **CLOSED** | AM-05 is PARTIALLY CLARIFYING on capitalised syntax-generation evidence; AM-46 is CONTEXTUAL ONLY (`Create[TPerson]` is not a constant initialisation). Rows verified against the register. |
| R2B-SUP-05 | Incorrect AM-40 description | **CLOSED** | AM-40 is variadic comparisons (`Less[a,b,c]`), not operator precedence; row correctly classified NO NEW EVIDENCE. AM-19 also corrected (sign-vs-operator tokenisation). |
| R2B-SUP-06 | Missing complete individual ambiguity-impact matrix | **CLOSED** | Exactly 60 unique primary rows = the 60 open questions; exclusive totals recomputed 12/3/5/40; AM-01/AM-30/AM-54 separately accounted. (Matrix *completeness* is closed; the AM-31 evidence cell is an F007 residual, not a SUP-06 gap.) |
| R2B-SUP-07 | Missing AM-02 relationship to R2-S018 | **CLOSED** | AM-02 is PARTIALLY CLARIFYING: S018 lacks exactly the `**** TO DO ****` curly-bracket removal proposal present in S09 (independently diffed); absence is not treated as proof of removal/abandonment. |
| R2B-SUP-08 | Incorrect subsequent phase ordering | **CLOSED** | Authorised sequence R2B.1 → R2C → R2D → formal R2 acceptance/corpus admission → R3 → R4 → R5 → D1 → M1 is recorded in corrected R2B `07` and R2 report `10`; unsupported independent-development characterisation removed from reports `04` §5 and `09` §2. |

**R2B.1 supervisor closure totals: 8 CLOSED, 0 partially closed,
0 open.**

## 4. Remaining obligations

1. F007: correct the AM-31 evidence cell in R2 report `06` (cite
   R2-S016; state S017/S24 contain no `TBool` statements). Totals
   need not change.
2. F014: complete the narrow exact-filename investigation in `05`
   §6 before F014 can be closed.
