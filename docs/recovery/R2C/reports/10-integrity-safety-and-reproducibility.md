# R2C — Integrity, Safety and Reproducibility

## 1. Initial and final integrity results

Initial (before external recovery) and final (after all R2C
work) results are identical:

| Check | Result |
|---|---|
| Original 26 historical sources | 26/26 OK |
| Original Markdown mirror `--verify` | Verify OK: 26 |
| R2 raw artifacts | 26/26 OK |
| R2 derived artifacts | 54/54 OK |
| R2 Markdown mirror `--verify` | Verify OK: 24 |
| 46 immutable inputs | 46/46 OK |
| R2A audit vs committed baseline | Unchanged |
| R2 discovery / retrieval log | Unchanged |
| KL-old | Clean, unchanged |
| `verify_r2b1.py` | ALL CHECKS PASS |

## 2. R2C artifact integrity

- `manifests/RAW-SHA256.txt`: 1 entry (R2C-S001, 8,206 bytes).
- `manifests/DERIVED-SHA256.txt`: 1 entry (derived text).
- `manifests/QUARANTINE-SHA256.txt`: explicit empty inventory.
- All hashes re-verified by `tools/verify_r2c.py`.

## 3. Archive extraction safety

No archive was downloaded or extracted; extraction safety
procedures were not triggered. No extraction escaped the
workspace; `quarantine/` is empty and gitignored.

## 4. Tooling and methods

- Deterministic extraction of distribution filenames from
  preserved R2 listing raw HTML.
- `tools/log_op.py` for append-only retrieval logging.
- `tools/verify_r2c.py` for deterministic final verification.
- Web search / fetch tools for discovery; `curl` (local, inside
  KL) for the single artifact download.
- Register parsing for the 60-row ambiguity matrix.

## 5. Scope-compliance verification

- No historical software was executed (no artifact existed to
  execute; no compatibility layer used).
- No upload to external analysis services occurred.
- No prohibited action was taken (no accounts, authentication,
  CAPTCHA/paywall circumvention, or contact with developers/
  operators).
- Persistent modifications are confined to
  `docs/recovery/R2C/`. No R1/R2/audit/remediation record was
  modified; no mirror was regenerated.
- The previous Zig implementation was not consulted.
- `git diff --check` clean; see `11` for final status.

## 6. Reproducibility limitations

Search results are time-dependent and provider-dependent;
exact result sets cannot be reproduced byte-for-byte. The
retrieval log records queries, outcomes, and limitations so
the investigation is auditable even where result pages are
not archived. Transferred byte counts are not measurable for
search/fetch operations (see `09` §4).
