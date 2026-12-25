# 00 — R1B Remediation Summary: Historical Research Remediation

## 1. Scope and authority

Phase R1B remediates the Phase R1 research documentation
(`docs/research/00`–`16`) using the accepted R1A audit baseline
(commit `d2a7323d27e5cd4e0fd918823be9947fa66c1963`) and the original
historical corpus `~/Documents/GitHub/KL-old/ref/`. Authority hierarchy:
primary historical documentation > historical examples > directly
supported conclusions > Phase R1 research > R1A audit findings. The
audit is not a primary historical source; where an audit
recommendation conflicted with primary evidence, primary evidence was
preserved and the discrepancy recorded (see `01`, especially
R1B-SUP-01 and R1B-SUP-02).

Not authorized and not done: Phase R1C, Phase R2, specification,
architecture, grammar, semantics decisions, canonical-syntax
selection, implementation, dependency changes, commits. The
historical corpus and the committed R1A audit documents were not
modified (verified by SHA-256 comparison and `git diff`).

## 2. Sources consulted

- All nine committed R1A audit documents, read in full.
- The 26-file historical corpus, re-examined for every finding:
  S24 (`Mul[Add[6,3],2]` three forms), S08 (Multi-Value/Action Switch),
  S23 (`default:`), S10 (47 links, parsed), S13/S15/S16 (TOCItem
  counts), S12 (265-row character-name table; `MText.Set`), S25
  (TBool cells; 32-bit overflow checking; full/shortcut pairs), S18
  (mixed generations; `Load`/`Store` parameter types; `UIntToPtr`
  default), S06 (`inc`), S20 (command-local-only subsets), S21
  (target list precedes banner), S14 (unit definitions), S26
  (five `cmd` blocks, lines 6–135; 4149 recomputation), S07/S17
  (left-to-right; pointer symbols), S17 (`#1`/`#2` labels).
- The five additional independent review findings in the R1B
  authorization (§5), recorded as R1B-SUP-01…05.

## 3. Summary of modifications

16 of the 17 research documents were modified in place
(`11-error-management.md` required no change — the audit found no
defect there). The largest corrections:

- **F001 (MAJOR):** unsupported "lowercase is later (S26, dated
  example)" inference deleted (`04` §2, `15` §H.2); no chronology is
  established anywhere in the research.
- **F002 (MAJOR):** S08's Multi-Value/Action Switch syntax recorded
  as switch evidence in `09` §5, `04` §7, and `14` §3 (including the
  `default;` vs `default:` discrepancy); AM-50 extended.
- **Counts recomputed from primary HTML:** MArray 51, MURL 38, MText
  45 command entries; S10: 16 to-be-added, 24 of 47 present; S12
  character-name listing 265 data rows.
- **TBool (F005):** table cells are size 1 / min 0 / max 1; the
  "10" was a plain-text extraction concatenation. AM-31 restated.
- **`MText.Set` (F007):** documented in S12, not contents-list only;
  `12` §2 and `14` §2.1 corrected.
- **AM-30 (SUP-01):** the three S24 forms are equivalent (18); the
  C++ parentheses preserve KL order. AM-30 resolved.
- **Register accounting (SUP-02):** 63 entries in exclusive
  dispositions — 2 fully resolved, 5 partially resolved, 55
  unresolved, 1 merged (AM-54 into AM-10); 62 distinct questions,
  60 with residual openness. See `02`.
- **Evidence classes (SUP-05):** no new class introduced; partial
  evidence is labelled at sub-claim level (`00` §3 rule).

Full per-document detail: `04-research-change-log.md`. Per-finding
dispositions: `01-finding-disposition-matrix.md`.

## 4. Aggregate finding dispositions

| Group | Count | Dispositions |
|---|---|---|
| R1A MAJOR (F001, F002) | 2 | REMEDIATED |
| R1A MINOR (F003–F013, F019, F020) | 13 | REMEDIATED |
| R1A INFORMATIONAL (F014–F018, F021) | 6 | REMEDIATED (6) — F017 relabelled by R1C-F003/R1D (see `R1D/02`) |
| Additional independent review (R1B-SUP-01…05) | 5 | REMEDIATED (3), AUDIT FINDING CORRECTED (2 — audit's own inconsistent statements; research corrected, audit preserved) |
| **Total** | **26** | **24 REMEDIATED, 0 VERIFIED — NO CHANGE REQUIRED, 2 AUDIT FINDING CORRECTED** |

## 5. Remaining limitations

- 60 distinct historical questions remain with residual openness
  (see `02`). The corpus's own gaps (Function Implementations,
  Configurations, 21 absent module pages, 588 HCLibDoc detail pages,
  one lost image) are unchanged by remediation and are not research
  defects.
- No canonical syntax generation, no switch semantics, and no
  conversion rules were selected — by design.
- R1B dispositions were verified against primary evidence by the
  remediator; independent re-verification by a closure audit is
  still required before any Phase R1 acceptance decision.

## 6. Readiness assessment for R1C

**Ready for independent closure audit** (verdict in `05`):
every R1A finding and every additional review finding has a recorded
disposition with primary evidence; all counts recomputed from the
corpus; cross-references re-verified; the corpus and audit are
unchanged. This readiness statement is not Phase R1 acceptance.
