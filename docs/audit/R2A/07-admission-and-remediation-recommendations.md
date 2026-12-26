# 07 — Admission and Remediation Recommendations

No candidate is admitted by this audit. Admission remains a
separately authorised project-owner decision. No permanent
S-series identifiers are assigned here.

## 1. Per-candidate admission recommendations

| ID | Recommendation | Rationale |
|---|---|---|
| R2-S001 Configurations | **RECOMMEND ADMISSION — PRIMARY EVIDENCE** | Authentic KRE-only primary page; new Configurations evidence. Chronology language in reports (F001) does not affect the artifact. |
| R2-S002 Function Implementations | **RECOMMEND ADMISSION — PRIMARY EVIDENCE** | Authentic KRE-only primary page; principal AM-09 evidence. |
| R2-S003 MFile contents | **CONDITIONAL ADMISSION — REMEDIATION REQUIRED** | Authentic contents-only page; manifest capture timestamp must be corrected to the embedded/CDX `20080605011111` (F011). |
| R2-S004 ExampleProgram (playback wrap) | **RECOMMEND RETENTION — DUPLICATE / CORROBORATING REPRESENTATION** | Archive-infrastructure representation of R1 S26; retain as playback evidence, not a distinct document. |
| R2-S005 ExampleProgram (`id_` raw) | **RECOMMEND RETENTION — DUPLICATE / CORROBORATING REPRESENTATION** | Content-equal to R1 S26; independent corroboration of the example and of the playback wrap. |
| R2-S006 Compiler download dir (2008-10-11) | **RECOMMEND ADMISSION — PRIMARY EVIDENCE** | Authentic directory listing; new distribution evidence (listings only). |
| R2-S007 Compiler download dir (2008-06-04) | **RECOMMEND ADMISSION — PRIMARY EVIDENCE** | Authentic directory listing; distinct digest from S006. |
| R2-S008 KRE download dir | **RECOMMEND ADMISSION — PRIMARY EVIDENCE** | Authentic directory listing. |
| R2-S009 KRE download/old | **RECOMMEND ADMISSION — PRIMARY EVIDENCE** | Authentic directory listing. |
| R2-S010 Command Implementations (KRE) | **RECOMMEND ADMISSION — PRIMARY EVIDENCE** | Substantive variant; command-option evidence. |
| R2-S011 Expressions (KRE) | **RECOMMEND ADMISSION — PRIMARY EVIDENCE** | Substantive variant; reference-function catalogue. |
| R2-S012 Flow Control (KRE) | **RECOMMEND ADMISSION — PRIMARY EVIDENCE** | Substantive variant; While/Early Return evidence. |
| R2-S013 Design Philosophy (KRE) | **RECOMMEND ADMISSION — PRIMARY EVIDENCE** | Substantive variant (wording/claims differ). |
| R2-S014 Records and Tuples (KRE) | **RECOMMEND ADMISSION — PRIMARY EVIDENCE** | Substantive variant; principal AM-10 evidence. |
| R2-S015 References (KRE) | **RECOMMEND ADMISSION — PRIMARY EVIDENCE** | Substantive variant; new reference model as documented. Admit as a variant, not as proven supersession. |
| R2-S016 Variables (KRE) | **RECOMMEND ADMISSION — PRIMARY EVIDENCE** | Substantive variant. The `=#`/`#=` contradiction is a property of the source; admit with both forms recorded (F003). |
| R2-S017 Variable/Attribute Types (early) | **RECOMMEND RETENTION — DUPLICATE / CORROBORATING REPRESENTATION** | Extracted-body duplicate of R1 S24; retain as corroborating capture. |
| R2-S018 General Syntax (early) | **RECOMMEND RETENTION — DUPLICATE / CORROBORATING REPRESENTATION** | One-line variant of R1 S09 (missing TO DO); retain as capture evidence, not a distinct document. |
| R2-S019 Literal Numbers (early) | **RECOMMEND RETENTION — DUPLICATE / CORROBORATING REPRESENTATION** | One-line variant of R1 S11 (missing `crtn`); retain as capture evidence. |
| R2-S020 Literal/Quoted Text (early) | **RECOMMEND ADMISSION — PRIMARY EVIDENCE** | Substantive variant (shorter captured representation). Admit as a variant; do not assert it is "earlier" in authorship. |
| R2-S021 Expressions (early) | **RECOMMEND ADMISSION — PRIMARY EVIDENCE** | Substantive variant of R1 S07. |
| R2-S022 Compiler docs index (early) | **RECOMMEND ADMISSION — PRIMARY EVIDENCE** | Substantive variant; early module/index evidence. |
| R2-S023 Compiler landing page | **RECOMMEND ADMISSION — PRIMARY EVIDENCE** | Authentic product page; beta/MSWin/SDK/invocation evidence. |
| R2-S024 KRE landing page | **CONDITIONAL ADMISSION — REMEDIATION REQUIRED** | Authentic, but the preserved capture is `20071216052145`, not the recorded `20071115181625` (F011). Correct manifest/catalogue metadata first. |
| R2-S025 Haxial KDX — History (technowiki) | **RECOMMEND ADMISSION — SECONDARY CONTEXT ONLY** | Third-party retrospective; contextual only, never language evidence. Correct derived frontmatter (F013). |
| R2-S026 Haxial home (cessation) | **RECOMMEND ADMISSION — PRIMARY EVIDENCE** | Authentic cessation notice. |

**Totals:** Primary evidence 18; Conditional 2 (S003, S024);
Retention/duplicate 5 (S004, S005, S017, S018, S019); Secondary
context only 1 (S025); Defer 0; Reject 0. **Total 26.**

## 2. Required remediation (mandatory, before formal R2 acceptance)

In order:

1. **Chronology (F001):** purge "added later / earlier capture /
   later index / supersedes" language from `06`, `05`, `09` and
   `build_manifests.py` notes; restate as captured-representation
   differences; withdraw the AM-23 impact claim.
2. **AM impact reissue (F007):** rebuild `06` mapping by mapping
   with the audit's verdicts in `04` §2; cover all 60 open
   questions; fix AM-40 label and 44/41 arithmetic; add AM-02,
   AM-17/AM-05, AM-54-via-AM-10 treatment.
3. **Negative conclusions (F009):** restate all Wayback negatives
   as recorded-query, status-200, digest-collapsed findings.
4. **Historical corrections (F002, F003, F004, F016):**
   `Info InitCommand`; both `=#` and `#=` forms; Command-only
   implicit return; complete S021/S022 variant descriptions.
5. **Metadata corrections (F011, F013):** embedded capture
   timestamps for S003/S024; CAPTURE-INVENTORY candidate
   assignment; S025 derived frontmatter.
6. **Accounting corrections (F005, F008, F010, F015):**
   S018/S019 reclassification; module union accounting (28
   names, 4 held, 24 absent); 65 log rows / 1 retry / 4 failures
   / stored-bytes-only definition; same-digest count 13.

## 3. Optional / informational improvements

F006 (rename "EXACT DUPLICATE" in manifests), F012 (state raw-hash
non-reproducibility and CDX-digest primacy). Tooling fixes for a
future recovery phase: log final URL/redirect chain, count CDX
and error bytes, avoid duplicate log rows, avoid mid-pattern
CDX wildcards, verify embedded capture timestamps at fetch time.

## 4. Prioritised additional targeted recovery (separate authorization)

Only after §2 remediation, and only as a bounded, targeted phase
(see `05` §7):

1. Distribution archives for the exact listed filenames
   (`HaxialCompiler_a15`–`a22-MSWin.zip`,
   `HaxialCompiler-0-23`–`0-27-MSWin.zip`, `kre-mswin.zip`) —
   potential HCLibDoc, module docs, `TestProgram.kl`, executable
   evidence. Licensing/ownership review first; do not execute.
2. HCLibDoc detail pages (588) and the 24 absent module pages
   (union accounting) via distribution-bundled or owner-supplied
   material only.
3. Contemporary discussion archives bearing on tree authority
   and implementation status — as context, not as semantics
   evidence.
4. Owner/author-supplied material for authorship chronology —
   the only route that could ever support "added later"-type
   claims.

No specific surviving download is asserted to exist. If a
verification request reveals undiscovered material, record it as
a pending recovery opportunity rather than admitting it.
