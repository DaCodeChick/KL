# Phase R2B — Duplicate/Variant and Accounting Corrections (F005, F006, F010, F015)

**R2B.1 correction notice.** The committed R2B version of this
document headed §2 "F006 — Shared-digest accounting" and §3
"F010 / F015 — Retrieval and byte accounting". Those labels were
wrong: F006 is extracted-body duplicate terminology and F015 is
the same-digest count undercount (retrieval accounting is F010).
The substantive corrections in §1–§3 were performed but
mislabelled; identities, severities and the 500→503 / R2-S012→
R2-S021 retry correction are repaired here and in R2B.1.

## 1. F005 — Duplicate/variant classification (MINOR)

**Recomputed with `extract_text.py` + `difflib` during R2A and
re-confirmed against raw captures in R2B:**

| Candidate | R1 | Correct classification | Reason |
|---|---|---|---|
| R2-S017 | S24 | EXACT-EXTRACTED-BODY DUPLICATE | Extracted bodies identical (205 lines, ratio 1.000); raw playback bytes differ |
| R2-S018 | S09 | SUBSTANTIVE HISTORICAL VARIANT (ONE-LINE CONTENT DIFFERENCE) | This capture lacks the `**** TO DO ****` proposing removal of `{ }` comments — a one-line substantive content difference, not formatting (R2B.1 terminology correction) |
| R2-S019 | S11 | SUBSTANTIVE HISTORICAL VARIANT (ONE-LINE CONTENT DIFFERENCE) | This capture lacks the `crtn` character name (0x000D Carriage return) in one listing — a one-line substantive content difference, not formatting (R2B.1 terminology correction) |
| R2-S005 | S26 | FORMATTING VARIANT (unchanged) | CRLF + leading/trailing blank lines only; content equality, not raw-byte identity |

**Correction.** `SOURCE-MANIFEST.json`, `DUPLICATE-MAP.json`,
`build_manifests.py`, reports 01, 02, 04 updated. Substantive
content-variant accounting (R2B.1): 10 multi-difference variants
(7 KRE + R2-S020, R2-S021, R2-S022) plus 2 one-line substantive
content variants (R2-S018, R2-S019) = **12** substantive
content variants in total.

**Disposition: REMEDIATED.**

## 2. F015 — Same-digest count undercount (INFORMATIONAL)

R2 stated 11 shared pages. Recomputation from the preserved
status-200, digest-collapsed CDX indexes finds **13 shared
basenames**: 12 documentation pages (MArray, MText, MURL,
arith-overflow, attrib-types, errors, gensyntax, literal-numbers,
literal-text, oper-prec, refsubsets, translate) plus the docs index
(digest `MACWSGTMOBEUU3NJIGHRMV7UZP53SDCY`). Shared digest
establishes identical archived payload, not identical Wayback
playback bytes. R2B.1 re-verified the list directly from
`cdx-compiler-prefix.json` / `cdx-kre.json` by corresponding
relative path: the list is correct, but the shared digest for
attrib-types, literal-numbers and literal-text is the later
capture in each tree (ABJT…, VCX…, N6B…), not the
R2-S017/R2-S019/R2-S020 candidate captures; this qualification
was added to reports 03/04 and the duplicate map.

**Correction.** Reports 03, 04 and `DUPLICATE-MAP.json`
(`same_digest_compiler_kre_pages_not_fetched` + new
`same_digest_note`) corrected.

**Disposition: REMEDIATED** (performed under the incorrect F006
label in committed R2B; identity corrected in R2B.1).

## 2a. F006 — "EXACT DUPLICATE" terminology (INFORMATIONAL)

R2-S017's extracted body is identical to R1 S24 (205 lines, ratio
1.000) while its raw playback bytes differ. The manifest value
`EXACT-EXTRACTED-BODY DUPLICATE` was adopted in R2B, explicitly
distinguishing extracted-body equality from raw-byte identity.
**Disposition: REMEDIATED** (under the incorrect F006 label for
shared-digest accounting in committed R2B; identity corrected in
R2B.1).

## 3. F010 — Request/byte accounting misstatements (MINOR)

**Recomputed from `RETRIEVAL-LOG.jsonl` (immutable):**

- 65 log rows; 39 HTTP attempts (35 HTTP_OK, 4 errors: 2×404,
  1×403, 1×503); 26 STORED artifacts; 38 unique requested URLs;
  9 CDX discovery responses; **1 retry** (R2-S021 Expressions,
  503→200, succeeded). (R2B.1 correction: committed R2B stated
  1×500 and R2-S012.)
- Stored artifact bytes: **622,185** — verified.
- The log does not record CDX response sizes, error-body sizes, or
  the R2 web-search operations; those bytes are excluded from the
  622,185 total. The R2 claims of "39 lines, 0 retries, 3 failures"
  were incorrect.

**Correction.** Reports 00, 01, 08 now state 65 rows / 39 attempts /
1 retry / 4 failures and qualify the byte total as stored artifact
bytes only. `RECOVERY-STATE.json` pending-target phrasing qualified
(see also F009). The retrieval log itself was not modified.

**Disposition: REMEDIATED (F010).**
