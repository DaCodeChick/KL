# 00 — R4 Index and Status

**Phase:** R4 — Owner Reconstruction Decisions and Specification Finalization
**Status:** IN PROGRESS — OWNER DECISIONS PENDING (Decision Group A presented; awaiting owner response)
**Starting revision:** `a5d7fb72c5d868d5afa3854ab1faa6831b8cbcc4` ("Add R3 historical specification"), working tree clean.
**KL-old revision:** `6920656aecd3507b6ae2127797e96c2664085f30`, clean.
**Baseline verification (stage 1):** `verify_catalogue.py` ALL CHECKS PASS; `verify_r3.py` ALL CHECKS PASS; `convert_ref.py --verify` Verify OK (26 sources). Admitted corpus intact: 45 primary documents (S01–S45), 2 contextual sources, 104 representations.
**Preserved baseline:** R3 (`docs/specification/R3/`) is the historical reconciliation baseline and is **not modified** by R4. Corrections are recorded as R4 amendments and effective records.

## 1. Scope

R4 finalizes the reconstruction specification through explicit owner decisions. It is not a recovery or audit phase. Offline only; no recovery, no network, no implementation, no TypeScript, no dependencies.

## 2. Decision workflow

Decision groups are presented in dependency order (A → G). The owner may approve a whole group or modify individual decisions. Only explicit owner authorization creates an authorized decision; recommendations in this phase are recommendations, not approvals. Each group is presented, then R4 stops and awaits the response. Authorization status for every decision is tracked in `manifests/OWNER-DECISIONS.json` (PROPOSED / PENDING until authorized).

## 3. Deliverables

| Document | Status |
|---|---|
| `00-r4-index-and-status.md` | This document |
| `01-targeted-specification-corrections.md` | Complete (stage 1) |
| `02-owner-decision-briefing.md` | Complete (stage 1); Group A presented |
| `03-authorized-owner-decisions.md` | Pending owner responses |
| `04-effective-reconstruction-profile.md` | Pending |
| `05-consolidated-formal-grammar.md` | Pending |
| `06-effective-specification-amendments.md` | Pending |
| `07-ambiguity-and-contradiction-dispositions.md` | Pending |
| `08-historical-example-compatibility.md` | Pending |
| `09-conformance-and-baseline-coverage.md` | Pending |
| `10-r4-verdict-and-r5-handoff.md` | Pending |

Manifests (`manifests/`) and `tools/verify_r4.py` are created as decisions are authorized; `manifests/SUPERVISOR-FINDINGS.json` records stage-1 finding dispositions.

## 4. Relationship to R3

R3's 297 rules, 49 grammar productions, 15 contradictions, 13 owner decisions, 12 conformance requirements, and 60 ambiguity dispositions remain the baseline. R4 corrects the targeted defects in `01`, re-verifies consequential evidence, and produces an *effective* specification that states which rule version governs. Historical uncertainty is never erased by an owner policy choice.
