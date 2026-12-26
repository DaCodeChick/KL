# Phase R2B — Finding Disposition Matrix

**R2B.1 correction notice.** This matrix was corrected in Phase
R2B.1. The committed R2B version mis-associated F006, F012, F015
and F016 with unrelated defects, gave F006/F015/F016 the wrong
severity, and recorded a 14/1/1 disposition distribution that did
not survive identity reconciliation. Identities, titles and
severities below are taken from the committed R2A audit
(`docs/audit/R2A/06-supervisor-and-consolidated-findings.md`),
which is the authority for finding identity. Dispositions marked
"(completed in R2B.1)" were incomplete in the committed R2B state
and are closed by the R2B.1 corrections recorded in
`docs/recovery/R2/remediation/R2B.1/`. The original committed R2B
state remains in Git history.

All 16 R2A findings are addressed. No finding was silently dropped.

| Finding | Exact original title | Original severity | Disposition | Evidence / location |
|---|---|---|---|---|
| R2A-F001 | Unsupported historical chronology | MAJOR | **REMEDIATED** | `02` §1; reports 03, 04, 05, 06, 09, 10; `SOURCE-MANIFEST.json`, `DUPLICATE-MAP.json`, `build_manifests.py` |
| R2A-F002 | `Info SetInitCmd` misnamed | MINOR | **REMEDIATED** | `02` §2; reports 05, 06 |
| R2A-F003 | `=#` / `#=` contradiction unreported | MINOR | **REMEDIATED** (preserved as historical contradiction; no canonical form selected) | `02` §3; reports 04, 05, 06; manifests |
| R2A-F004 | Implicit return overgeneralised | MINOR | **REMEDIATED** | `02` §4; reports 05, 06 |
| R2A-F005 | "FORMATTING VARIANT" misclassifications | MINOR | **REMEDIATED** (terminology completed in R2B.1: one-line substantive historical content variants, not "minor") | `03` §1 (as corrected by R2B.1); reports 01, 02, 04; manifests |
| R2A-F006 | "EXACT DUPLICATE" terminology | INFORMATIONAL | **REMEDIATED** (completed in R2B.1: R2B performed the shared-digest correction under this label; the extracted-body terminology correction itself — `EXACT-EXTRACTED-BODY DUPLICATE` for R2-S017, distinguishing extracted-body equality from raw-byte identity — was already in the manifests and is now correctly attributed here) | `03` §1 (as corrected by R2B.1); reports 04; `DUPLICATE-MAP.json`, `SOURCE-MANIFEST.json` |
| R2A-F007 | Ambiguity-impact assessment misalignments and coverage gaps | MAJOR | **REMEDIATED** (completed in R2B.1: R2B's 11/49 binary assessment included AM-05 and AM-46 for wrong reasons, omitted AM-02/AM-17 assessments, and mislabelled AM-40; R2B.1 replaced it with the complete 60-row matrix in report `06`) | `04` §1 (as corrected by R2B.1); report 06 §2–§4 |
| R2A-F008 | Module accounting conflation | MINOR | **REMEDIATED** | `04` §2; reports 00, 01, 07, 09, 10; `RECOVERY-STATE.json` |
| R2A-F009 | Overstated negative archive conclusions | MAJOR | **REMEDIATED** (qualified to recorded query scope; follow-up deferred to R2C under F014) | `06` §1; reports 00, 02, 07, 09, 10 |
| R2A-F010 | Request/byte accounting misstatements | MINOR | **REMEDIATED** (error corrected in R2B.1: the retry was a 503 on the R2-S021 Expressions fetch, not a 500 on R2-S012) | `03` §3 (as corrected by R2B.1); reports 00, 01, 08 |
| R2A-F011 | Capture-timestamp traceability (requested ≠ embedded) | MINOR | **REMEDIATED** (completed in R2B.1: manifest/catalogue timestamps were corrected by R2B; `CAPTURE-INVENTORY.json` candidate assignment by capture, not URL, was completed in R2B.1) | `05` §1; `SOURCE-MANIFEST.json`, `CAPTURE-INVENTORY.json`, `build_manifests.py` |
| R2A-F012 | Playback re-fetch non-reproducibility | INFORMATIONAL | **REMEDIATED** (completed in R2B.1: R2B attributed ExampleProgram.kl content equality to F012; F012 is playback re-fetch non-reproducibility — raw hashes attest to the preserved 2026-12-25 responses, CDX digests are the stable cross-check. ExampleProgram.kl content equality remains a verified, separately recorded result, not an F012 disposition) | `05` §2 (as corrected by R2B.1); reports 03, 04, 08 |
| R2A-F013 | Derived frontmatter provenance defects | MINOR | **REMEDIATED** | `05` §3; `docs/recovery/R2/tools/r2b_fix_derived_metadata.py`; 24 derived files + integrity records |
| R2A-F014 | Authorised recovery scope not executed | MAJOR | **DEFERRED WITH JUSTIFICATION** — bounded R2C handoff only; no new recovery in R2B or R2B.1 | `06` §2 |
| R2A-F015 | Same-digest count undercount | INFORMATIONAL | **REMEDIATED** (completed in R2B.1: R2B performed the 13-shared-basename correction under the F006 label and attributed retrieval accounting to F015; the list was independently re-verified from preserved CDX in R2B.1 and is correct, with the specific-capture qualification added) | `03` §2 (as corrected by R2B.1); reports 03, 04; `DUPLICATE-MAP.json` |
| R2A-F016 | Variant descriptions incomplete | MINOR | **REMEDIATED** (completed in R2B.1: R2B treated this as an R2C handoff item; R2B.1 completed the R2-S021 and R2-S022 descriptions in report `04` §6, manifests and `build_manifests.py`) | reports 04 §6; `SOURCE-MANIFEST.json`, `DUPLICATE-MAP.json`, `build_manifests.py` |

**Counts:** REMEDIATED 15, VERIFIED — NO CHANGE REQUIRED 0,
DEFERRED WITH JUSTIFICATION 1 (F014), PARTIALLY REMEDIATED 0,
BLOCKED 0.

No finding is BLOCKED. F014 is deferred because executing the
non-Wayback scope requires network access and separate
authorization, both excluded from R2B and R2B.1; the handoff is
bounded and complete (`06`).

Severity totals reproduced from the original audit: CRITICAL 0,
MAJOR 4 (F001, F007, F009, F014), MINOR 9 (F002, F003, F004, F005,
F008, F010, F011, F013, F016), INFORMATIONAL 3 (F006, F012, F015).
