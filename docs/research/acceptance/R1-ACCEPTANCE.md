# Phase R1 Formal Acceptance

## Acceptance

The project owner hereby formally accepts the completed Phase R1
historical research baseline at commit:

`610ad3ac17cd1ef713912ff014d4bc4f484ba3f2`

("Add R1E closure audit documentation").

This acceptance was recorded by the project owner at the start of
Phase R2. No existing R1 research or audit record was modified to
record it; this file is the sole acceptance record.

## Final independent audit verdict

Phase R1E returned:

**PASS — READY FOR FORMAL PHASE R1 ACCEPTANCE**

(`docs/audit/R1E/04-final-closure-audit-verdict.md`, independently
verified in R1E `01`–`03`.)

All five residual R1C findings and all six previously partially
closed inputs were independently verified as closed. No acceptance
blockers remained.

## Historical corpus baseline

- Historical repository: `~/Documents/GitHub/KL-old/` (read-only),
  HEAD `6920656aecd3507b6ae2127797e96c2664085f30`.
- Authoritative historical corpus: `KL-old/ref/` — 26 original
  files (25 HTML documentation pages and one `.kl` example).
- Integrity manifest:
  `docs/research/remediation/R1D/historical-corpus-sha256.txt`
  (verified at the start of Phase R2: all 26 files match).
- Persistent Markdown mirror: `docs/reference/` (mechanically
  derived, not independent evidence). Verified at the start of
  Phase R2 with `convert_ref.py --verify` (26 sources up-to-date).

## Accepted scope

The accepted baseline contains:

- 26 original historical source files.
- 17 historical research documents (`docs/research/00`–`16`).
- 63 registered ambiguity entries (AM-01…AM-63).
- 62 distinct historical questions.
- 2 fully resolved questions (AM-01, AM-30).
- 5 partially resolved questions (AM-19, AM-24, AM-31, AM-36, AM-41).
- 55 exclusively unresolved questions.
- 1 merged register entry (AM-54, merged into AM-10).
- 60 distinct questions with residual openness.

The accepted research establishes the current state of historical
knowledge, including its limitations, as independently audited
through Phases R1A–R1E.

## Remaining uncertainties

The 60 distinct questions with residual openness are genuine
historical uncertainties (undocumented semantics, missing pages,
generation contradictions, unfinished documentation). They are
preserved as open in `docs/research/15-ambiguity-register.md`.
Phase R2 investigates whether additional authentic historical
evidence can clarify them; Phase R1 acceptance does not resolve
them.

## Limitations

Formal Phase R1 acceptance:

- Does **not** establish a frozen language specification.
- Does **not** select canonical syntax.
- Does **not** resolve undocumented semantics.
- Does **not** authorize compiler architecture or implementation.

Corpus integrity is established from the R1D baseline forward;
pre-R1B integrity cannot be independently established. Historical
examples were not executed during R1.
