# R2F — Targeted Finding Closure Matrix

Identities and severities verified against committed R2D `08`.
Independent dispositions below are R2F's own; R2E claims were
treated as assertions to test, not evidence.

| Finding | Sev. | Original defect | R2E claim | Independent verification | Disposition |
|---|---|---|---|---|---|
| R2D-F001 | MAJOR | Only 3/13 exact filenames individually searched in R2C; inventory overclaimed | Ten individual exact searches + inventory correction | All 10 ops matched to expected id/filename with distinct provider ids; evidence/log URL-consistent; 13 filenames re-extracted from raw listings; R2C log recomputed (exactly 3 exact .zip queries); inventory phase-accurate. See `02`. | **CLOSED** |
| R2D-F002 | MINOR | Full R2C-S001 archive HTML committed while redistribution unestablished | Deferred, no action | Raw/derived unchanged since R2C commit; licensing classification unchanged; no deletion/relocation/duplication/admission in R2E diff. | **DEFERRED — OWNER RETENTION DECISION REQUIRED** |
| R2D-F003 | MINOR | AM-31 cited R2-S017/S24 for `TBool` statements | AM-31 corrected to R2-S016 | `TBool` present in S25 and R2-S016 (raw and derived), absent in S24 and R2-S017; corrected row preserves question, PARTIALLY RESOLVED, NO NEW EVIDENCE; totals recomputed 12/3/5/40. See `03`. | **CLOSED** |
| R2D-F004 | MINOR | "only via distribution-bundled or owner-supplied material" exclusivity | Qualified wording in 3 locations | Diff confirms "most promising identified remaining recovery avenues" in R2C reports 05/11 and TARGET-INVENTORY T06/T07; no equivalent exclusivity remains in current reports/manifests. | **CLOSED** |
| R2D-F005 | MINOR | 48 log records presented as 48 HTTP attempts / "16% of ceiling" | Accounting qualified | R2C log recomputed: 48 records (36/4/1/7), 0 retries, 8,206 stored bytes, all transferred-byte fields null; reports/state now call 16% a record-count estimate; R2E accounting recomputed (14 records, 16 invocations, 0 retries, no artifacts). | **CLOSED** |
| R2D-F006 | INFORMATIONAL | Generator regeneration dropped 4 manifest enrichments | Encoded in `build_manifests.py` | Isolated fixture regeneration (inside `docs/audit/R2F/`, removed after test): SOURCE-MANIFEST zero candidate-field diffs; URL/RAW/DERIVED byte-identical; enrichments present in regenerated output. See `03`. | **CLOSED** |
| R2D-F007 | INFORMATIONAL | Ambiguous hyphen a-series range shorthand | Range notation `HaxialCompiler_a{15–22}_MSWin.zip` | Diff confirms notation in R2 reports 05/07, both manifests, and generator; 0-series hyphens preserved; authority is the raw listings (13 filenames re-extracted). | **CLOSED** |
| R2D-F008 | INFORMATIONAL | Universal SECONDARY label flattened claim-relative evidence | `claim_relative_evidence_scope` added | Manifest distinguishes firsthand-asserted KDX design, secondhand reports, Wine context, claimed vs authenticated authorship, and no KL/KRE/compiler evidence; SECONDARY CONTEXT ONLY, MODERATE, licensing unchanged. | **CLOSED** |

**R2D closure totals: 7 CLOSED, 1 DEFERRED — OWNER RETENTION
DECISION REQUIRED, 0 PARTIALLY CLOSED, 0 OPEN, 0 BLOCKED.**

## Original R2A determinations

- **R2A-F007 (MAJOR): CLOSED.** The ambiguity-impact assessment
  was remediated in R2B.1 (60-row matrix, totals 12/3/5/40) and
  its residual AM-31 citation defect is now corrected and
  independently verified (F003 above). No regression.
- **R2A-F014 (MAJOR): CLOSED.** The authorized recovery scope
  was executed in R2C (four categories sufficient, bundled
  documentation legitimately blocked); the remaining
  distribution-mirror investigation is now completed and
  traceable across R2C+R2E (F001 above). Completion of the
  investigation, not recovery of an artifact, is the closure
  standard.
- Other fourteen R2A findings: carried forward as CLOSED from
  R2D; R2E touched none of their evidence (immutability checks).

**Original R2A closure totals: 16 CLOSED, 0 partially closed,
0 open, 0 blocked (severity 0/4/9/3).**

## Carried-forward R2B.1 supervisor determinations

8/8 CLOSED (R2D `02` §3); no R2E change affects their evidence.

## New findings

None. One non-blocking observation (R2F-OBS-01, `04` §4).
