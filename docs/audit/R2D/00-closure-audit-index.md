# 00 — R2D Independent Closure Audit: Index

## Audit purpose

Independent final closure audit of Phase R2 for the Haxial KL
historical language reconstruction project. R2D determines whether
the complete sequence R2 (recovery) → R2A (independent audit) →
R2B (remediation) → R2B.1 (residual remediation) → R2C (additional
targeted recovery) is sufficiently closed, historically faithful,
and provenance-sound for a separate formal R2 acceptance and corpus
admission gate. R2D is an audit only: it modifies no recovery,
research, or audit record, admits no candidate, allocates no
permanent source identifier, and resolves no ambiguity.

**Final verdict: CONDITIONAL PASS — ADDITIONAL TARGETED RECOVERY
REQUIRED.** One material recovery-coverage gap remains (R2D-F001 /
F014 partially closed): ten of thirteen exact distribution filenames
lack individually logged exact searches. The corpus is otherwise
integrity-sound and 14 of 16 original R2A findings are independently
closed. See `09`.

## Starting revision and baselines

| Item | Value |
|---|---|
| Starting Git revision (KL HEAD) | `3d53a4a552a643ab255ece19108a6d2f7ecab82c` (R2C) |
| Initial working tree | Clean (`git status`: `## main...origin/main`, no modifications) |
| Accepted R1 baseline | `610ad3ac17cd1ef713912ff014d4bc4f484ba3f2` — present |
| Original R2 recovery | `eb7d536aa559c09419abed2be7b77972ca59f092` — present |
| Independent R2A audit | `0c91031c5f5f975f2beb2b7f0098c841dd25796d` — present |
| R2B remediation | `028133ed44633785da11d0a8b422cb0cde2350ba` — present |
| R2B.1 residual remediation | `999cdad0d7e6c4e9bab74f1ba5a95b40e0a8b5c4` — present |
| R2C additional recovery | `3d53a4a552a643ab255ece19108a6d2f7ecab82c` — present (starting HEAD) |
| Historical KL-old baseline | `6920656aecd3507b6ae2127797e96c2664085f30` — present, clean, read-only throughout |
| Project-owner modifications at start | None (clean worktree) |

Commit inventories were verified directly (`git diff --name-only`
between successive baselines): R2A added 9 audit files only;
R2B touched 53 files (reports/manifests/derived metadata, no raw,
discovery, retrieval-log, or R2A files); R2B.1 touched 28 files
(R2 reports/manifests, R2B records, `build_manifests.py`, new
R2B.1 set); R2C added 34 files, all under `docs/recovery/R2C/`.
R2 raw artifacts, discovery records, `RETRIEVAL-LOG.jsonl`, and
`RAW-SHA256.txt` are unchanged from `eb7d536` to HEAD. The only
`docs/research/` change since the R1 baseline is the added
`docs/research/acceptance/R1-ACCEPTANCE.md` (in the R2 commit);
`docs/reference/` is unchanged.

## Scope and methodology

Required reading was performed: accepted R1 research
(`R1-ACCEPTANCE`, `01`, `12`, `13`, `15`, `16`), all nine R2A
documents, all eleven R2 recovery reports, all eight R2B and five
R2B.1 remediation documents, and all twelve R2C reports, plus the
machine-readable manifests, discovery records, retrieval logs, raw
artifacts, and derived representations cited in each audit section.

Method: (1) initial integrity verification before substantive
auditing; (2) independent recomputation with
`tools/verify_r2d.py` (hash manifests, finding headings, capture
associations, shared digests from preserved CDX, variant diffs via
the existing `extract_text.py` on isolated R2D temp files, retrieval
accounting, ambiguity register/matrices, module and HCLibDoc
inventories, R2C log accounting) — prior verification scripts were
run only as supporting evidence and their advertised checks were
inspected; (3) raw-HTML spot verification of every substantive
historical claim; (4) three limited external fetches for R2C-S001
provenance/terms only (see `external-verification-log.jsonl`);
(5) finding-by-finding closure assessment against the original
R2A audit, not against remediation self-assessments.

## Evidence hierarchy

1. Original historical artifacts (`KL-old/ref/`) and recovered raw
   candidate artifacts — authoritative for their actual contents.
2. Preserved CDX discovery records and retrieval logs — authoritative
   for recorded operations.
3. Accepted R1 ambiguity register (`docs/research/15`) — authoritative
   for AM identities, questions, dispositions.
4. Original R2A audit `06` — authoritative for finding identities,
   titles, severities, defects, remediation requirements.
5. Derived representations, manifests, and reports — convenience
   artifacts requiring verification against (1)–(4).
6. Completion reports, remediation verdicts, and prior summaries —
   claims requiring verification, never substitutes for evidence.

## Initial integrity results

All passed before substantive auditing (re-run at completion; see
`01`): original 26/26, original mirror `--verify` 26, R2 raw 26/26,
R2 derived 54/54, R2 mirror `--verify` 24, 46 immutable inputs,
R2C raw 1/1 and derived 1/1, quarantine empty, R2A unchanged from
its baseline, KL-old clean. Existing `verify_r2b1.py` and
`verify_r2c.py` both reported ALL CHECKS PASS at the starting
revision (the R2C scope check is phase-local and will, by design,
flag R2D files once they exist; that is not a defect).

## Deliverable inventory

| File | Contents |
|---|---|
| `00-closure-audit-index.md` | This index |
| `01-integrity-and-remediation-chain-audit.md` | Integrity, commit scope, verification-utility assessment, regressions |
| `02-r2a-finding-closure-matrix.md` | All 16 R2A findings + 8 R2B.1 supervisor findings |
| `03-provenance-duplicate-and-variant-closure-audit.md` | Captures, duplicates, 12 variants, 13 shared digests, playback |
| `04-historical-claim-and-ambiguity-closure-audit.md` | Historical regressions, R2/R2C ambiguity audits, OBS-01/02 |
| `05-r2c-recovery-coverage-and-f014-audit.md` | F014 six-category assessment, SUP-01/04/05 |
| `06-r2c-provenance-licensing-and-retention-audit.md` | R2C-S001, claim-relative classification, SUP-02/03, safety |
| `07-candidate-admission-recommendations.md` | 27 individual recommendations + admission architecture |
| `08-consolidated-findings-and-acceptance-blockers.md` | R2D findings, blockers, owner decisions |
| `09-final-closure-audit-verdict.md` | Final verdict and next phase |
| `tools/verify_r2d.py` | Independent deterministic verification |
| `external-verification-log.jsonl` | 3 external fetch invocations + accounting limitations |

## Executive audit summary

- **Integrity: sound.** No raw artifact, discovery record,
  retrieval log, or prior audit record was altered by any
  remediation phase. Hashes and mirrors verify throughout.
- **R2A closure: 14 CLOSED, 2 PARTIALLY CLOSED** (F007 — one
  wrong AM-31 evidence citation remains; F014 — recovery scope
  incompletely evidenced in R2C). No finding is OPEN or BLOCKED
  in the sense of unattempted work, but F014 is not closed.
- **R2B.1 supervisor findings: 8/8 CLOSED.**
- **Provenance/duplicates/variants: verified independently** —
  S003/S024 embedded captures, shared ExampleProgram capture,
  12 substantive variants, 13 shared digests, playback
  qualification all correct.
- **Ambiguity: register counts and both 60-row matrices verified;**
  R2 totals 12/3/5/40 and R2C 60× NO NEW EVIDENCE recomputed.
  One R2 evidence cell (AM-31) cites the wrong candidate.
- **F014: PARTIALLY CLOSED.** Meaningful investigation occurred,
  but ten exact distribution filenames lack individual log
  evidence and the distribution inventory overclaims per-file
  exact searches. A narrow, bounded re-search closes this; a
  broad sweep is not required.
- **R2C-S001: provenance MODERATE, body verified, no KL evidence.**
  Full archive HTML is committed despite redistribution being
  unestablished — owner disposition required.
- **Admission readiness:** 20 RECOMMENDED PRIMARY, 5
  RETENTION/DUPLICATE, 2 SECONDARY CONTEXT ONLY (totals in `07`).
  No candidate is admitted by R2D.
