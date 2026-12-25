# 03 — Targeted Verification Report (R1D)

All checks were performed after remediation, using temporary
scripts under `/tmp/r1d-remediation/` (outside both
repositories). Baseline: `d7b7a2e`.

## 1. Ambiguity accounting — PASS

Scripted re-enumeration of `15`: 63 register rows, 63 unique
IDs (AM-01…AM-63). Exclusive derivation: RESOLVED tokens 2
(AM-01, AM-30); PARTIALLY RESOLVED tokens 5 (AM-19, AM-24,
AM-31, AM-36, AM-41); AM-54 Merged (Status token
UNDOCUMENTED, disposition Merged); remaining 55 Unresolved.
Totals: 2 + 5 + 55 + 1 = 63 entries; distinct questions 62;
residual openness 55 + 5 = 60. Every AM identifier present
exactly once; AM-54 retained and merged into AM-10; no
question silently resolved or discarded. Evidence
classifications remain separate from resolution dispositions
(`15` header; `00` §3).

## 2. Remediation disposition totals — PASS

Recomputed from `remediation/01` (token counts, excluding
the disposition definitions): 24 REMEDIATED rows (21 R1A +
3 SUP), 2 AUDIT FINDING CORRECTED rows, 0 VERIFIED —
NO CHANGE REQUIRED rows. R1A-F017 now REMEDIATED, matching
the R1B Git diff (`d2a7323..51a8408` changes `06` §7).
Aggregate statements in `remediation/00` §4 and
`remediation/05` agree with the matrix.

## 3. Historical evidence — PASS

- **Switch:** S08 (heading unwritten; Multi-Value/Action
  examples, `default;`, nested, multi-value, stacked) and
  S23 (`default:`, `case 300 .. 399;`) distinguished in
  `04` §3, `04` §7, `09` §5, `14` §3, AM-50. Proposals
  qualified; no canonical default syntax selected; AM-50
  open.
- **AM-41 / NA04:** S26 line 250 `MText.GetSize` and line
  257 `MText.Truncate` confirmed directly; module-command
  vs intrinsic `GetSize` distinction recorded; S07 states
  no unit; S18/S24 byte evidence preserved; no unit
  inferred. `06` §5 asserts no unit for intrinsic `GetSize`
  on text.
- **TBool:** AM-31 remains PARTIALLY RESOLVED; no storage
  width selected.
- **Arithmetic:** `627562 / 107 = 5865` (truncating;
  107 × 5865 = 627555, remainder 7); `5865 − 1716 = 4149`.
  `06` §7 recomputation and `14` §2.4 pointer consistent.
- **S12 count:** 283 `<tr>` = 1 header + 265 data + 17
  separator rows, re-parsed from primary HTML.

## 4. Cross-document consistency — PASS

- Summary tables agree with detail sections (`04` §3 vs
  §7; `16` §4 vs `15` header; `remediation/00` §4 vs
  `01` matrix).
- Cross-references checked: `00` §3 → `15` preamble;
  `14` §2.4 → `06` §7 recomputation; `04` §3 → §7.
- NA01–NA04 traceability intact: NA01 → AM-50, NA02 →
  AM-63, NA03 → AM-05, NA04 → AM-41 (now with S26 lines
  250–257 recorded).
- Stale scans clean: "Body **not documented**", "only
  switch", "verification caveat", "table anomaly",
  "§A accounting", "56 unresolved" — no hits in current
  research/remediation text (historical descriptions of
  original defects in R1D records aside).

## 5. Audit integrity — PASS

`git diff --stat -- docs/audit/` is empty: R1A and R1C
audit directories unchanged. R1B remediation records were
corrected only where R1C findings required it, each
correction logged in `02` of this directory.

## 6. Historical corpus integrity — PASS (R1D baseline)

- KL-old HEAD `6920656aecd3507b6ae2127797e96c2664085f30`,
  clean working tree at commencement.
- Initial manifest generated before remediation;
  final manifest recomputed after remediation;
  `diff` of the two manifests: identical (26 files).
  `historical-corpus-sha256.txt` (in this directory)
  verifies with `sha256sum -c` from `KL-old`.
- Limitation preserved: no pre-R1B baseline exists, so
  corpus integrity before R1B is not claimed.

## 7. Git diff review — PASS

12 existing files modified, all within authorized scope
(research passages affected by the five findings +
dependent R1B accounting statements); 6 new R1D files.
`git diff --check` passes. No implementation files,
dependencies, lockfiles, or build configuration touched.

## 8. Scope compliance — PASS

Documentation only. No grammar, semantics, canonical-syntax
selection, specification, architecture, implementation,
scaffold, dependency, or commit. Historical corpus and
both audit directories untouched. No Zig implementation
consulted.

## 9. Remaining historical uncertainties

60 distinct questions remain with residual openness (see
`15`). These are genuine historical gaps, not R1D defects.
No new substantive historical discrepancy was discovered
during R1D; the only R1C recommendations containing
factual error were none — all five were substantiated
against primary evidence as written.
