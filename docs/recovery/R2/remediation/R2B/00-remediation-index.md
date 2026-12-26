# Phase R2B — Historical Source Recovery Remediation: Index

**Authorization.** Phase R2B was authorized after the independent
R2A audit returned **CONDITIONAL PASS — RECOVERY REMEDIATION
REQUIRED** (16 findings: 0 CRITICAL, 4 MAJOR, 9 MINOR, 3
INFORMATIONAL). R2B corrects those findings in reports, manifests,
derived metadata and tooling. It does not recover new material,
admit candidates, resolve ambiguities, or modify raw evidence.

## Starting state

| Item | Value |
|---|---|
| R1 accepted baseline | `610ad3ac17cd1ef713912ff014d4bc4f484ba3f2` |
| R2 recovery commit | `eb7d536aa559c09419abed2be7b77972ca59f092` |
| R2A audit commit (starting HEAD) | `0c91031c5f5f975f2beb2b7f0098c841dd25796d` |
| KL-old baseline (read-only) | `6920656aecd3507b6ae2127797e96c2664085f30` |
| Initial working tree | clean |

The R2A audit was committed at `0c91031`; it was not uncommitted at
the start of R2B.

## Initial integrity verification (all passed, before any modification)

- Original 26 historical sources vs
  `docs/research/remediation/R1D/historical-corpus-sha256.txt`: no
  mismatches.
- `convert_ref.py --verify` (original mirror): "Verify OK: 26
  sources, 26 up-to-date".
- `RAW-SHA256.txt`: 26 entries, no mismatches.
- `SOURCE-MANIFEST.json`: no hash/size mismatches; 26 candidates,
  622,185 bytes.
- `DERIVED-SHA256.txt`: 54 entries, no mismatches.
- `convert_ref.py --source docs/recovery/R2/raw/html --dest
  docs/recovery/R2/derived/markdown --verify`: "Verify OK: 24
  sources, 24 up-to-date".

## Deliverables

| File | Contents |
|---|---|
| `00-remediation-index.md` | This index |
| `01-finding-disposition-matrix.md` | Disposition of all 16 R2A findings |
| `02-historical-content-corrections.md` | F001–F004 evidence and corrections |
| `03-duplicate-variant-and-accounting-corrections.md` | F005, F006, F008, F010 |
| `04-ambiguity-and-module-reconciliation.md` | F007, F008 recomputations |
| `05-provenance-and-derived-metadata-corrections.md` | F011, F012, F013 |
| `06-r2c-handoff.md` | F009, F014 bounded R2C handoff; F016 variant descriptions (completed in R2B.1) |
| `07-remediation-verdict.md` | Final verification and verdict |
| `immutable-inputs-sha256.txt` | Pre-remediation hashes of 46 immutable inputs |

## Scope controls

- Offline only. No network access, no Wayback/CDX queries, no
  downloads, no dependency installation.
- No modification of `docs/audit/R2A/`, `docs/recovery/R2/raw/`,
  `docs/recovery/R2/discovery/`, `RETRIEVAL-LOG.jsonl`,
  `RAW-SHA256.txt`, `AGENTS.md`, `KL-old/`, `docs/reference/`, or
  accepted R1 records.
- No candidate admission, no permanent S-series identifiers, no
  formal ambiguity resolution, no canonical syntax selection.
- All remediation work products are under this directory, except the
  corrected R2 reports, manifests, derived metadata and the two
  corrected utilities, which are the authorized correction targets.
