# R2E — Targeted Recovery and Final Corrections: Remediation Index

## Starting baseline

- KL HEAD: `91c5e066b0d82dc506770ae1c1d64d0f0df8a220` ("Add R2D
  closure audit and verification"); working tree clean.
- All seven baselines present (R1E `610ad3a…`, R2 `eb7d536…`,
  R2A `0c91031…`, R2B `028133e…`, R2B.1 `999cdad…`, R2C
  `3d53a4a…`, R2D `91c5e06…`). KL-old at `6920656a…`, clean.
- No owner modifications were present.

## Scope

Narrow follow-up to the R2D closure audit only: complete the ten
outstanding exact distribution-filename investigations (R2D-F001 /
R2A-F014), complete or qualify the Macintosh Repository / Softpile /
FileForum coverage, and correct the seven locally actionable R2D
findings. R2D-F002 (R2C-S001 retention) is deferred to the owner.
No broad sweep, no new candidate admission, no permanent identifier
allocation, no historical software execution.

## Initial integrity results (all PASS)

| Check | Result |
|---|---|
| Original corpus | 26 sources via mirror `--verify` (26 up-to-date) |
| Original Markdown mirror | `--verify` OK, 26 sources |
| R2 raw / derived | 26/26, 54/54 hash-verified |
| R2 Markdown mirror | `--verify` OK, 24 sources |
| R2B immutable inputs (46) | via `verify_r2b1.py` (all checks pass at baseline) |
| R2C raw / derived | 1/1, 1/1; quarantine empty |
| R2C `verify_r2c.py`, R2D `verify_r2d.py` | ALL CHECKS PASS at starting revision |
| R2A / R2D audits, R1 | unchanged vs committed baselines |
| KL-old | `6920656a…`, clean |

## Authorized findings

R2D-F001 (MAJOR), F002 (MINOR, owner-deferred), F003–F005 (MINOR),
F006–F008 (INFORMATIONAL). See `02-finding-disposition-matrix.md`.

## Deliverable inventory

| File | Contents |
|---|---|
| `00-remediation-index.md` | This index |
| `01-targeted-recovery-results.md` | Ten exact searches, archive services, combined 13-file coverage |
| `02-finding-disposition-matrix.md` | All eight R2D findings, dispositions |
| `03-change-log-and-verification.md` | Every existing-file modification, regeneration test, verification |
| `04-final-remediation-verdict.md` | Final verdict, R2F requirements |
| `manifests/RETRIEVAL-LOG.jsonl` | 14 R2E operations (10 exact searches, 4 archive-service ops) |
| `manifests/SEARCH-EVIDENCE.json` | Structured observable results for all 10 exact searches + archive assessments |
| `manifests/DISTRIBUTION-COVERAGE.json` | Combined 13-filename R2C+R2E coverage |
| `manifests/RECOVERY-STATE.json` | R2E accounting and dispositions |
| `tools/verify_r2e.py` | Deterministic self-verification (read-only) |

## Executive summary

All ten outstanding exact-filename searches were performed
individually and logged; none produced a relevant result. No
distribution was located or recovered — this is a completed
investigation, not a recovery success, and it is not required for
completion. Direct inspection was achieved for Softpile (KDX-era
utilities only) and FileForum ("No results found"); Macintosh
Repository direct catalogue search could not be executed through
the available fetch method and is qualified accordingly (external
indexing shows only the 2001 KDX bundle). Seven findings were
remediated locally (F001, F003–F008); F002 is deferred for the
owner retention decision. `tools/verify_r2e.py`: **ALL CHECKS PASS**
(41 checks). Verdict: **PASS — TARGETED RECOVERY AND CORRECTIONS
COMPLETE; READY FOR R2F**. R2E self-verification is not independent
closure; R2F determines that.
