# R2F — Integrity, Reproducibility and Regression Verification

## 1. Historical integrity

| Evidence set | Result |
|---|---|
| Original corpus / mirror | `--verify` OK, 26 sources |
| R2 raw / derived | 26/26, 54/54 hash-verified |
| R2 Markdown mirror | `--verify` OK, 24 sources |
| R2B immutable inputs | 46, via `verify_r2b1.py` ALL PASS |
| R2C raw / derived | 1/1, 1/1; quarantine empty |
| Retrieval logs | R2 unchanged since `eb7d536`; R2C unchanged since `3d53a4a` |
| Audits / R1 / reference / AGENTS.md | Untouched by R2E (Git diff vs `91c5e06`) |
| KL-old | `6920656a…`, clean |

`verify_r2e.py`, `verify_r2c.py`, `verify_r2d.py` all pass at
the R2E commit; their assertions were inspected and the material
checks independently recomputed (not merely re-run).

## 2. R2E commit-scope verification

Exactly 25 files: 15 modified existing files, each mapped to an
authorized R2D finding (see R2E `03`, spot-checked against the
diff), plus 10 new files under `docs/recovery/R2E/`. No raw,
derived, discovery, integrity-manifest, or audit file was
modified.

## 3. AM-31 evidence verification (F003)

- S25 (`Variables.html`) and R2-S016 (raw + derived) contain
  the `TBool` table/prose statements.
- S24 (`Variable_Attribute Types.html`) and R2-S017 contain
  **zero** `TBool` occurrences (raw and derived).
- Corrected row cites R2-S016, states S24 has no `TBool`
  statements, and preserves the question, PARTIALLY RESOLVED
  disposition, and NO NEW EVIDENCE classification.
- R2 matrix recomputed: 60 rows, 12/3/5/40, 0 other.
  R2C matrix: 60 rows, all NO NEW EVIDENCE.
  Register: 63 rows, unchanged since R2D (2 resolved /
  5 partially resolved / 55 unresolved / 1 merged per R2D;
  62 questions, 60 with residual openness — carried forward).

## 4. Isolated manifest regeneration (F006)

Fixture built inside `docs/audit/R2F/` from the R2E-commit
`docs/recovery/R2` (read-only `docs/reference` symlink), generator
executed there only, fixture removed afterwards. Independent
comparison:

- `SOURCE-MANIFEST.json`: **zero candidate-field differences**
  (only `generated_utc` differs).
- `URL-INVENTORY.json`, `RAW-SHA256.txt`, `DERIVED-SHA256.txt`:
  byte-identical.
- `CAPTURE-INVENTORY.json`: captures semantically identical;
  only the hand-written explanatory note differs.
- `DUPLICATE-MAP.json`: `same_digest_note` identical; remaining
  differences are four stylistic abbreviations of identical
  content (S016/S018/S019/S020); the F006 enrichments
  (S003/S017/S024 notes) regenerate fully.
- Regenerated output contains all four required enrichments
  (S018 AM-02; S003/S024 capture-correction notes; S017 CDX
  sentence).

Conclusion: semantic equivalence established; byte-identical
regeneration is not claimed (and not required). **F006 CLOSED.**

## 5. Targeted historical regression checks

No ambiguity was resolved; no canonical syntax selected; both
60-row matrices intact apart from the AM-31 evidence cell.
The R2E diff touches no file carrying the preserved
distinctions (`Info InitCommand` vs `SetInitCmd`, `=#`/`#=`,
command-only implicit return, Function Return requirement,
capture vs publication chronology, variant/duplicate
classifications, capture-specific associations). Admission
recommendations carried forward unchanged: 20 RECOMMENDED
PRIMARY EVIDENCE, 5 RETENTION/DUPLICATE, 2 SECONDARY CONTEXT
ONLY, 0 CONDITIONAL PRIMARY, 0 DEFER, 0 REJECT (27 total).

## 6. Filename notation (F007)

`HaxialCompiler_a{15–22}_MSWin.zip` (range notation, explicitly
marked) in R2 reports 05/07, both manifests, and the generator;
0-series hyphen spelling preserved. Verified against the raw
listings. Prior audit quotations of the old shorthand were not
rewritten (correctly).

## 7. Claim-relative evidence (F008)

R2C `SOURCE-MANIFEST.json` and report 02 now distinguish
firsthand-asserted KDX design claims, secondhand user reports,
Wine-compatibility context, claimed vs authenticated authorship,
and absence of KL/KRE/compiler evidence. SECONDARY CONTEXT
ONLY, MODERATE, and the licensing classification are unchanged.

## 8. Retention condition (F002)

R2C-S001 raw and derived files are byte-identical to the R2C
commit; licensing classification unchanged; no deletion,
relocation, duplication, history rewrite, reclassification, or
admission occurred. **DEFERRED — OWNER RETENTION DECISION
REQUIRED**, preserved as an admission-specific owner condition.

## 9. Verification limitations

- Provider responses from R2E searches were not independently
  reproduced (offline phase; see `02` §5).
- Manifest regeneration equivalence is semantic, not
  byte-identical, for `generated_utc` and two explanatory
  notes.
- No historical software was executed, no previous
  implementation consulted, and no external access occurred
  during R2F.
