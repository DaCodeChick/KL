# Phase R2B — Remediation Verdict

## Verdict

**CONDITIONAL PASS — REMEDIATION COMPLETE PENDING INDEPENDENT
RE-VERIFICATION**

**R2B.1 correction notice.** The committed R2B disposition
counts (14 REMEDIATED, 1 VERIFIED, 1 DEFERRED) were wrong:
four finding identities/severities were mis-associated, and
F007/F011/F016 were incomplete. Corrected disposition totals
(see corrected `01`): 15 REMEDIATED, 1 DEFERRED WITH
JUSTIFICATION (F014), 0 VERIFIED, 0 PARTIALLY REMEDIATED,
0 BLOCKED. F007, F011 and F016 were completed in R2B.1.
No raw artifact, discovery record, retrieval log, or R2A audit
record was modified by R2B or R2B.1. The verdict is conditional
because independent re-verification of the remediation (and
formal R2 acceptance) remains a separate, separately authorized
step.

## Final verification results

| Check | Result |
|---|---|
| Original 26 historical sources vs `historical-corpus-sha256.txt` (from KL-old) | 0 mismatches |
| Original mirror `convert_ref.py --verify` | Verify OK: 26 sources |
| R2 raw `RAW-SHA256.txt` | 26/26 OK |
| R2 derived `DERIVED-SHA256.txt` | 54/54 OK |
| R2 mirror `convert_ref.py --verify` (R2 raw/derived pair) | Verify OK: 24 sources |
| Immutable inputs (`immutable-inputs-sha256.txt`, 46 files) | All match pre-remediation hashes |
| `SOURCE-MANIFEST.json` spot checks | 26 candidates, 622,185 bytes; R2-S003 capture 20080605011111 (requested 20080605011122); R2-S024 capture 20071216052145 |
| Ambiguity totals recomputed (R2B.1) | 12 PARTIALLY CLARIFYING + 3 CORROBORATING + 5 CONTEXTUAL ONLY + 40 NO NEW EVIDENCE = 60; 0 resolved |
| Module totals recomputed | Union 28 names: 4 held, 24 absent |
| Duplicate totals recomputed (R2B.1) | 12 substantive content variants (10 multi-difference + 2 one-line); 1 exact extracted-body duplicate |
| Accounting recomputed | 65 log rows; 39 HTTP attempts (35 HTTP_OK, 4 errors: 2×404, 1×403, 1×503); 1 retry (R2-S021, 503→200); 622,185 stored bytes |
| `git diff --check` | Clean (exit 0) |
| KL HEAD | `0c91031c5f5f975f2beb2b7f0098c841dd25796d` (unchanged; work uncommitted) |
| KL-old | Clean, HEAD `6920656aecd3507b6ae2127797e96c2664085f30` |

## Files changed by R2B

- Reports: `docs/recovery/R2/reports/00`–`10` (all 11 corrected).
- Manifests: `SOURCE-MANIFEST.json`, `DUPLICATE-MAP.json`,
  `RECOVERY-STATE.json`, `DERIVED-SHA256.txt`.
- Derived: 24 Markdown mirrors (front matter only), `MANIFEST.json`,
  `MARKDOWN-SHA256.txt`, `README.md`.
- Utilities: `build_manifests.py` (assessment corrections);
  new `r2b_fix_derived_metadata.py` (fixture-tested).
- New: `docs/recovery/R2/remediation/R2B/` (this deliverable set).

Not changed: `docs/audit/R2A/`, `docs/recovery/R2/raw/`,
`docs/recovery/R2/discovery/`, `RETRIEVAL-LOG.jsonl`,
`RAW-SHA256.txt`, `AGENTS.md`, `docs/reference/`, `KL-old/`, all
R1 research/audit/remediation records.

## Next steps (separate authorization required)

1. Phase R2B.1 targeted residual remediation (completed; see
   `../R2B.1/`).
2. Phase R2C — bounded additional historical recovery (handoff
   in `06`), only if authorized, with licensing review and no
   execution. F014 remains deferred until R2C is executed.
3. Phase R2D — independent closure verification of remediation
   and additional recovery.
4. Formal R2 acceptance and corpus admission review (project-
   owner decision) — only after R2C and R2D.
5. Phase R3 specification reconciliation, then R4 owner
   decisions, R5 requirements freeze, D1 architecture, M1
   implementation.

Phase R2B stops here. No R2C, closure verification, acceptance,
admission, or implementation work was started.
