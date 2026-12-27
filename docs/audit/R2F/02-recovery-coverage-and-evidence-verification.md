# R2F — Recovery Coverage and Evidence Verification

## 1. Ten R2E exact-filename operation checks

Each was matched independently against the required mapping
(operation id → exact filename → quoted literal query) in both
`RETRIEVAL-LOG.jsonl` and `SEARCH-EVIDENCE.json`:

| Operation | Filename | Distinct provider id | Evidence consistent | Outcome |
|---|---|---|---|---|
| R2E-OP-001 | `HaxialCompiler_a16_MSWin.zip` | yes | yes (5 URLs) | NO RELEVANT RESULT WITHIN SEARCHED SCOPE |
| R2E-OP-002 | `HaxialCompiler_a17_MSWin.zip` | yes | yes | NO RELEVANT RESULT WITHIN SEARCHED SCOPE |
| R2E-OP-003 | `HaxialCompiler_a18_MSWin.zip` | yes | yes | NO RELEVANT RESULT WITHIN SEARCHED SCOPE |
| R2E-OP-004 | `HaxialCompiler_a19_MSWin.zip` | yes | yes | NO RELEVANT RESULT WITHIN SEARCHED SCOPE |
| R2E-OP-005 | `HaxialCompiler_a20_MSWin.zip` | yes | yes | NO RELEVANT RESULT WITHIN SEARCHED SCOPE |
| R2E-OP-006 | `HaxialCompiler_a21_MSWin.zip` | yes | yes | NO RELEVANT RESULT WITHIN SEARCHED SCOPE |
| R2E-OP-007 | `HaxialCompiler-0-23-MSWin.zip` | yes | yes | NO RELEVANT RESULT WITHIN SEARCHED SCOPE |
| R2E-OP-008 | `HaxialCompiler-0-24-MSWin.zip` | yes | yes | NO RELEVANT RESULT WITHIN SEARCHED SCOPE |
| R2E-OP-009 | `HaxialCompiler-0-25-MSWin.zip` | yes | yes | NO RELEVANT RESULT WITHIN SEARCHED SCOPE |
| R2E-OP-010 | `HaxialCompiler-0-26-MSWin.zip` | yes | yes | NO RELEVANT RESULT WITHIN SEARCHED SCOPE |

All queries are individually quoted; no combined, stem, or
generic query was counted as a substitute. Filenames were
independently re-extracted from the preserved R2-S006–S009 raw
listings (exactly 13, underscore a-series / hyphen 0-series).

## 2. Combined thirteen-filename coverage

R2C log recomputation confirms exactly three individually
logged exact `.zip` queries (a15, a22, 0-27). Together with the
ten R2E operations, all 13 filenames have individually
traceable exact searches. `DISTRIBUTION-COVERAGE.json` and the
corrected `DISTRIBUTION-INVENTORY.json` attribute each file to
the correct phase; no R2E operation was reassigned to R2C.

## 3. Archive-service assessments

- **Softpile**: R2E-OP-011 records direct publisher-page
  inspection (KDX-era utilities only). The recorded conclusion
  is correctly scoped to the inspected page; no exhaustive
  coverage is claimed.
- **FileForum**: R2E-OP-012 records a direct search returning
  an explicit "No results found". Preserved as an operation
  record only; the live result was not (and offline could not
  be) independently reproduced.
- **Macintosh Repository**: R2E-OP-013/014 honestly record
  that no direct catalogue search was achieved (404 /
  home-page fallback) and that external indexing shows only
  the 2001 KDX bundle. Corrected R2C report 01 distinguishes
  R2C external queries from R2E inspection attempts. No direct
  catalogue coverage is claimed.

## 4. Distribution inventory reconciliation

Verified: 13 filenames; phase-accurate `search_channels` (the
ten R2E files no longer claim an R2C exact search); per-file
`r2e_follow_up` operation references consistent with the R2E
log; direct inspection vs external indexing distinguished;
access limitations explicit; no distribution described as
recovered; negatives restricted to searched scope. Original
R2C retrieval log unchanged since `3d53a4a`.

## 5. Search evidence limitations

The preserved evidence establishes: investigation structure,
per-query coverage, and recorded result URLs. It does **not**
preserve result titles/snippets, and provider response
identifiers do not independently authenticate responses.
`result_count` is correctly null (not zero); five displayed
results are not a total count. These are documented limitations
of a search-engine investigation, not material defects: the
authorized obligation was to perform and log individual exact
searches, which the preserved records establish. No search was
repeated (offline phase).

## 6. Network accounting

R2C recomputed from the unchanged log: 48 records
(36 SEARCH / 4 ARCHIVE_SEARCH / 1 CDX / 7 GET), 0 retries,
8,206 stored bytes, all transferred-byte fields null. R2E:
14 log records, 16 claimed tool invocations (ceiling 60),
0 retries, 0 artifact bytes, all metered fields null. Corrected
reports present the 16% figure only as a record-count estimate.
No budget violation is evidenced or inferred; no verified
compliance with unmeasurable limits is claimed.

## 7. F014 closure rationale

R2C executed the authorized scope across all six categories;
the only insufficient category was the ten exact distribution
filenames. R2E completed exactly that investigation plus the
archive-service qualifications. Closure requires completion of
the reasonable authorized investigation — not location or
recovery of a distribution, exhaustive archive coverage, or
proof of permanent loss. **R2D-F001 and R2A-F014 are CLOSED.**
