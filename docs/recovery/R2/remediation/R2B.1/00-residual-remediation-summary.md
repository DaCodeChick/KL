# Phase R2B.1 — Targeted Residual Recovery Remediation: Summary

## Phase purpose

Phase R2B reported **CONDITIONAL PASS — REMEDIATION COMPLETE
PENDING INDEPENDENT RE-VERIFICATION**. Supervisor inspection of
the committed R2B remediation (`028133ed44633785da11d0a8b422cb0cde2350ba`)
identified residual defects in finding identities, severities,
provenance reconciliation, historical variant descriptions,
ambiguity-to-evidence mappings, ambiguity-impact assessment,
historical development claims, and subsequent phase ordering.
Phase R2B.1 corrects those residual defects only. It does not
repeat the R2A audit or the R2B remediation, does not perform new
historical recovery, does not admit any candidate, does not
resolve any ambiguity, and does not select canonical syntax.
Historical specification fidelity takes precedence over apparent
progress or a favourable verdict.

## Starting state

| Item | Value |
|---|---|
| Starting Git revision (KL HEAD) | `028133ed44633785da11d0a8b422cb0cde2350ba` (R2B remediation commit) |
| Initial working tree | Clean (`git status`: no modified or untracked files; `main...origin/main`) |
| Accepted R1 baseline | `610ad3ac17cd1ef713912ff014d4bc4f484ba3f2` (present) |
| R2 recovery commit | `eb7d536aa559c09419abed2be7b77972ca59f092` (present) |
| Independent R2A audit commit | `0c91031c5f5f975f2beb2b7f0098c841dd25796d` (present) |
| R2B remediation commit | `028133ed44633785da11d0a8b422cb0cde2350ba` (present; 53 changed files, verified by `git show --stat`) |
| Historical KL-old baseline | `6920656aecd3507b6ae2127797e96c2664085f30` (present; working tree clean; strictly read-only throughout) |
| Project-owner modifications | None found at start; the working tree was clean, so no unrelated owner modifications were at risk of being overwritten |

## Authorized scope

Modified only, as required for verified residual corrections:

- `docs/recovery/R2/reports/` (00, 01, 02, 03, 04, 05, 06, 08, 09, 10)
- `docs/recovery/R2/manifests/` (`CAPTURE-INVENTORY.json`,
  `DUPLICATE-MAP.json`, `SOURCE-MANIFEST.json`)
- `docs/recovery/R2/remediation/R2B/` (01, 03, 04, 05, 06, 07, 00)
- `docs/recovery/R2/tools/build_manifests.py`

New work products are confined to
`docs/recovery/R2/remediation/R2B.1/`. No derived Markdown files
were modified (none required a residual provenance correction;
see `02` §7). Not modified: `AGENTS.md`, KL-old, `docs/reference/`,
accepted R1 research/acceptance, `docs/audit/R2A/`,
`docs/recovery/R2/raw/`, `docs/recovery/R2/discovery/`,
`RETRIEVAL-LOG.jsonl`, `RAW-SHA256.txt`,
`immutable-inputs-sha256.txt`, or any R1 audit/remediation record.
No commit or push was made.

## Supervisor finding inventory

| Finding | Subject | Disposition (R2B.1) |
|---|---|---|
| R2B-SUP-01 | Incorrect audit finding identities (F006, F012, F015, F016) | REMEDIATED |
| R2B-SUP-02 | Incomplete capture inventory reconciliation | REMEDIATED |
| R2B-SUP-03 | Incomplete historical variant descriptions (R2-S021, R2-S022) | REMEDIATED |
| R2B-SUP-04 | Incorrect supported ambiguity mappings (AM-05, AM-46) | REMEDIATED |
| R2B-SUP-05 | Incorrect ambiguity descriptions (AM-40) | REMEDIATED |
| R2B-SUP-06 | Missing complete ambiguity-impact matrix | REMEDIATED |
| R2B-SUP-07 | Missing AM-02 evidence relationship | REMEDIATED |
| R2B-SUP-08 | Incorrect subsequent phase ordering | REMEDIATED |
| (related) | Unsupported "independently evolving" development claim | REMEDIATED |

Evidence for each disposition, verification method and remaining
limitations are given in `01` §3 and `04`.

## Remediation methodology

1. Read `AGENTS.md`, then the required R2A audit documents, the
   eight R2B remediation documents, the accepted R1 acceptance
   record and the ambiguity register, before modifying anything.
2. Ran all initial integrity checks (below) before modifying any
   file; all passed.
3. Verified each supervisor assertion independently against the
   committed R2A audit and primary evidence (raw HTML, preserved
   CDX discovery records, retrieval log, register) — not against
   earlier prompts or summaries.
4. Used deterministic tools for extraction and verification
   (hash checks, CDX digest comparison, retrieval-log recomputation,
   `extract_text.py` + `difflib` variant recomputation, ambiguity
   matrix parsing); reasoning was reserved for historical-evidence
   interpretation, candidate-to-ambiguity relevance, and
   classification.
5. Corrected `build_manifests.py` and the manifests together so
   regeneration does not reintroduce the defects; tested the
   capture-association fix on an isolated fixture
   (`tools/fix_capture_inventory.py --self-test`).
6. Re-ran the full verification (`tools/verify_r2b1.py`) after all
   corrections.

## Initial integrity results (all passed, before any modification)

| Check | Result |
|---|---|
| Original 26 historical sources vs `docs/research/remediation/R1D/historical-corpus-sha256.txt` (run from KL-old root, where the manifest's `ref/…` paths resolve) | 26/26 OK |
| Original Markdown mirror `convert_ref.py --verify` | Verify OK: 26 sources, 26 up-to-date |
| R2 raw artifacts vs `manifests/RAW-SHA256.txt` (run from `docs/recovery/R2/`) | 26/26 OK |
| R2 derived artifacts vs `manifests/DERIVED-SHA256.txt` (run from `docs/recovery/R2/`) | 54/54 OK |
| R2 Markdown mirror `convert_ref.py --source docs/recovery/R2/raw/html --dest docs/recovery/R2/derived/markdown --verify` | Verify OK: 24 sources, 24 up-to-date |
| 46 immutable inputs vs `docs/recovery/R2/remediation/R2B/immutable-inputs-sha256.txt` (run from KL root) | 46/46 OK |
| R2A audit vs its committed baseline `0c91031…` | `git diff` empty; working tree clean |

Manifest path bases matter: the R1D corpus manifest resolves
relative to KL-old, the R2 raw/derived manifests relative to
`docs/recovery/R2/`, and the immutable-input manifest relative
to the KL root. Running any of them from the wrong directory
produces spurious "No such file" errors; this is a path-base
issue, not an integrity failure.

## Deliverable inventory

| File | Contents |
|---|---|
| `00-residual-remediation-summary.md` | This summary |
| `01-finding-identity-and-disposition-reconciliation.md` | All 16 original R2A finding identities, corrected mappings, disposition totals, SUP-01…SUP-08 dispositions |
| `02-residual-evidence-and-provenance-corrections.md` | Capture inventory, variant descriptions, S018/S019, shared digests, playback, development claims, uncertainties |
| `03-ambiguity-reconciliation-and-verification.md` | AM identity verification, AM-05/AM-46/AM-40/AM-02 assessments, 60-row matrix verification, impact totals, observations |
| `04-change-log-and-remediation-verdict.md` | Every modified/new file, final integrity, regression verification, verdict, blockers, next phase |
| `tools/fix_capture_inventory.py` | Deterministic by-capture association correction (fixture-tested) |
| `tools/verify_r2b1.py` | Deterministic offline verification of all R2B.1 checks |
