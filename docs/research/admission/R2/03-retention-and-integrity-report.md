# Retention and Integrity Report — R2C-S001 (OD-R2-001)

## Action

The complete R2C-S001 raw HTML and derived text were copied to
the ignored local directory:

- `docs/recovery/R2C/local-retention/R2C-S001-wine-devel-msg05887-20011027.html`
- `docs/recovery/R2C/local-retention/R2C-S001-wine-devel-msg05887-20011027.txt`

Only after verification were the original tracked copies
removed from the current working tree. No Git history was
rewritten and no force-push was made.

## Pre-removal verification (all passed)

| Check | Result |
|---|---|
| Destination inside KL | Yes — `docs/recovery/R2C/local-retention/` |
| Raw HTML SHA-256 (copy = original) | `2f3c797688917cbb631153d75d0f38852447a04efebc50285989d7a132f7cc05` (matches `RAW-SHA256.txt`) |
| Derived text SHA-256 (copy = original) | `3b91e9f871c9b31afdef37f5e0235a99fc126e51c5693ccb17d34707e2cde9b7` (matches `DERIVED-SHA256.txt`) |
| Byte identity (`cmp`) | Both files identical |
| Ignored by Git | Yes — `.gitignore` rule `docs/recovery/R2C/local-retention/` (verified with `git check-ignore`) |

## Historical preservation

Original retrieval records, source-manifest provenance,
licensing classification (`PUBLIC DOWNLOAD PERMITTED;
REDISTRIBUTION UNESTABLISHED`), admission recommendation
(SECONDARY CONTEXT ONLY), and all audit records are unchanged.
Historical integrity manifests still reference the historical
tracked paths; they are preserved as historical records, not
rewritten. Existing verification utilities (`verify_r2c.py`,
`verify_r2d.py`, `verify_r2f.py`) retain their historical
baseline assumptions and are unchanged.

## Availability semantics

- Locally available retained artifact, hash verified:
  the owner has the ignored local copy.
- Locally unavailable (e.g. clean clone): metadata, hashes,
  and summary remain in the catalogue; absence is the
  authorized retention disposition, **not** evidence loss or
  corruption. The local copy is not backed up by Git.
- Actual integrity mismatch: hash differs from the recorded
  value — report as a defect.

## Historical Git retention limitation

Removing the artifacts from the current tracked tree does
**not** remove them from previous commits or existing remote
copies. This is a conservative retention decision, not a
finding of infringement.

## Current-corpus verification

`docs/reference/catalogue/tools/verify_catalogue.py`
distinguishes locally-available (hash-verified), locally
unavailable (metadata preserved), and mismatched retained
artifacts.
