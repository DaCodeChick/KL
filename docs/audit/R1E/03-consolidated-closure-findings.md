# 03 — Consolidated Closure Findings (Phase R1E)

## 1. Newly discovered findings

**None were identified within the authorized targeted scope.**

No R1E-F001, R1E-F002, or R1E-F003 finding is raised. In
particular:

- No historical research defect was discovered in the five
  corrected areas.
- No Markdown conversion defect was discovered in the
  conversion-sensitive spot checks (MText boundaries, S25 TBool
  cells, S08/S23 switch distinctions, S26 passages).
- No integrity failure, unauthorized change, or regression was
  found in the R1D diff or the mirror commit.

Findings are not manufactured to populate this document.

## 2. Severity counts

| Severity | New R1E findings |
|---|---:|
| CRITICAL | 0 |
| MAJOR | 0 |
| MINOR | 0 |
| INFORMATIONAL | 0 |
| **Total** | **0** |

## 3. Remaining partially closed or open findings

None. All five R1C findings and all six previously partially
closed inputs are closed (see `01`). The 60 distinct historical
questions with residual openness in the ambiguity register are
genuine historical uncertainties, not research defects, and are
not findings (see `04`).

## 4. Research versus conversion defects

No defect of either kind was discovered. Distinctions that were
preserved during verification:

- Historical research claims were checked against original HTML,
  not against the Markdown mirror.
- The mirror was assessed only for the targeted fidelity checks
  in `02` §5; it is a derived representation, not evidence.

## 5. Required residual remediation

**None.** No further targeted remediation is required before
formal Phase R1 acceptance. Any future work on the 60 open
historical questions requires new primary evidence or explicit
project-owner decisions, and belongs to later phases, not to
R1E remediation.

## 6. Non-blocking informational observations

The following observations are recorded for completeness. They
are **not findings**, do not require owner disposition, and do
not affect any closure disposition.

1. **S26 GetSize/Truncate shorthand.** `14` §2.6 and AM-41 state
   that each iteration records `MText.GetSize` before appending
   `'/'` and that the recorded value is used as the offset in
   `MText.Truncate`. Verified precisely: `lastSlashOffset` is
   overwritten each iteration, so the value consumed by
   `Truncate` (line 257, under `if pathItemType != …kFolder;`) is
   the final iteration's pre-slash size. The passages do not
   assert a unit or an equivalence between the module command and
   the intrinsic `GetSize`; the shorthand is accurate for the
   final value and is consistent with the R1C recommendation's
   own phrasing.

2. **Typographic line wrap in `remediation/02` §5.** The
   corrected sentence wraps as "…AM-10). The\nlargest groups…".
   Purely typographic; no semantic or accounting effect.

3. **Historical mentions of superseded counts.** "58–59" and
   "original non-exclusive 56" appear in `remediation/01` and
   `remediation/02` only as historical descriptions of the
   superseded audit/remediation statements, with the exclusive
   correction stated alongside. These are provenance, not stale
   current claims, and the audit records containing superseded
   counts were correctly left unrewritten.
