# 00 — Phase R1C Independent Research Closure Audit: Index

## Audit scope

Independent closure audit of Phase R1B (Historical Research
Remediation) for the Haxial KL reconstruction. The audit verifies
whether the remediated research corpus in `docs/research/00`–`16`
adequately corrects the deficiencies identified in the accepted
Phase R1A audit and the subsequent independent supervisory review,
using primary historical evidence in `~/Documents/GitHub/KL-old/ref/`
only. No remediation, specification, architecture, grammar,
semantics decision, canonical-syntax selection, or implementation
was performed. The only permanent additions are the documents in
this directory.

## Audited revisions

| Item | Revision |
|---|---|
| Audited R1B revision (HEAD at commencement) | `51a8408a84b77f1a1af64e9ad168d60659a851c7` — "Remediate historical language research docs" |
| Accepted R1A baseline | `d2a7323d27e5cd4e0fd918823be9947fa66c1963` — "Add independent Phase R1 audit" |
| Diff audited | `d2a7323..51a8408` — 22 files changed, 818 insertions, 135 deletions (16 research documents modified, 6 remediation documents added; `11-error-management.md` and all R1A audit documents unchanged) |

## Working-tree status at commencement

`git status --porcelain=v1 -uall` in `~/Documents/GitHub/KL` was
**empty** (clean) at commencement. There were no pre-existing
working-tree modifications to preserve. The audited revision is
therefore identical to the working tree at commencement. This
audit added only `docs/audit/R1C/` files; no pre-existing file
was modified.

## Sources consulted

- All 17 Phase R1 research documents, current remediated form
  (`docs/research/00`–`16`).
- All nine committed Phase R1A audit documents
  (`docs/audit/R1A/00`–`08`).
- All six Phase R1B remediation documents
  (`docs/research/remediation/00`–`05`).
- The complete Git diff `d2a7323..51a8408` (inspected, not
  taken from the remediation change log).
- Primary historical corpus `~/Documents/GitHub/KL-old/ref/`
  (26 files: 25 HTML, 1 `.kl`), accessed read-only and
  restricted to `ref/` only. No legacy implementation under
  `KL-old` was consulted. Primary sources independently
  examined for the findings under verification include S01,
  S02, S03, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14,
  S15, S16, S17, S18, S19, S20, S21, S22, S23, S24, S25, S26
  (see `03` for the high-priority subset and the counting
  scripts' inputs).
- Temporary verification scripts and extracted text were kept
  in `/tmp/r1c-audit/` only, outside both repositories.

## Audit methodology

1. Established revision state and working-tree cleanliness;
   recorded SHA-256 digests of all 26 `ref/` files at
   commencement (in `/tmp`, not committed).
2. Read all R1A findings (`06`), all R1B dispositions
   (`remediation/01`), and all research/remediation documents.
3. Independently re-derived quantitative claims from primary
   HTML with scripts: TOCItem counts (S13/S15/S16), S10 link
   parse, S12 table row parse (including separator rows),
   S25 integer-table cells, S22 detail-link uniqueness, S26
   line numbers and arithmetic, register enumeration.
4. Extracted primary text (tag-stripped, in `/tmp`) and
   inspected the specific passages for switch, `MText.Set`,
   silent upgrading, TBool, S24 arithmetic, S18 mixed
   generations, `inc`, S20 subsets, S21 banner order, S14
   units, Wayback capture timestamps, and `*_files/` references.
5. Inspected the actual Git diff for every finding, searched
   the corpus for stale/contradictory phrasing (semantic review
   plus mechanical searches), and checked AM/S identifier
   existence.
6. Assigned independent closure dispositions (defined in `02`)
   and new findings `R1C-F001`–`R1C-F005` (defined in `06`).

Mechanical verification assisted enumeration and counting only;
historical and semantic judgements were made by manual review
of primary evidence.

## Evidence hierarchy applied

1. Original historical documentation.
2. Original historical examples.
3. Directly supported conclusions derived from those sources.
4. Explicit project-owner decisions.
5. Phase R1 research documentation.
6. Phase R1A audit findings.
7. Phase R1B remediation conclusions.

Owner decisions (AM-01) establish project policy, not
historical fact. Neither audit nor remediation records are
primary historical evidence.

## Deliverable index

| Document | Contents |
|---|---|
| `00-closure-audit-index.md` | This index: scope, revisions, status, methodology, limitations. |
| `01-remediation-diff-audit.md` | Actual committed changes vs. the R1B change log; scope and integrity verification. |
| `02-finding-closure-matrix.md` | Independent closure disposition for all 28 mandatory finding inputs. |
| `03-historical-evidence-verification.md` | Independent verification of the high-priority historical corrections (§8 of the authorisation). |
| `04-ambiguity-register-closure-audit.md` | Recomputed register counts, AM-54 merge, AM-30, partially resolved entries, NA01–NA04 traceability. |
| `05-cross-document-regression-audit.md` | Corpus-wide consistency and regression review. |
| `06-consolidated-closure-findings.md` | New findings R1C-F001–F005, grouped by severity, with traceability. |
| `07-residual-remediation-recommendations.md` | Required corrections for unresolved closure findings; no corrections performed. |
| `08-closure-audit-verdict.md` | Final independent verdict. |

## Coverage checklist

- Research documents examined: 17/17 (`00`–`16`).
- R1A audit documents examined: 9/9.
- R1B remediation documents examined: 6/6.
- Primary historical sources examined: all 26 files inventoried;
  the passages cited in `02`–`04` were inspected directly.
  Full claim-by-claim re-audit of every research statement was
  not repeated; the closure audit targeted the 28 mandatory
  inputs, the §8 high-priority corrections, NA01–NA04, and a
  corpus-wide regression pass over summaries, tables, counts,
  and cross-references.
- Mandatory findings verified: 28/28 (21 R1A + 5 SUP-01…05 +
  SUP-06 + SUP-07).
- Regression checks completed: stale-claim searches, AM/S
  existence check, summary-vs-detail switch review, count
  recomputation, cross-reference spot checks (see `05`).

## Known verification limitations

1. **Historical corpus integrity:** no pre-R1B SHA-256 baseline
   for `ref/` was recorded in `KL` or in the R1A audit, so
   byte-identity of the corpus *before* R1B cannot be
   independently established. At commencement the `KL-old`
   working tree was clean against its own HEAD and all 26
   `ref/` files had uniform timestamps, but that does not prove
   R1B left the corpus unchanged. The R1B claim of SHA-256
   comparison is therefore recorded as **unverifiable from
   available records**, not confirmed. See `01`.
2. **No execution:** historical examples were not executed;
   equivalence claims rest on documented evaluation rules and
   recomputation, as in the original research.
3. **Sampling boundary:** regression review was corpus-wide for
   summaries, tables, counts, identifiers, and the corrected
   topics, but not a second full claim-by-claim audit of
   uncorrected sections of `11` and other unmodified passages.
   Such sections rely on the R1A audit's confirmation.
4. R1B-SUP-01…05 original severities were not established in
   the audited repository (they arrived via the R1B
   authorisation); no fabricated severities are assigned in
   `02`. SUP-06 and SUP-07 severities are determined by this
   audit (both MINOR; see `06`).

## Verdict summary

**CONDITIONAL PASS — RESIDUAL REMEDIATION REQUIRED.** All 28
mandatory inputs are accounted for; 21 are closed, 6 are
partially closed, 1 audit correction is verified, and none is
open, regressed, or unverifiable. The residual defects are
minor (one stale summary-table row, non-exclusive register
accounting, one disposition mislabel, two traceability slips)
and require correction before formal Phase R1 acceptance.
See `08`.
