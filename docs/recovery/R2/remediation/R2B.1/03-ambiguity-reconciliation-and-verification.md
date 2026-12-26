# Phase R2B.1 — Ambiguity Reconciliation and Verification

The complete 60-row primary matrix resides in the corrected R2
ambiguity-impact report (`docs/recovery/R2/reports/06-ambiguity-impact-assessment.md`
§2). This document records the identity verification, the
targeted assessments, and the cross-document consistency checks
for that matrix. It does not duplicate the full matrix.

## 1. AM identity verification

The accepted register baseline was verified independently
against `docs/research/15-ambiguity-register.md`:

- 63 registered entries (AM-01…AM-63).
- 2 fully resolved: AM-01, AM-30.
- 5 partially resolved: AM-19, AM-24, AM-31, AM-36, AM-41.
- 55 exclusively unresolved.
- 1 merged: AM-54 into AM-10.
- 62 distinct historical questions; 60 distinct questions with
  residual openness.

Every AM identifier referenced by the R2 reports was checked
against the register: the identifier exists, the stated subject
matches the accepted question, the cited candidate addresses
that question, and the accepted disposition is preserved.
Corrections made:

- **AM-40** — previously "operator precedence" (report `06` and
  the R2B record). AM-40 is **variadic comparisons**: "does
  `Less[a,b,c]` mean `a<b`, `b<c`, or a chain?" (S07, AMBIGUOUS).
  No R2 candidate addresses it (`oper-prec.html` is a same-digest
  page, not fetched). Classified NO NEW EVIDENCE.
- **AM-19** — previously "variable declarations" in the R2B
  record. AM-19 is **sign-vs-operator whitespace tokenisation**
  (`-3` vs `- 3`, `9-1`; `++`/`--`, `**`), PARTIALLY RESOLVED.
  R2-S016/S019 contain no tokenisation passage. NO NEW EVIDENCE.
- **AM-05** — previously assessed on records/embedding. AM-05
  is **syntax generations** (lowercase vs capitalised forms).
  See §2.
- **AM-46** — previously "records/tuples, as AM-10". AM-46 is
  **initialising a reference variable to a non-null constant**.
  See §2.
- **AM-06** — previously "new reference model supersedes OLD
  INFO". AM-06 is the **text/array model** (`RText`/`RNumArray`
  vs `TText`/`TArray[uint32]`). R2 candidates use `TText`
  extensively but contain no `RText` passage (word search: zero
  hits). Classified CONTEXTUAL ONLY.
- **AM-52** — previously "boxed/unboxed". AM-52 is the
  **automatic memory-management algorithm** (RC vs tracing).
  Boxed/unboxed is AM-10. NO NEW EVIDENCE.

No accepted disposition was changed, no identifier was created,
and the register was not modified.

## 2. Targeted assessments

### AM-05 — PARTIALLY CLARIFYING (syntax generations)

Accepted question: lowercase `cmd`/`prm`/`var`/`ecmd` vs
capitalised `Command`/`Parameter`/`Variable`/`EndCommand`;
aliases? revisions? canonical? No chronology established.
Evidence: R2-S002 (`Function`, `Parameter`) and R2-S010–S016
capitalised `Command`/`Variable`/`Attribute` forms throughout.
This is further primary generation evidence. It does **not**
address definitions/embedding (that is AM-10, R2-S014) and
establishes no chronology or canonical form. The previous
R2B mapping was therefore wrong in reason even though the entry
is affected.

### AM-46 — CONTEXTUAL ONLY

Accepted question: may a reference variable be initialised to a
non-null constant? (S21 old: only `null`, vs S19/S26.)
Evidence: R2-S014 shows `Variable p4, Ref TPerson,
Create[TPerson]; {LEGAL}` (vs `p2, Ref TPerson, null;
{ILLEGAL}`) and an unnullable-ref *attribute* creation rule.
`Create[TPerson]` is not documented as a constant, and R2-S016
requires initial values to be compile-time constants. The
attribute rule is record creation, a different question.
Classified CONTEXTUAL ONLY — not partially clarifying, and not
"as AM-10".

### AM-40 — NO NEW EVIDENCE

See §1. Variadic comparisons; no candidate passage. The
previous "operator precedence / same-digest duplicate" note was
a mislabel.

### AM-02 and R2-S018 — PARTIALLY CLARIFYING

Accepted question: are `{ }` comments still legal, or were they
removed for `/* */` + `//` as the TO DO proposes? R1 S09
contains `**** TO DO: **** Comments using curly brackets to be
removed…`. R2-S018's extracted body differs from R1 S09 by
exactly that one line (99 vs 100 lines, ratio 0.995). The
difference documents that the proposal is present in one
captured representation and absent in another. It does **not**
prove the proposal was abandoned, implemented, or superseded,
and does not establish the legality of `{ }` comments. Recorded
in report `06` §2 and `04` §3; the previous "unsupported"
listing (without the R2-S018 relationship) is superseded.

### AM-03, AM-09, AM-10, AM-12, AM-14, AM-15, AM-17, AM-24, AM-33, AM-48

PARTIALLY CLARIFYING, on the passages recorded in report `06`
§2 (reference model; Function Implementations page; fuller
Records/Tuples with `Create`/dot access; `Unchecked` option;
Configurations + invocation; `Info InitCommand` / `CfgFC`;
capitalised forms for the first-character rule; paired
spellings with the `=#`/`#=` contradiction preserved; reference
catalogue with `EqualNull` defined; explicit `Return` semantics
with Command-only implicit return). Each retains a residual
question (e.g. AM-48 recursion untouched; AM-14 safety-check
catalogue absent).

### AM-11, AM-50, AM-63 — CORROBORATING

- AM-11: R2-S013 (distinct digest) re-documents the qualified
  no-crash claim ("unless safety checks are disabled").
- AM-50: R2-S012 Switch section is still
  `**** MORE INFO TO BE WRITTEN ****`.
- AM-63: word-boundary search of all 26 recovered candidates
  finds `inc` zero times; only `Increment`/`incr`.

Corroboration is not clarification: none of these narrows its
residual question.

## 3. Verification of all 60 individual impact assessments

Method: for every row, the accepted register question and
disposition were read first; original R1 evidence was noted;
all 26 candidates were searched for a passage addressing that
specific question (derived Markdown navigation, raw HTML
spot-checks for key rows, plus the R2A mapping table in
`docs/audit/R2A/04` §2 as a cross-check — not as authority).
Each row carries exactly one primary impact classification.

Result: exactly 60 unique primary rows, one per distinct
question with residual openness. Exclusive totals recomputed
from the matrix:

| Primary impact | Count |
|---|---|
| POTENTIALLY RESOLVING | 0 |
| PARTIALLY CLARIFYING | 12 |
| CORROBORATING | 3 |
| CONTRADICTORY | 0 |
| CONTEXTUAL ONLY | 5 |
| NO NEW EVIDENCE | 40 |
| NOT INVESTIGATED | 0 |
| **Total** | **60** |

No row was forced into the previous 11/49 distribution, and no
row claims a completed negative assessment without a completed
search: NOT INVESTIGATED is 0 because every row was investigated
by the method above; NO NEW EVIDENCE rows state the specific
reason (no candidate passage, same-digest/not-fetched page,
duplicate capture, or related-topic-only evidence).

Separate accounting: AM-01 (resolved), AM-30 (resolved) and
AM-54 (merged into AM-10, assessed under AM-10) are accounted
in report `06` §3 and are not in the 60 rows.

## 4. Preservation of observations and uncertainties

Report `06` §5 preserves all three audit observations and all
four original R2 historical uncertainties:

- **R2A-OBS-01** — `=#` vs `#=` contradiction in R2-S016.
- **R2A-OBS-02** — which captured representation a feature
  (`crtn`, Configured Literal Text) belongs to, where capture
  order is not authorship order.
- **R2A-OBS-03** — the KRE landing capture actually used is
  2007-12-16 (`20071216052145`), not the requested 2007-11-15.
- The four uncertainties: KRE vs compiler divergence;
  Configurations/Function Implementations located only under
  `/kre/`; While/EndWhile implementation status; Command options
  implementation status.

No observation was given a permanent AM identifier and none was
formally resolved.

## 5. Cross-document consistency results

- Report `06` totals match reports `00`, `10`, the corrected
  R2B `04`, and this document (12/3/5/40; 0 resolved).
- Manifest `relevant_am_identifiers` were corrected to match:
  AM-46 removed from R2-S014, AM-23 removed from R2-S020,
  AM-17 added for R2-S002/R2-S016, AM-11 added for R2-S013.
  Manifest relevance is not itself an impact classification.
- Report `05` no longer cites AM-46/AM-52 as Records evidence or
  AM-47 as overload evidence; AM-63 is recorded as corroborating
  negative evidence, not "unsupported".
- `tools/verify_r2b1.py` passes all checks, including matrix
  completeness, impact totals, register identity, and stale-claim
  absence.
