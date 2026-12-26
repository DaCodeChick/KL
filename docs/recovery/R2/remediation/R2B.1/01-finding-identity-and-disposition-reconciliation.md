# Phase R2B.1 — Finding Identity and Disposition Reconciliation

## 1. Authority

The committed R2A audit
(`docs/audit/R2A/06-supervisor-and-consolidated-findings.md`) is
the authority for finding identifiers, titles, severities,
defects, required remediation and admission implications. The R2B
remediation matrix is not authoritative for the original identity
of an R2A finding. All 16 identities below were extracted from
the audit headings and cross-checked against audit documents
`02`–`05` and `07`. The original audit was not altered.

Severity totals reproduced from the original audit:

- CRITICAL: **0**
- MAJOR: **4** (F001, F007, F009, F014)
- MINOR: **9** (F002, F003, F004, F005, F008, F010, F011, F013, F016)
- INFORMATIONAL: **3** (F006, F012, F015)

## 2. Authoritative comparison — all 16 findings

"Existing R2B description / severity / disposition" records the
committed R2B `01` matrix (as committed at `028133e`). "Actual
correction performed" records what R2B actually changed, wherever
it was recorded. "Remaining correction required" is what R2B.1
completed.

| Finding | Exact original audit title | Original severity | Actual audit defect | Required remediation | Existing R2B description / severity / disposition | Actual correction performed | Remaining correction required |
|---|---|---|---|---|---|---|---|
| R2A-F001 | Unsupported historical chronology (SUP-01) | MAJOR | "added later", "supersedes", early/later index language from capture-date order | Captured-representation wording; withdraw AM-23 claim | Unsupported historical chronology / MAJOR / REMEDIATED | Chronology wording purged from reports/manifests/`build_manifests.py` | None (verified in R2B.1) |
| R2A-F002 | `Info SetInitCmd` misnamed | MINOR | Reports used `Info SetInitCmd`; raw S001 documents `Info InitCommand` | Correct to `Info InitCommand`; keep distinct S26 `SetInitCmd` | `Info SetInitCmd` misspelling / MINOR / REMEDIATED | Reports 05, 06 corrected | None |
| R2A-F003 | `=#` / `#=` contradiction unreported (SUP-03) | MINOR | Reports each picked one form; raw S016 has both | Record both, mark historical contradiction, choose no canonical form | `=#` / `#=` assignment shortcut / MINOR / REMEDIATED | Both forms recorded; R2A-OBS-01 recorded | None |
| R2A-F004 | Implicit return overgeneralised | MINOR | Unqualified implicit return; raw S012 is Command-only, S002 requires `Return` | Qualify to Command Implementations | Implicit return overgeneralized / MINOR / REMEDIATED | Reports 05, 06 qualified | None |
| R2A-F005 | "FORMATTING VARIANT" misclassifications | MINOR | S018/S019 labelled formatting; differences are content (TO DO, `crtn`) | Reclassify as one-line substantive variants; add AM-02 to S018 | Duplicate/variant classification / MINOR / REMEDIATED | Reclassified, but as "MINOR HISTORICAL CONTENT VARIANT" | R2B.1: rename to SUBSTANTIVE HISTORICAL VARIANT (ONE-LINE CONTENT DIFFERENCE); recompute aggregate as 12 substantive content variants |
| R2A-F006 | "EXACT DUPLICATE" terminology | INFORMATIONAL | S017 "EXACT DUPLICATE" without extracted-body definition; raw bytes differ | Rename (e.g. `EXACT-EXTRACTED-BODY DUPLICATE`) or define everywhere | **Shared-digest accounting / MINOR / REMEDIATED** (wrong identity and severity) | Manifest value was already `EXACT-EXTRACTED-BODY DUPLICATE`; the 13-shared-basename correction was performed under this label | R2B.1: correct identity/severity/disposition attribution; distinguish extracted-body equality from raw-byte identity in reports |
| R2A-F007 | Ambiguity-impact assessment misalignments and coverage gaps | MAJOR | 11 of 19 mappings supported; AM-05/06/19/46/52 misaligned/misdescribed; entry arithmetic 44/63 not question arithmetic 41/60; AM-40 mislabelled | Reissue mapping-by-mapping; cover all 60 open questions; fix AM-40 and arithmetic | Ambiguity-impact reconstruction / MAJOR / REMEDIATED | Binary 11/49 rewrite; included AM-05, AM-46 wrongly; omitted AM-03, AM-11, AM-17, AM-50, AM-63 from affected set; mislabelled AM-40 | R2B.1: complete 60-row primary matrix with exclusive impact classifications (report `06` §2–§4) |
| R2A-F008 | Module accounting conflation (SUP-04) | MINOR | "21 of 24" conflated with union; MFile outside R1 24; MImage/MWindow/MNetwork omitted | State both inventories and the union | Module inventory reconciliation / MINOR / REMEDIATED | Union 28 names, 4 held, 24 absent recorded | None |
| R2A-F009 | Overstated negative archive conclusions (SUP-02) | MAJOR | "Never archived", "not retrievable" from status-200/digest-collapsed queries only | Restate as recorded-query negatives | Negative recovery conclusions / MAJOR / REMEDIATED | Negatives qualified to recorded query scope | None |
| R2A-F010 | Request/byte accounting misstatements (SUP-06) | MINOR | "39 lines", "Retries: 0", "3 failures"; byte scope undefined | Correct line/retry/failure counts; define stored-bytes-only | Recovery execution accounting / MINOR / REMEDIATED | Counts corrected, but stated 1×500 and retry on R2-S012 | R2B.1: correct to 1×503, retry on R2-S021 Expressions (503→200); clarify 35 HTTP_OK = 9 CDX + 26 artifact fetches |
| R2A-F011 | Capture-timestamp traceability (requested ≠ embedded) | MINOR | S003/S024 manifest timestamps were requested values | Record embedded capture (and requested URL) for every candidate; fix CAPTURE-INVENTORY by capture | Capture-timestamp provenance / MINOR / REMEDIATED | Manifest/catalogue corrected; `CAPTURE-INVENTORY.json` not modified | R2B.1: by-capture candidate association (24 assigned captures); `build_manifests.py` fixed |
| R2A-F012 | Playback re-fetch non-reproducibility | INFORMATIONAL | R2A re-download of S001 returned different bytes/hash; raw hashes are response-specific | State raw hashes are response-specific; CDX digests are the cross-check | **ExampleProgram.kl equivalence / INFORMATIONAL / VERIFIED — NO CHANGE REQUIRED** (wrong identity) | ExampleProgram.kl content equality verified and wording corrected | R2B.1: correct identity; add explicit playback-reproducibility qualification (reports 03, 08). ExampleProgram.kl equality preserved as a separate verified result, not attributed to F012 |
| R2A-F013 | Derived frontmatter provenance defects | MINOR | S025 frontmatter mis-extracted; generic KL-old provenance note on all R2 derived files | Correct S025 frontmatter without regenerating the mirror; R2-specific note | Derived provenance metadata / MINOR / REMEDIATED | `r2b_fix_derived_metadata.py` corrected 24 files | None (re-verified in R2B.1; no derived file modified) |
| R2A-F014 | Authorised recovery scope not executed (SUP-05) | MAJOR | Non-Wayback archives/mirrors/discussions not systematically investigated | Bounded targeted recovery plan, separate authorization | Non-Wayback recovery scope incomplete / MAJOR / DEFERRED WITH JUSTIFICATION | Bounded R2C handoff written | Remains deferred to R2C (unchanged) |
| R2A-F015 | Same-digest count undercount | INFORMATIONAL | 13 shared basenames; R2 listed 11, omitting `gensyntax.html` and the index | Correct count/list | **Retrieval/byte accounting gaps / MINOR / REMEDIATED** (wrong identity and severity) | 13-basename correction performed under F006 label | R2B.1: correct identity/severity; independently re-verify list from preserved CDX; add specific-capture qualification |
| R2A-F016 | Variant descriptions incomplete | MINOR | S021 also lacks pointer-symbol table, adds "Defining Your Own Functions"; S022 lacks Configurations/Function Implementations/Pointers links | Complete variant descriptions (no reclassification) | **(informational) / INFORMATIONAL / REMEDIATED as part of `06` handoff** (wrong identity, severity, and closure basis) | S022 three links added to report `04`; S021 left as "Function-catalogue presentation differs." | R2B.1: complete S021 and S022 descriptions (report `04` §6, manifests, `build_manifests.py`) |

## 3. Corrected disposition totals

Recomputed after correcting identities and completing the
remaining defects:

| Disposition | Count | Findings |
|---|---|---|
| REMEDIATED | 15 | F001, F002, F003, F004, F005, F006, F007, F008, F009, F010, F011, F012, F013, F015, F016 |
| DEFERRED WITH JUSTIFICATION | 1 | F014 (bounded R2C handoff; requires network access and separate authorization) |
| PARTIALLY REMEDIATED | 0 | — |
| VERIFIED — NO CHANGE REQUIRED | 0 | — |
| BLOCKED | 0 | — |
| **Total** | **16** | |

The previous 14/1/1 distribution is superseded: F012 was not a
"verified, no change" finding (its required qualification was
incomplete), F007/F011/F016 were incomplete, and F006/F015 were
swapped in identity.

## 4. Individual dispositions — supervisor findings

### R2B-SUP-01 — Incorrect audit finding identities — REMEDIATED

Independently verified original defect: committed R2B `01`
associated F006 with shared-digest accounting (MINOR), F012 with
ExampleProgram.kl equivalence, F015 with retrieval/byte accounting
(MINOR), and F016 with an R2C handoff (INFORMATIONAL). Actual
correction: all 16 identities, titles and severities reconciled
against `docs/audit/R2A/06` (Table in §2 above); corrected
R2B `01`, `03`, `04`, `05`, `06`, `07` records; disposition totals
recomputed (15/1/0/0/0). Verification: `tools/verify_r2b1.py`
extracts all 16 headings from the committed audit and checks them
against the expected set. Remaining limitation: none locally
remediable.

### R2B-SUP-02 — Incomplete capture inventory reconciliation — REMEDIATED

Verified original defect: `CAPTURE-INVENTORY.json` was not modified
by R2B; `build_manifests.py` assigned candidates by URL alone,
overwriting R2-S004 with R2-S005 and R2-S006 with R2-S007 and
assigning all four `kre/` captures to R2-S024. Actual correction:
by-(original URL, embedded capture timestamp) association
(`tools/fix_capture_inventory.py`, fixture-tested); 24 assigned
captures (23 single + 1 shared ExampleProgram capture for
R2-S004/R2-S005); R2-S025 correctly unassigned; S003/S024
requested vs embedded timestamps distinguished in
`SOURCE-MANIFEST.json` and report `03`. No final response URLs
were invented (the fetcher logs none). Verification:
`verify_r2b1.py` recomputes the association from
`SOURCE-MANIFEST.json` and checks all 2,357 captures.
Remaining limitation: CDX digests are recorded for assigned
captures only as preserved in the CDX indexes; no digest was
assigned to a capture without CDX support.

### R2B-SUP-03 — Incomplete historical variant descriptions — REMEDIATED

Verified original defect: report `04` described R2-S021 only as
"Function-catalogue presentation differs." Actual correction:
report `04` §6 gives the complete S021 and S022 descriptions
(§2 above; `02` §2 of this remediation), plus manifest and
`build_manifests.py` notes. Verification: `extract_text.py` +
`difflib` recomputation against raw HTML (250 vs 236 lines,
ratio 0.868; 47 vs 51 lines, ratio 0.776). Remaining limitation:
authorship chronology remains undetermined (by design).

### R2B-SUP-04 — Incorrect supported ambiguity mappings — REMEDIATED

Verified original defect: report `06` included AM-05
(records/embedding reason) and AM-46 ("as AM-10") among supported
mappings. Actual correction: AM-05 is PARTIALLY CLARIFYING on
syntax-generation evidence (capitalised forms) and AM-46 is
CONTEXTUAL ONLY (see `03` §2); the complete 60-row matrix
replaces the binary supported/not-supported list. Verification:
each row checked against the accepted register entry and raw
candidate passages. Remaining limitation: none locally remediable;
no ambiguity is resolved.

### R2B-SUP-05 — Incorrect ambiguity descriptions — REMEDIATED

Verified original defect: AM-40 was labelled "operator
precedence". Actual correction: AM-40 is variadic comparisons
(`Less[a,b,c]`); every AM identifier referenced by the R2 reports
was verified against the accepted register (see `03` §1). The
only other mislabelled entry found was AM-19 ("variable
declarations" for sign-vs-operator whitespace tokenisation) in
the previous R2B record, now corrected. Remaining limitation:
none.

### R2B-SUP-06 — Missing complete ambiguity-impact matrix — REMEDIATED

Verified original defect: report `06` had 11 supported rows and a
bulk list of 49 unsupported identifiers, with no per-question
assessment. Actual correction: report `06` §2 is a complete
60-row primary matrix with the required fields and exclusive
impact classifications; §4 recomputes totals (12/3/5/40;
0 POTENTIALLY RESOLVING, 0 CONTRADICTORY, 0 NOT INVESTIGATED).
Verification: `verify_r2b1.py` parses the matrix and checks it
against the register's open-question set. Remaining limitation:
none locally remediable; formal resolution remains a later phase.

### R2B-SUP-07 — Missing AM-02 evidence relationship — REMEDIATED

Verified original defect: AM-02 was listed as unsupported without
accounting for R2-S018. Actual correction: AM-02 is
PARTIALLY CLARIFYING — R2-S018 lacks exactly the `**** TO DO ****`
proposing `{ }` comment removal present in R1 S09, and nothing
else; absence does not prove removal, abandonment or supersession
(report `06` §2, `02` §3). Remaining limitation: legality of
`{ }` comments remains ambiguous.

### R2B-SUP-08 — Incorrect subsequent phase ordering — REMEDIATED

Verified original defect: R2B `07` and report `10` placed formal
R2 acceptance before R2C. Actual correction: authorized sequence
is R2B.1 → R2C → R2D → formal R2 acceptance/corpus admission →
R3 → R4 → R5 → D1 → M1, recorded in corrected R2B `07`, report
`10`, and `04` of this remediation. F014 remains explicitly
deferred until R2C is executed and independently assessed.
Remaining limitation: none locally remediable; R2C/R2D require
separate authorization.

### Related residual defect — unsupported independent-development claim — REMEDIATED

The report `04` conclusion described the KRE documentation as "a
parallel, independently evolving documentation set." Recovered
evidence establishes substantive differences between captured
representations, not separate development histories. Replaced in
report `04` §5 and report `09` §2 with evidence-supported
wording (see `02` §6). No independent development, separate
executable dialects, version order, or preferred specification
is inferred anywhere in the corrected record.
