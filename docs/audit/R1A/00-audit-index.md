# 00 — R1A Audit Index: Haxial KL, Phase R1 Independent Historical Research Audit

> **Status:** Independent audit of Phase R1 only. This audit does not accept
> Phase R1, does not reconcile specifications, does not baseline
> requirements, does not design an architecture, and does not implement
> anything. No Phase R1 research document and no file in the historical
> reference corpus was modified.
> **Audit verdict (summary):** **CONDITIONAL PASS** — see
> `08-audit-verdict.md`. No CRITICAL findings. Two MAJOR findings require
> correction and re-verification before Phase R1 acceptance. The remaining
> findings are MINOR or INFORMATIONAL.

## 1. Assignment and scope

The audit was commissioned to independently verify the completed Phase R1
historical language research for Haxial KL (the eventual objective is a
faithful, portable reference compiler in TypeScript; that objective is out
of scope for this phase).

Authorized inputs, and only these:

| Role | Location |
|---|---|
| Current project repository | `~/Documents/GitHub/KL/` |
| Authorized historical reference corpus | `~/Documents/GitHub/KL-old/ref/` (singular `ref/`, owner-confirmed 2026-12-20; AM-01 resolved by owner authority and not reopened) |
| Existing research under audit (secondary, non-authoritative) | `~/Documents/GitHub/KL/docs/research/` (00–16) |

Prohibitions observed: no directory other than `KL-old/ref/` was inspected
inside `KL-old`; no previous compiler implementation was consulted; no
modern implementation, other-language semantics, or additional historical
source was used as evidence; no reference or research file was modified;
no compiler, lexer, parser, runtime, scaffold, dependency, or canonical
syntax generation was produced or selected.

## 2. Authority hierarchy

1. **Primary:** the original historical Haxial documentation and the
   original example program inside `KL-old/ref/`.
2. **Owner authority (distinct from historical evidence):** the 2026-12-20
   confirmation that `KL-old/ref/` is the correct corpus and that the
   briefed `refs/` path was a typographical error (AM-01). This resolves
   provenance only; it is not evidence about language behaviour.
3. **Secondary (under audit):** the 17 Phase R1 research documents.
   Their detail, internal consistency, and citations were treated as
   claims requiring independent verification.

Wayback capture dates are capture dates, not publication or revision
dates. Where a page is internally marked `**** TO DO ****`,
`***** TO BE RESOLVED *****`, `**** MORE INFO TO BE WRITTEN ****`, or
`OLD INFO TO UPDATE`, that self-marking was treated as primary evidence
that the behaviour was unsettled at capture time.

## 3. Methodology

1. **Independent inventory first** (`find` on the authorized corpus;
   HTML parsed directly for Wayback timestamps, original URLs, anchor
   counts, and table cells — not taken from the research).
2. **Independent extraction** of all 25 HTML files to plain text in
   `/tmp` (outside both repositories) for reading; quantitative claims
   (S22 anchors, MText/MArray/MURL contents lists, S10 index links,
   S12 table rows, S25 type tables) were recomputed by script from the
   HTML, because plain-text extraction concatenates table cells.
3. **Claim-by-claim verification** of the research against primary
   evidence, grouped by source and by topical document, attempting
   falsification rather than corroboration.
4. **Independent recomputation** of the one worked arithmetic example
   (S26, claimed answer 4149) under left-to-right evaluation with
   truncating integer division.
5. **Completeness sweep:** every source was read for material the
   research may have omitted even where the source was marked examined.
6. **Ambiguity-register audit:** each of AM-01–AM-62 assessed
   individually against its cited sources.
7. **Cross-document consistency check:** claims, counts, section
   references, and AM/S cross-references compared across all 17
   research documents.

Evidence classifications used in this audit follow the assignment:
Confirmed / Partially Confirmed / Incorrect / Unsupported / Ambiguous /
Unresolved / Omitted. Finding severities follow the assignment:
CRITICAL, MAJOR, MINOR, INFORMATIONAL.

## 4. Coverage statement (what was and was not verified)

- **Historical sources:** 26/26 discovered and independently examined
  (25 HTML + 1 `.kl`). S12's character tables and S22's tree were
  verified by scripted cell/anchor counts in addition to reading.
- **Research documents:** 17/17 audited (`02`–`14` in depth;
  `00`, `01`, `15`, `16` audited as inventory/register/coverage claims).
- **Substantive claims:** the headline findings, all syntax/semantic
  claims in `02`–`14`, all quantitative claims in `01`/`12`/`16`, and
  every AM entry were checked. Individual rows of S12's 265-row
  character-name listing and S22's 588 anchors were counted, not
  individually semantically verified (no semantics exists to verify
  for S22 anchors; S12 rows are reference data reproduced by reference
  in the research).
- **Not verified by execution:** no historical program was run and no
  historical compiler was executed (none is in the corpus). The
  research's EXAMPLE-SUPPORTED claims were verified as *demonstrations
  in the text*, not as executed behaviour — consistent with the
  research's own caution.
- **Limitations:** S17's `op-pref-form.gif` is absent from the corpus
  and its content could not be verified by anyone; S22 detail pages
  are absent; two S10-linked pages are absent. These are evidence
  limitations of the surviving corpus, not research failures, where
  the research records them as such.

## 5. Document index

| Doc | Content |
|---|---|
| `00-audit-index.md` | This index: scope, authority, methodology, coverage. |
| `01-source-inventory-verification.md` | Independent inventory: counts, provenance, completeness, missing assets/pages. |
| `02-research-document-audit.md` | Document-by-document assessment of all 17 research deliverables. |
| `03-evidence-and-semantic-verification.md` | Independent verification of substantive syntax, grammar, semantics, memory, errors, runtime. |
| `04-ambiguity-register-audit.md` | Individual assessment of AM-01–AM-62 plus newly discovered ambiguities. |
| `05-coverage-and-consistency-audit.md` | Completeness, source coverage, cross-document consistency, omitted evidence. |
| `06-consolidated-findings.md` | Severity-classified finding register (R1A-F001–F021). |
| `07-remediation-recommendations.md` | Corrective actions, affected documents, dependencies, verification criteria. |
| `08-audit-verdict.md` | Final assessment and verdict. |

## 6. Headline audit results

**Confirmed (core research is substantially reliable):** the 26-file
inventory; the 588 unique HCLibDoc detail-page links; the command-
invocation model; prefix functions with left-to-right infix evaluation;
overflow-as-error by default; type expressions; the checked-reference /
raw-pointer distinction; error unwinding to `ErrorResponse`; the
incompleteness of the corpus (absent Function Implementations and
Configurations pages, unwritten `switch`, TOC-only MURL, partial
MText/MArray); and the S26 worked arithmetic example (4149, independently
recomputed).

**Material defects requiring correction:** (1) an unsupported
chronological inference that lowercase syntax is the later generation
and should be preferred; (2) the claim that S23 gives the *only*
switch syntax, which omits S08's multi-value/action switch examples
and the `default;` vs `default:` discrepancy. See `06`.

**Pattern observed:** the research's substantive semantics are usually
sound and well-hedged; its defects are concentrated in *counts taken
from plain-text extraction* (table-cell concatenation, anchor counts),
*cross-reference slips*, and *two over-generalising characterisations*
(syntax generations; switch evidence). The TBool "10" finding
(R1A-F005) is the clearest example: the primary HTML table cell is `1`.

## 7. Completion statement

This audit is complete against its stated scope. All 26 historical
sources were independently examined, all 17 research documents were
audited, all 62 ambiguity entries were individually assessed, and all
findings carry primary-evidence locations. The historical corpus and
the Phase R1 research documents remain unchanged (verified by `git
status` in the project repository: only `docs/audit/R1A/` was added).
Phase R1 acceptance remains an owner decision. Work stops here, pending
explicit owner authorization for remediation, source recovery,
reconciliation, baselining, design, or implementation.
