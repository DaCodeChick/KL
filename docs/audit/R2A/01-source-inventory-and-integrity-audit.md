# 01 — Source Inventory and Integrity Audit

## 1. Independently recomputed inventory

| Measure | R2 claim | Independently recomputed | Result |
|---|---|---|---|
| Raw artifacts on disk (`docs/recovery/R2/raw/`) | 26 | 26 files (24 `html/`, 2 `other/`); 26 entries in `RAW-SHA256.txt`; 26 `STORED` log rows | **Verified** |
| Primary / secondary | 25 / 1 | `SOURCE-MANIFEST.json`: 25 `PRIMARY - ORIGINAL HAXIAL PUBLICATION`, 1 `SECONDARY - RETROSPECTIVE` (R2-S025) | **Verified** |
| Candidate IDs | R2-S001–R2-S026, unique | 26 IDs, all unique, contiguous; every ID maps to exactly one raw file; every raw file is in the manifest; every catalogue row maps to a manifest entry | **Verified** |
| R1 ID reassignment | none implied | No R1 `S##` identifier reassigned; `related_r1_sources` are cross-references only | **Verified** |
| Distinct raw hashes | (implied distinct) | 26 distinct SHA-256 values; sum of `byte_size` = **622,185** bytes | **Verified** |
| Distinct original URLs | not stated | **24** distinct `original_historical_url` values: R2-S004/S005 share the `ExampleProgram.kl.txt` URL; R2-S006/S007 share the `compiler/download/` URL | **Verified** (see §2) |
| Derived files | 54 | 54 files under `derived/` (31 `markdown/`, 23 `extracted/`); 54 entries in `DERIVED-SHA256.txt` | **Verified** |
| Failed retrievals as candidates | none | 4 `HTTP_ERROR` log rows (503, 403, 2×404) have no artifact and no candidate ID | **Verified** |

### Categories that must not be conflated

- **Retrieved artifacts:** 26 raw files.
- **Unique raw representations:** 26 (all hashes distinct), but
  R2-S004 and R2-S005 are two representations (playback wrap vs
  `id_`) of one archived text file, and R2-S017's extracted body is
  identical to R1 S24.
- **Distinct historical destinations (URLs):** 24.
- **Distinct historical documents:** 24 URL identities; 10 of those
  URLs are new relative to R1 (R2-S001, S002, S003, `compiler/download/`,
  `kre/download/`, `kre/download/old/`, `compiler/`, `kre/`, `haxial.com/`,
  technowiki — the last being the secondary source). Those 10 URLs
  are represented by 11 candidates (10 primary, R2-S006/S007 sharing
  one URL, + R2-S025); the remaining 15 candidates are alternative
  captures/variants of pages already in the R1 corpus (see `03`).
- **Substantive historical variants:** **10** (verified in `03` §2).
- **Duplicate / formatting representations:** 1 extracted-body
  duplicate (S017), 2 one-line variants mislabelled "formatting"
  (S018, S019 — F005), 1 archive-infrastructure variant (S004).

## 2. Manifest consistency

- `SOURCE-MANIFEST.json` hash and byte size match the file on disk
  for all 26 candidates (recomputed). `local_derived_path` is null
  exactly for S004/S005 (the two non-HTML artifacts); all 24 HTML
  candidates have a derived Markdown file, and
  `derived/markdown/MANIFEST.json` hashes match both source and
  generated files for all 24.
- `RAW-SHA256.txt` paths are relative to `docs/recovery/R2/` (not the
  repository root); with that base, all 26 entries verify, no missing
  or unexpected raw files. Same for `DERIVED-SHA256.txt` (54/54).
- `URL-INVENTORY.json`: 1,941 distinct destinations = 773 from
  `docs/reference/LINK-MAP.json` plus CDX originals — recomputed
  count of entries matches the stated total.
- Defects (recorded, not repaired): `CAPTURE-INVENTORY.json` assigns
  `candidate_id` by URL alone, so S004 is overwritten by S005 and
  S006 by S007, and every capture of `haxial.com:80/` is labelled
  R2-S026 (15 rows). Its 2,357 rows are the `haxial.com/*` CDX
  result (the other two "main" indexes are subsets). See F011.

## 3. Original corpus and mirror integrity

- All **26** files in `KL-old/ref/` match
  `docs/research/remediation/R1D/historical-corpus-sha256.txt`
  (recomputed from `KL-old` at baseline
  `6920656aecd3507b6ae2127797e96c2664085f30`; KL-old clean).
- `python3 docs/reference/tools/convert_ref.py --verify` →
  **"Verify OK: 26 sources, 26 up-to-date"**.
- R2 derived pair: `convert_ref.py --source docs/recovery/R2/raw/html
  --dest docs/recovery/R2/derived/markdown --verify` →
  **"Verify OK: 24 sources, 24 up-to-date"** (verification only;
  nothing regenerated).
- Scope note: integrity is established from the R1D baseline
  forward only. Pre-R1B integrity is not independently established,
  as the R1 acceptance record states.

## 4. Commit scope verification

`git diff --name-status 610ad3a… eb7d536…`: **112 added, 0 modified,
0 deleted** — the R2 claim is verified. No implementation files, no
`docs/reference/` or `docs/research/` modifications (except the
new acceptance record), no `AGENTS.md` change, no candidate merged
into the authoritative corpus. Empty `raw/archives/` and
`raw/documents/` directories exist locally but are untracked and
contain no files.

## 5. Integrity findings

No hash, size, or presence failure was found in the original corpus,
the original mirror, the R2 raw set, or the R2 derived set. Integrity
defects are confined to **metadata and accounting** (capture
timestamps F011, derived frontmatter F013, request/byte reporting
F010) and to **classification wording** (F005, F006). Raw artifact
integrity itself is **PASS**; provenance and reporting require
remediation before formal acceptance (see `06`, `08`).
