# Phase R2B — Provenance and Derived-Metadata Corrections (F011, F012, F013)

## 1. F011 — Capture-timestamp provenance (MINOR)

**R2B.1 completion note.** R2B corrected the manifest/catalogue
timestamps below but did not modify
`CAPTURE-INVENTORY.json`. R2B.1 corrected candidate association
in that inventory by original URL **and** embedded capture
timestamp (24 assigned captures; R2-S025 correctly unassigned;
the ExampleProgram capture shared by R2-S004 and R2-S005) and
fixed `build_manifests.py` accordingly.

**Defect.** `SOURCE-MANIFEST.json` recorded the *requested*
timestamp as `capture_timestamp` for two candidates, differing
from the embedded/CDX capture:

| Candidate | Manifest (wrong) | Embedded/CDX capture (correct) |
|---|---|---|
| R2-S003 (MFile) | 20080605011122 | 20080605011111 |
| R2-S024 (KRE landing) | 20071115181625 | 20071216052145 |

**Correction.** `capture_timestamp` now records the embedded/CDX
capture; `requested_capture_timestamp` and
`embedded_capture_timestamp` are recorded explicitly;
`retrieval_url` and raw filenames are preserved unchanged as the
legacy requested-timestamp record. `build_manifests.py` emits the
same split so regeneration cannot revert it. Reports 02 (catalogue)
show both values.

The derived Markdown front matter for both files was already
embedded-based (correct) and required no change for this finding.
R2B did not rename any raw file.

**Disposition: REMEDIATED.**

## 2. F012 — Playback re-fetch non-reproducibility (INFORMATIONAL)

**R2B.1 correction notice.** Committed R2B mislabelled this
section as "ExampleProgram.kl equivalence" and recorded a
VERIFIED disposition. F012 is playback re-fetch
non-reproducibility: R2A re-downloaded R2-S001 and received
different bytes/hash. A preserved raw SHA-256 verifies the
stored 2026-12-25 response; it does not guarantee that a
subsequent Wayback playback retrieval will reproduce identical
bytes. CDX digests, not re-fetch hashes, are the stable
cross-check. Reports 03 and 08 were corrected in R2B.1 to state
this explicitly.

ExampleProgram.kl content equality (R2-S005 `id_` capture equals
R1 S26 after CRLF and leading/trailing blank-line normalisation;
267 content lines, 0 content differences; content equality, not
raw-byte identity) is a separately verified result recorded in
reports 04 and 08 and the manifests — it is not an F012
disposition.

**Disposition: REMEDIATED** (wording/qualification; completed in
R2B.1).

## 3. F013 — Derived provenance metadata (MINOR)

**Defect.** All 24 derived Markdown files carried a front-matter
`note:` claiming the authoritative source is `KL-old/ref/` (wrong
for R2 candidates). R2-S025 additionally had converter-fallback
provenance (`original_url: http://www.haxial.com/products/kre/`,
Wayback capture 20071216052145) although it is a live third-party
retrospective.

**Correction tool.** `docs/recovery/R2/tools/r2b_fix_derived_metadata.py`
(front-matter only):

- Replaces the `note:` line in all 24 mirrors with the R2 raw
  source (`docs/recovery/R2/raw/html/`).
- Corrects R2-S025 front matter: `original_url:
  https://kdx.technowiki.info/history.php`, empty Wayback fields,
  plus explicit `retrieval_source` / `provenance_correction` lines.
- Asserts the body after the closing `---` is byte-identical before
  and after each edit (fails closed).
- Updates `derived/markdown/MANIFEST.json`,
  `derived/markdown/MARKDOWN-SHA256.txt` and
  `manifests/DERIVED-SHA256.txt` (hashes recomputed after all
  writes).
- Idempotent; `--dry-run` supported; `--root` enables isolated
  fixture testing (passed: 2-file fixture corrected, bodies
  preserved, integrity records updated, second run a no-op).

**Why not `convert_ref.py --full`.** Regeneration would rewrite
bodies through the accepted converter (risking body changes) and
would reintroduce the fallback provenance for R2-S025. The
narrow front-matter tool changes metadata only and was verified
independently (`convert_ref.py --verify` passes after correction;
all 54 derived hashes re-verify). `convert_ref.py` was not
modified. The derived `README.md` provenance sentence and commands
were corrected to the R2 invocation.

**Disposition: REMEDIATED.**
