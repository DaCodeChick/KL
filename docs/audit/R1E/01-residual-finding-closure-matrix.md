# 01 — Residual Finding Closure Matrix (Phase R1E)

Dispositions: **CLOSED** — correction independently verified
against primary evidence and present in all affected passages;
**CLOSED — AUDIT CORRECTION VERIFIED** — the defect lay in
remediation/audit accounting and the superseding correction was
independently verified, with the original record preserved;
**PARTIALLY CLOSED / OPEN / REGRESSION / UNVERIFIABLE** as defined
in R1C `02`. A remediator's claim was never accepted as evidence.

Summary: **5 of 5 R1C findings CLOSED; 6 of 6 previously partially
closed inputs closed** (5 CLOSED, 1 CLOSED — AUDIT CORRECTION
VERIFIED). No finding remains partially closed, open, or in
regression.

---

## R1C-F001 — Residual switch summary-table omission

- **Original severity:** MINOR. **Related:** R1A-F002, R1B-SUP-06.
- **Original defect:** `04` §3 Switch row stated the S08 body was
  "not documented" and presented S23 as the switch-syntax source,
  omitting the S08 Multi-Value/Action Switch examples recorded in
  `04` §7, `09` §5, `14` §3, and AM-50.
- **Required correction:** Summarise both sources in §3, qualify
  proposal/pattern status, keep semantics open (AM-50), cross-
  reference §7.
- **R1D corrective action:** `04` §3 Switch row rewritten
  (R1D `02`).
- **Primary evidence examined:** Original S08 HTML — `Switch`
  heading followed by `**** MORE INFO TO BE WRITTEN ****`; Multi-Value
  Switch ("This proposed feature…") with nested `switch a;` /
  `switch b;`, `switch a, b; case 1, 60;`, stacked `case` lines and
  `default;` (no colon); Action Switch selecting `action` via
  if/elif/else then `switch action;`. Original S23 HTML — unfinished
  page (`TO DO: IMPROVE THIS PAGE`), `switch sourceVar;`,
  `case 300 .. 399;`, `default:` (colon), `eswitch;`.
- **Current passages examined:** `04` §3 Switch row, `04` §7,
  `09` §5, `14` §3, `15` AM-50.
- **Independent verification:** The §3 row now states the S08
  heading is unwritten, records nested/multi-value/stacked examples
  and `default;` (no colon) as proposal/pattern syntax, records
  S23's `default:` and `case 300 .. 399;`, states semantics open
  (AM-50), and cross-references §7. It agrees with §7, `09` §5,
  `14` §3, and AM-50. Neither `default;` nor `default:` is selected
  as canonical; stacked-case fall-through/grouping, `default`
  requirement, expression values, and case exclusivity remain open
  in AM-50. Stale scan: no "Body **not documented**" or "only
  switch" claim remains in current research.
- **Final disposition:** **CLOSED**.
- **Remaining limitations:** Switch execution semantics remain
  UNDOCUMENTED (AM-50) — a genuine historical gap, not a defect.

## R1C-F002 — Non-exclusive ambiguity-register accounting

- **Original severity:** MINOR. **Related:** R1A-F012, R1B-SUP-02,
  R1B-SUP-07.
- **Original defect:** "Unresolved: 56" included the merged AM-54,
  contradicting the mutually exclusive disposition definition;
  `15`'s header also claimed the Status column used only evidence
  classes.
- **Required correction:** Exclusive accounting (2 / 5 / 55 / 1
  merged = 63; 62 distinct; 60 with residual openness) in `15`,
  `16` §4, and all six R1B remediation records; AM-54's evidence
  class distinguished from its Merged disposition.
- **R1D corrective action:** Exclusive accounting adopted in `15`
  header and AM-54 row, `16` §4, and `remediation/00`–`04`
  (R1D `02`).
- **Primary evidence examined:** The 63 Status rows of `15`
  themselves, re-enumerated independently by script (see `02` §9);
  S19 merge basis via AM-10/AM-54 text.
- **Current passages examined:** `15` header and §H.4; `16` §4;
  all six R1B remediation records.
- **Independent verification:** Recomputed from the actual rows:
  63 entries, AM-01…AM-63 each exactly once; RESOLVED 2 (AM-01,
  AM-30); PARTIALLY RESOLVED 5 (AM-19, AM-24, AM-31, AM-36, AM-41);
  remaining 55 exclusive unresolved plus AM-54 merged. Derived
  totals 62 distinct questions and 60 with residual openness
  (55 + 5) are mutually consistent. AM-54 is retained, traceable
  to AM-10, carries evidence class UNDOCUMENTED and disposition
  Merged. `15`'s header now states the evidence-class/disposition
  distinction and that counts derive from Status tokens plus the
  single merge rule; §H.4 is consistent with the exclusive form.
  No "56 unresolved" current claim remains (residual "58–59"
  mentions are historical descriptions of the superseded audit
  inconsistency, in `remediation/01` and `02`). No new evidence
  class was introduced; partially resolved entries remain in
  residual openness.
- **Final disposition:** **CLOSED**.
- **Remaining limitations:** None accounting-related. The 60
  distinct questions with residual openness are genuine historical
  gaps.

## R1C-F003 — Incorrect R1A-F017 disposition and stale arithmetic cross-reference

- **Original severity:** MINOR. **Related:** R1A-F017.
- **Original defect:** R1A-F017 was labelled
  VERIFIED — NO CHANGE REQUIRED although R1B changed `06` §7, and
  `14` §2.4 pointed to a "verification caveat" that no longer
  existed.
- **Required correction:** Relabel F017 as REMEDIATED; correct
  dependent totals (R1A 21 REMEDIATED / 0 no-change; aggregate
  24 / 0 / 2); point `14` §2.4 to the `06` §7 recomputation.
- **R1D corrective action:** `remediation/01` F017 row, `00` §4,
  `05` basis, and `14` §2.4 corrected (R1D `02`).
- **Primary evidence examined:** The R1B Git diff
  `d2a7323…` → `51a8408…` for `06-expressions-and-operators.md`,
  which replaces the INFERRED-verification note in §7 with the
  recomputation; original S26 `TestSomeArithmetic`
  (`a=6275*100`, `b=62`, `x=51`, `y=28`, claimed answer 4149,
  "divide and multiply are NOT given higher precedence"); original
  S25 truncating-division statement ("the fractional part of the
  answer is simply lost").
- **Current passages examined:** `remediation/01` (all 26 rows),
  `remediation/00` §4, `remediation/05`, `06` §7, `14` §2.4.
- **Independent verification:** The R1B diff confirms `06` §7 was
  changed, so REMEDIATED is correct. Recomputed independently:
  `6275 × 100 + 62 = 627562`; `627562 // 107 = 5865` (remainder 7
  discarded; `107 × 5865 = 627555`); `5865 − 52 × 33 = 5865 − 1716
  = 4149`. Denominator `51 + 28 × (6/3) = 107` follows the prefix
  form `Add[x, Mul[y, Div[6,3]]]`. Disposition totals recomputed
  from the 26 matrix rows: R1A 21 REMEDIATED / 0
  VERIFIED — NO CHANGE REQUIRED; aggregate 24 REMEDIATED /
  0 VERIFIED — NO CHANGE REQUIRED / 2 AUDIT FINDING CORRECTED —
  agreeing with `remediation/00` §4 and `05`. `14` §2.4 now points
  to "`06` §7 for the independently recomputed verification (4149)";
  no obsolete caveat remains in the passage. The original
  mislabelling remains traceable via the provenance note in the
  corrected `remediation/01` F017 row.
- **Final disposition:** **CLOSED**.
- **Remaining limitations:** None. The example was recomputed, not
  executed; that limitation is inherent to the historical corpus
  and is preserved.

## R1C-F005 — Incomplete NA04 evidence traceability in AM-41

- **Original severity:** MINOR. **Related:** R1A-NA04.
- **Original defect:** AM-41 listed S26 among its sources but did
  not record the S26 `MText.GetSize` → `MText.Truncate` offset
  usage, nor S07's silence on the unit.
- **Required correction:** Record the S26 module-command evidence
  (lines 250–257) in AM-41, distinguishing it from the intrinsic
  `GetSize`; mirror in `14` §2.6; keep AM-41 partially resolved.
- **R1D corrective action:** AM-41 extended; `14` §2.6 now records
  the preceding `MText.GetSize` line (R1D `02`).
- **Primary evidence examined:** Original S26 lines 245–260 (see
  precise data flow below); S07 `GetSize[a]` entry (no unit stated);
  S18 `GetTargetSize[p]` (bytes, "Same as `GetSize[TargetOf[p]]`");
  S24 storage-method text sizes (bytes, "NOT the number of
  characters").
- **Current passages examined:** `15` AM-41; `14` §2.6; `06` §5
  (Size/emptiness).
- **Independent verification:** S26 line 250 is
  `MText.GetSize urlText, lastSlashOffset;` inside the `repeat`
  loop; line 251 appends `'/'`; line 257 is
  `MText.Truncate urlText, lastSlashOffset;` under
  `if pathItemType != MURL.TPathItemType.kFolder;`. The stored
  offset is overwritten on each iteration, so the value used by
  `Truncate` is the size recorded before the final `'/'` — the
  passages' "recorded value … used as the offset" shorthand is
  accurate for that final value, and neither passage asserts a unit
  or an equivalence. AM-41 now distinguishes the intrinsic
  `GetSize`, the module commands `MText.GetSize`/`MText.Truncate`,
  pointer `GetTargetSize`, and storage-method size expressions;
  records S07's silence, S18 and S24 byte evidence, and the S26
  module-command evidence; infers no byte/character/code-unit
  interpretation. `06` §5 asserts no unit for intrinsic `GetSize`
  on text. AM-41 remains PARTIALLY RESOLVED. NA01 → AM-50,
  NA02 → AM-63, and NA03 → AM-05 were reconfirmed intact.
- **Final disposition:** **CLOSED**.
- **Remaining limitations:** Whether intrinsic `GetSize` on text
  is bytes or characters remains genuinely UNDOCUMENTED/AMBIGUOUS
  (AM-41 residual) — by design.

## R1C-F004 — Informational corrections

- **Original severity:** INFORMATIONAL. **Related:** R1B-SUP-05
  (closed in substance).
- **Original defects:** (A) `00` §3 pointed to a "`15` §A
  accounting note"; (B) `03` §5.4 omitted the 17 separator rows
  from the S12 row accounting; (C) `16` §1 S25 row used the
  obsolete term "`TBool` table anomaly".

### Correction A — Register cross-reference

- **Verification:** `00` §3 now reads "See the accounting statement
  at the head of `15` (preamble, before §A)". The accounting
  statement is indeed the preamble (lines 3–21) preceding
  `## A. Corpus / provenance`. **Closed.**

### Correction B — Character-name listing row accounting

- **Verification:** The original S12 HTML was parsed independently
  (HTML parser, table boundaries respected): the Character Name
  Listing is the fourth table, with 283 `<tr>` — 266 three-cell
  rows (1 header + 265 data) and 17 single-cell separator rows
  (`class="Separator"`). `03` §5.4 now states exactly
  "1 header row + 265 data rows + 17 separator rows = 283 HTML
  table rows in total". **Closed.**

### Correction C — TBool terminology

- **Verification:** Original S25 HTML parsed directly: table row
  `TBool | bool | 1 | 0 | 1` in separate cells, with prose stating
  the size is "not precisely defined" and `TBool8` is the precise
  form. `16` §1 S25 row now reads "`TBool` table-vs-prose tension
  (AM-31)". AM-31 remains PARTIALLY RESOLVED; no effective Boolean
  storage width is selected. **Closed.**

- **Final disposition (all three corrections):** **CLOSED**.
- **Remaining limitations:** None.

---

## Traceability: previously partially closed inputs

| Input | R1C residual | R1E disposition | Basis |
|---|---|---|---|
| R1A-F002 (MAJOR, S23-only switch) | R1C-F001 | **CLOSED** | `04` §3 now summarises both S08 and S23; detail sections already correct; AM-50 open |
| R1A-F012 (register inconsistencies / AM-54) | R1C-F002 | **CLOSED** | Exclusive accounting recomputed independently; AM-54 retained and merged |
| R1A-F017 (4149 not recomputed / disposition) | R1C-F003 | **CLOSED** | R1B diff confirms `06` §7 change; recomputation verified; totals recomputed |
| R1B-SUP-02 (ambiguity counts inconsistent) | R1C-F002 | **CLOSED — AUDIT CORRECTION VERIFIED** | Audit's inconsistent counts superseded by exclusive accounting in `remediation/01` SUP-02 row and `02`; committed R1A audit preserved unchanged |
| R1B-SUP-06 (residual switch summary omission) | R1C-F001 | **CLOSED** | Same correction as R1A-F002 residual; verified against S08/S23 HTML |
| R1B-SUP-07 (merged-ambiguity disposition accounting) | R1C-F002 | **CLOSED** | Exclusive 2 / 5 / 55 / 1 form now present in `15`, `16`, and all six remediation records; merge rule stated explicitly |

The other 22 previously closed R1C inputs were not re-audited;
the R1D diff was inspected for regressions affecting them (see
`02` §12) and none were found.
