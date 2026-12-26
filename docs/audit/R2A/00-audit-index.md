# Phase R2A — Independent Historical Source Recovery and Provenance Audit: Index

## Audit purpose

Independently determine whether the Phase R2 historical source
recovery (`docs/recovery/R2/`, commit
`eb7d536aa559c09419abed2be7b77972ca59f092`) is authentic, intact,
faithfully represented, correctly classified, and supported by primary
evidence — without assuming the R2 verdict, provenance classifications,
recovery statistics, or historical interpretations are correct. This is
an audit phase only: no remediation, no additional recovery, no
corpus admission, no ambiguity resolution, no canonical-syntax
decision was performed.

**Final verdict: CONDITIONAL PASS — RECOVERY REMEDIATION REQUIRED**
(see `08-audit-verdict.md`). Mandatory remediations (findings
R2A-F001, F002, F004, F007, F009, F011, F013, F016; plus the
accounting corrections in F008/F010) precede any additional targeted
recovery, which is separately recommended (F014).

## Starting state

| Item | Value |
|---|---|
| Active repository | `~/Documents/GitHub/KL/` (`main`) |
| Starting Git revision (HEAD) | `eb7d536aa559c09419abed2be7b77972ca59f092` |
| Initial working-tree status | Clean (`git status --porcelain` empty) |
| Accepted R1 baseline | `610ad3ac17cd1ef713912ff014d4bc4f484ba3f2` (present locally) |
| R2 commit | `eb7d536aa559c09419abed2be7b77972ca59f092` (present locally) |
| KL-old baseline | `6920656aecd3507b6ae2127797e96c2664085f30` (KL-old HEAD, clean, read-only; not an object in KL) |
| Final working-tree status | Only new files under `docs/audit/R2A/` (uncommitted; nothing committed or pushed) |

## Baselines and scope verification

`git diff --name-status 610ad3a… eb7d536…` shows **112 added files,
0 modifications, 0 deletions** — independently verified. The 112
include `docs/research/acceptance/R1-ACCEPTANCE.md` (the sole
acceptance record, created in the same commit) plus 111 R2 work
products. No R1 research, audit, mirror, configuration, or `AGENTS.md`
file was modified by the R2 commit.

## Historical source authority (as applied)

- **Authoritative:** 26 original files in `KL-old/ref/` (25 HTML +
  `examples/ExampleProgram.kl`), per the R1D manifest and R1 acceptance.
- **Derived, not independent evidence:** `docs/reference/` Markdown
  mirror; `docs/recovery/R2/derived/` Markdown and extracted text.
- **Candidates, not admitted:** `docs/recovery/R2/raw/` (26 artifacts).
- **Claims to verify, not evidence:** all 11 R2 reports and the
  hand-assessed classifications in `tools/build_manifests.py`.
- **Modern reconstruction / previous Zig implementation:** not
  consulted, not used. No historical software was executed.

## Network verification authorization and use

Limited verification only (ceiling: 50 requests, ≤2 concurrent,
64 MiB, 45 min). **Actually used: 9 external HTTP requests, sequential**
(8 Wayback CDX queries and 1 playback re-download — counted in
`02` §5), all recorded there with outcomes.
No new recovery campaign was conducted; no newly discovered material
was downloaded or admitted. Where preserved evidence sufficed, it was
used instead of re-fetching. Playback re-download of R2-S001 returned
different bytes (Wayback playback is non-deterministic) — see F012.

## Audit methodology

Deterministic local recomputation first: file/hash/size inventories,
manifest cross-checks, CDX parsing (status-200 + `collapse=digest`
queries as preserved), `difflib` re-computation of all 13
variant comparisons using the R2 `extract_text.py` logic, embedded
`__wm.wombat` capture-timestamp extraction, operator/claim searches
against raw HTML, and module/ambiguity accounting. Substantive
historical claims were checked against **raw** HTML, not derived
Markdown. Reasoning was reserved for authenticity, provenance
confidence, variant interpretation, claim classification, and
admission. Evidence classes used: **Verified** (recomputed / externally
rechecked), **Source-derived** (directly in inspected raw source),
**Inferred**, **Proposed**, **Unresolved**.

## Documents examined

Preparatory: `AGENTS.md`; `docs/research/acceptance/R1-ACCEPTANCE.md`;
`docs/research/01-source-inventory.md`; `docs/research/15-ambiguity-register.md`
(in full); `docs/research/16-research-coverage-matrix.md`;
`docs/audit/R1E/04-final-closure-audit-verdict.md`;
`docs/reference/README.md`, `docs/reference/INDEX.md`.
All 11 R2 reports (`00`–`10`); all 8 R2 manifests
(`SOURCE-MANIFEST`, `RAW-SHA256`, `DERIVED-SHA256`, `RETRIEVAL-LOG`,
`RECOVERY-STATE`, `CAPTURE-INVENTORY`, `DUPLICATE-MAP`,
`URL-INVENTORY`); all 9 preserved CDX discovery files; all 3 R2
utilities (`r2_fetch.py`, `extract_text.py`, `build_manifests.py`);
all 26 raw artifacts (hash/size/embedded-timestamp; substantive
passages inspected in raw HTML for S001, S002, S003, S010–S016,
S020–S024, S026); derived Markdown spot-checked and `--verify`-checked.

## Deliverable inventory

| File | Contents |
|---|---|
| `00-audit-index.md` | This index |
| `01-source-inventory-and-integrity-audit.md` | Recomputed inventory, integrity, commit scope |
| `02-provenance-and-authenticity-audit.md` | Per-candidate provenance, archive metadata, external checks |
| `03-duplicate-and-historical-variant-audit.md` | Duplicates, ExampleProgram, KRE/compiler matrix, chronology, derived fidelity |
| `04-historical-claim-and-ambiguity-audit.md` | Claim verification, AM mapping, newly surfaced uncertainties |
| `05-recovery-coverage-and-methodology-audit.md` | Missing docs, modules, HCLibDoc, ZIPs, negative conclusions, scope, accounting, tooling, follow-up plan |
| `06-supervisor-and-consolidated-findings.md` | SUP-01–06 dispositions; findings R2A-F001–F016 |
| `07-admission-and-remediation-recommendations.md` | Per-candidate admission, remediation, targeted recovery plan |
| `08-audit-verdict.md` | Final verdict and justification |

## Verification limitations (summary)

Pre-R1B corpus integrity cannot be independently established (as in
R1). Wayback playback bytes are non-deterministic, so raw SHA-256
values are response-specific (F012). Non-200 CDX state was not
preserved by R2; R2A checked only selected unfiltered prefixes
externally (9 requests). General web-search operations performed by
the R2 agent are not in `RETRIEVAL-LOG.jsonl` and cannot be
reconstructed. No compiler distribution was obtained or executed.
