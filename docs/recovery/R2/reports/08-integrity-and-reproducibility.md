# Phase R2 — Integrity and Reproducibility Verification

## 1. Raw artifact integrity

- `../manifests/RAW-SHA256.txt` (26 entries) re-verified:
  `sha256sum -c` → all pass. Each candidate's SHA-256 in
  `../manifests/SOURCE-MANIFEST.json` matches the file on disk.
- `../manifests/DERIVED-SHA256.txt` (54 derived files) re-verified:
  `sha256sum -c` → all pass.

## 2. Derived Markdown integrity

- Conversion run with the accepted, unmodified utility:
  `python3 docs/reference/tools/convert_ref.py --source docs/recovery/R2/raw/html --dest docs/recovery/R2/derived/markdown`
  → "Converted: 24".
- Re-verification: `--verify` on the R2 raw/derived pair →
  "Verify OK: 24 sources, 24 up-to-date".
- Spot checks: no identifier-boundary corruption in the KRE
  Expressions/References tables; `MORE INFO TO BE WRITTEN` and
  `default;` preserved in R2-S012; record `Create` examples preserved
  in R2-S014.

## 3. Example-program identity

`id_` raw capture (R2-S005) vs `KL-old/ref/examples/ExampleProgram.kl`:
identical after CRLF and leading/trailing blank-line normalisation
(267 content lines; 0 content differences). This is content
equality, not raw-byte identity. It corroborates both the capture
and the R1 example independently.

## 4. Accepted corpus unchanged

- All 26 files in `KL-old/ref/` still match
  `docs/research/remediation/R1D/historical-corpus-sha256.txt`
  (re-checked at phase end).
- `python3 docs/reference/tools/convert_ref.py --verify` →
  "Verify OK: 26 sources, 26 up-to-date" (unchanged).
- `git status` shows only untracked `docs/recovery/` and
  `docs/research/acceptance/`; no R1 research, audit, mirror or
  configuration file modified. KL-old HEAD unchanged and clean.
- `git diff --check` clean for all R2 work products.

## 5. Retrieval reproducibility

- `../manifests/RETRIEVAL-LOG.jsonl` records the 65 retrieval-log
  rows (39 HTTP attempts: 35 HTTP 200, 4 errors: 2×404, 1×403,
  1×500), with URL, status, latency, hash and byte size. The single
  retry (R2-S012) succeeded. Failed attempts are preserved, not
  deleted. The log does not record CDX response sizes, error-body
  sizes, or the R2 web-search operations; the 622,185-byte total is
  stored artifact bytes only.
- `../manifests/RECOVERY-STATE.json` records budget consumption
  (39/300 requests, 26/150 artifacts, 622,185/1 GiB bytes) and the
  pending-target list.
- All fetches used `../tools/r2_fetch.py` (sequential, budget-capped).
  CDX discovery inputs are preserved in `../discovery/`.

## 6. Known limits of this verification

Integrity is established for the R2 baseline forward (from the R1D
corpus baseline, as in R1E). Raw Wayback responses were preserved as
received, including playback chrome; content claims were checked
against the raw HTML, not only the derived Markdown.
