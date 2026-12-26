# Phase R2B — Duplicate/Variant and Accounting Corrections (F005, F006, F008, F010, F015)

## 1. F005 — Duplicate/variant classification (MINOR)

**Recomputed with `extract_text.py` + `difflib` during R2A and
re-confirmed against raw captures in R2B:**

| Candidate | R1 | Correct classification | Reason |
|---|---|---|---|
| R2-S017 | S24 | EXACT-EXTRACTED-BODY DUPLICATE | Extracted bodies identical (205 lines, ratio 1.000); raw playback bytes differ |
| R2-S018 | S09 | MINOR HISTORICAL CONTENT VARIANT | This capture lacks the `**** TO DO ****` proposing removal of `{ }` comments — a content difference, not formatting |
| R2-S019 | S11 | MINOR HISTORICAL CONTENT VARIANT | This capture lacks the `crtn` character name in one listing — a content difference, not formatting |
| R2-S005 | S26 | FORMATTING VARIANT (unchanged) | CRLF + leading/trailing blank lines only; content equality, not raw-byte identity |

**Correction.** `SOURCE-MANIFEST.json`, `DUPLICATE-MAP.json`,
`build_manifests.py`, reports 01, 02, 04 updated. Substantive
variant count unchanged: 10 (7 KRE + R2-S020, R2-S021, R2-S022).

**Disposition: REMEDIATED.**

## 2. F006 — Shared-digest accounting (MINOR)

R2 stated 11 shared pages. Recomputation from the preserved
status-200, digest-collapsed CDX indexes finds **13 shared
basenames**: 12 documentation pages (MArray, MText, MURL,
arith-overflow, attrib-types, errors, gensyntax, literal-numbers,
literal-text, oper-prec, refsubsets, translate) plus the docs index
(digest `MACWSGTMOBEUU3NJIGHRMV7UZP53SDCY`). Shared digest
establishes identical archived payload, not identical Wayback
playback bytes.

**Correction.** Reports 03, 04 and `DUPLICATE-MAP.json`
(`same_digest_compiler_kre_pages_not_fetched` + new
`same_digest_note`) corrected.

**Disposition: REMEDIATED.**

## 3. F010 / F015 — Retrieval and byte accounting (MINOR)

**Recomputed from `RETRIEVAL-LOG.jsonl` (immutable):**

- 65 log rows; 39 HTTP attempts (35 HTTP 200, 4 errors: 2×404,
  1×403, 1×500); 26 STORED artifacts; 38 unique requested URLs;
  9 CDX rows; **1 retry** (R2-S012, succeeded).
- Stored artifact bytes: **622,185** — verified.
- The log does not record CDX response sizes, error-body sizes, or
  the R2 web-search operations; those bytes are excluded from the
  622,185 total. The R2 claims of "39 lines, 0 retries, 3 failures"
  were incorrect.

**Correction.** Reports 00, 01, 08 now state 65 rows / 39 attempts /
1 retry / 4 failures and qualify the byte total as stored artifact
bytes only. `RECOVERY-STATE.json` pending-target phrasing qualified
(see also F009). The retrieval log itself was not modified.

**Disposition: REMEDIATED (F010, F015).**
