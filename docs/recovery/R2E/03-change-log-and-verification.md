# R2E — Change Log and Verification

## 1. Every modified existing file

| File | Finding | Before → after |
|---|---|---|
| `docs/recovery/R2/reports/06-ambiguity-impact-assessment.md` | F003 | AM-31 evidence cell: R2-S017/S24 (wrong) → R2-S016 + explicit "S24 contains no `TBool`" statement; classification/totals unchanged |
| `docs/recovery/R2/reports/05-language-compiler-runtime-evidence.md` | F007 | `HaxialCompiler_a15`–`a22-MSWin.zip` → `HaxialCompiler_a{15–22}_MSWin.zip` (range notation) |
| `docs/recovery/R2/reports/07-missing-documentation-and-hclibdoc.md` | F007 | Same notation correction |
| `docs/recovery/R2/manifests/SOURCE-MANIFEST.json` | F007 | Two `known_limitations` note fields corrected to range notation |
| `docs/recovery/R2/manifests/DUPLICATE-MAP.json` | F006/F007 | Notation corrections + S003/S017/S024 notes completed with capture-correction / CDX-digest sentences |
| `docs/recovery/R2/tools/build_manifests.py` | F006/F007 | AM-02 for gensyntax; capture-correction note generation; S017 CDX sentence; S016/S020 note wording; range notation in three ASSESS notes |
| `docs/recovery/R2C/manifests/DISTRIBUTION-INVENTORY.json` | F001 | Per-file `search_channels` made phase-accurate; `r2e_follow_up` added for all 13; correction note added |
| `docs/recovery/R2C/reports/01-distribution-discovery-and-recovery.md` | F001 | Softpile/FileForum method corrected to R2C external-query-only; R2E retrospective correction note |
| `docs/recovery/R2C/reports/09-f014-coverage-and-recovery-accounting.md` | F001/F005 | Distribution-mirrors overstatement annotated; "48 HTTP attempts / 16%" qualified as record-count estimate |
| `docs/recovery/R2C/reports/11-recovery-verdict-and-pending-targets.md` | F004/F005 | "material only" → most-promising-avenues wording; "16% of the HTTP ceiling" qualified |
| `docs/recovery/R2C/reports/05-documentation-and-hclibdoc-recovery.md` | F004 | "only via" → most-promising-avenues wording |
| `docs/recovery/R2C/manifests/TARGET-INVENTORY.json` | F004 | T06/T07 `remaining_leads` qualified |
| `docs/recovery/R2C/manifests/RECOVERY-STATE.json` | F005 | `http_attempts_note` added (single-line change) |
| `docs/recovery/R2C/manifests/SOURCE-MANIFEST.json` | F008 | `claim_relative_evidence_scope` added to R2C-S001 |
| `docs/recovery/R2C/reports/02-candidate-catalogue-and-provenance.md` | F008 | Claim-relative evidentiary scope note added |

No other existing file was modified. In particular, unchanged:
AGENTS.md, KL-old, original artifacts, `docs/reference/`, R1,
R2A/R2B.1/R2D audit records, all raw/derived historical
representations, discovery records, both retrieval logs, integrity
manifests, and existing verification utilities.

## 2. Manifest regeneration test (F006)

Method: copied `docs/recovery/R2` into an isolated fixture inside
`docs/recovery/R2E/work/` (with a read-only symlink to
`docs/reference/` for `LINK-MAP.json`), ran the corrected
`build_manifests.py` there, and compared against the committed
manifests. Fixture removed after testing.

Results:

- `SOURCE-MANIFEST.json`: **zero candidate-field differences**
  (only top-level `generated_utc` differs — execution-specific).
- `URL-INVENTORY.json`, `RAW-SHA256.txt`, `DERIVED-SHA256.txt`:
  byte-identical.
- `DUPLICATE-MAP.json`: only the six pre-existing abbreviated
  note variants; the three F006-relevant notes (S003/S017/S024)
  now regenerate fully and were applied to the committed file.
- `CAPTURE-INVENTORY.json`: captures semantically identical;
  only the hand-written explanatory `note` differs.
- `RECOVERY-STATE.json`: generator rewrites it from budget state
  (execution-specific `last_updated_utc`); not regenerated in
  place.

Claim: semantic equivalence with `generated_utc` as the sole
nondeterministic field — not byte-identical reproducibility of
the whole manifest set.

## 3. Final verification

- `tools/verify_r2e.py`: **ALL CHECKS PASS (41 checks)** —
  hash manifests (26/26, 54/54, 1/1, 1/1), 10 distinct exact
  searches, combined 13-file coverage, AM-31 correction, impact
  totals recomputed 12/3/5/40, inventory/wording/accounting/
  classification/generator checks, retrieval-log immutability,
  KL-old clean, no new candidates.
- Original mirror `--verify`: 26 up-to-date. R2 mirror
  `--verify`: 24 up-to-date.
- Prior utilities: `verify_r2b1.py` — all substantive checks
  pass; only its "modifications confined to R2C" scope check
  fails, as expected from authorized R2E modifications.
  `verify_r2c.py` and `verify_r2d.py`: ALL CHECKS PASS.
- Historical regression: no ambiguity resolved, no canonical
  syntax selected, both 60-row matrices untouched except the
  AM-31 evidence cell; `=#`/`#=`, `Info InitCommand` vs
  `SetInitCmd`, command-only implicit return, and all other
  preserved distinctions verified unchanged.
- `git diff --check`: clean. Final status: only the 15 files
  above modified plus new `docs/recovery/R2E/`.

## 4. Recovery accounting

16 external tool invocations (10 exact searches, 1 site-specific
search, 5 fetch attempts); ceiling 60. Metered HTTP attempts,
redirects, transferred bytes and duration: **unmeasured** (null)
— providers concealed them. Stored artifact bytes: 0. Retries: 0.
No distribution located or recovered; no new candidate; no
software executed; no previous implementation consulted.

## 5. Limitations

- R2E search evidence is preserved as structured results
  (titles/URLs/snippets) in `SEARCH-EVIDENCE.json`; complete
  third-party result pages were not redistributed.
- Macintosh Repository direct catalogue search was not achieved
  (see `01` §3); its assessment rests on external indexing.
- R2E self-verification is not independent closure.
