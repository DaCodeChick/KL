# 01 — Residual Finding Disposition Matrix (R1D)

Dispositions: REMEDIATED (all required corrections applied and
verified), VERIFIED — NO CHANGE REQUIRED, PARTIALLY REMEDIATED,
DEFERRED WITH JUSTIFICATION, BLOCKED. All five findings are
REMEDIATED. Self-verification here is not independent closure
verification (that is Phase R1E's role).

## R1C-F001 — Residual switch summary-table omission

- **Severity:** MINOR. **Related:** R1A-F002, R1B-SUP-06.
- **Original affected passage:** `04-syntax-and-grammar.md`
  §3, Switch row (line 85 at R1B revision).
- **Primary evidence examined:** S08 Switch heading
  (`**** MORE INFO TO BE WRITTEN ****`), Multi-Value Switch
  (nested `switch a; switch b;`, `switch a, b; case 1, 60;`,
  stacked `case` lines, `default;` no colon), Action Switch
  (if/elif/else selects `action`, then `switch action;`);
  S23 switch example (`default:` colon, `case 300 .. 399;`).
- **Exact corrective action:** Switch row rewritten to
  summarize both sources with proposal/pattern qualification,
  the `default;`/`default:` discrepancy, range form, AM-50
  openness, and a cross-reference to §7.
- **Modified documents/sections:** `04` §3 only.
- **Dependent statements reviewed:** `04` §7, `09` §5,
  `14` §3, `15` AM-50 (all already correct — used as source
  text); all other §3 rows checked against their detail
  sections (`if` nesting ≥10 in S08; ErrorResponse only-one/
  at-end in S06) — no equivalent omission found.
- **Verification:** corrected row read against S08/S23
  excerpts and `04` §7; stale scan for "Body **not
  documented**" / "only switch" clean.
- **Final disposition:** REMEDIATED.
- **Remaining limitations:** switch execution semantics
  remain UNDOCUMENTED (AM-50); neither default syntax
  selected as canonical.

## R1C-F002 — Non-exclusive ambiguity-register accounting

- **Severity:** MINOR. **Related:** R1A-F012, R1B-SUP-02,
  R1B-SUP-07.
- **Original affected passages:** `15` header/§H.4; `16` §4;
  `remediation/00` §3–§4, `01` (F012, SUP-02 rows), `02`
  §2–§3/§5, `03` §2, `04` §15 entry.
- **Primary evidence examined:** the 63 Status rows of `15`
  (re-enumerated by script); S19 (AM-10/AM-54 merge basis).
- **Exact corrective action:** exclusive accounting adopted
  (2 fully resolved / 5 partially resolved / 55 unresolved /
  1 merged = 63; 62 distinct; 60 residual openness) in all
  locations listed; `15` header now distinguishes evidence
  classification from resolution disposition and states
  AM-54's token is an evidence class while its disposition
  is Merged; `remediation/02` §2 methodology corrected to
  "Status token plus the single merge rule".
- **Modified documents/sections:** `15` header + AM-54 row;
  `16` §4; `remediation/00`, `01`, `02`, `03`, `04`.
- **Dependent statements reviewed:** every "56 unresolved"
  occurrence (grep); `remediation/02` §4 changed-entry
  table and §5 summary; `15` §H.4 (already consistent once
  exclusive totals adopted).
- **Verification:** scripted recomputation from `15`
  (63 unique rows; RESOLVED 2, PARTIALLY RESOLVED 5,
  AM-54 merged, 55 unresolved; distinct 62; residual 60).
- **Final disposition:** REMEDIATED.
- **Remaining limitations:** none accounting-related; 60
  distinct historical questions remain genuinely open.

## R1C-F003 — R1A-F017 disposition mislabelled; stale `14` pointer

- **Severity:** MINOR. **Related:** R1A-F017.
- **Original affected passages:** `remediation/01` F017 row;
  `remediation/00` §4 totals; `remediation/05` basis;
  `14` §2.4 pointer.
- **Primary evidence examined:** R1B Git diff
  `d2a7323..51a8408` for `06` §7 (caveat replaced by
  recomputation); S26 `TestSomeArithmetic`; S25 truncating
  division. Independently confirmed: `627562 / 107 = 5865`
  (107 × 5865 = 627555, remainder 7 discarded);
  `5865 − 1716 = 4149`.
- **Exact corrective action:** F017 relabelled REMEDIATED
  (with provenance note that it was originally mislabelled);
  totals corrected (R1A 21 REMEDIATED / 0 no-change;
  aggregate 24 / 0 / 2); `14` §2.4 now points to the `06` §7
  recomputation.
- **Modified documents/sections:** `remediation/01`, `00`,
  `05`; `14` §2.4.
- **Dependent statements reviewed:** all aggregate totals in
  `remediation/00` and `05`; `remediation/01` definition of
  VERIFIED — NO CHANGE REQUIRED retained (now with no R1B
  instance).
- **Verification:** disposition-matrix token counts
  recomputed (24 REMEDIATED rows + 2 AUDIT FINDING
  CORRECTED rows; VERIFIED appears only in its definition).
- **Final disposition:** REMEDIATED.
- **Remaining limitations:** none; historical arithmetic
  semantics unchanged.

## R1C-F005 — NA04 evidence incompletely traced into AM-41

- **Severity:** MINOR. **Related:** R1A-NA04.
- **Original affected passages:** `15` AM-41; `14` §2.6.
- **Primary evidence examined:** S26 lines 250–257
  (`MText.GetSize urlText, lastSlashOffset;` at line 250,
  `MText.Truncate urlText, lastSlashOffset;` at line 257);
  S07 `GetSize[a]` entry (no unit stated); S24
  storage-method text sizes in bytes; S18 `GetTargetSize`
  in bytes ("same as `GetSize[TargetOf[p]]`").
- **Exact corrective action:** AM-41 extended with the S26
  module-command usage, the intrinsic-vs-module-command
  distinction, and S07's silence on the unit; no unit
  inferred for any text-size operation. `14` §2.6 now
  records the `GetSize` line alongside `Truncate`.
- **Modified documents/sections:** `15` AM-41; `14` §2.6.
- **Dependent statements reviewed:** `06` §5 Size/emptiness
  (states only "size units … only partially stated (see
  S24: text sizes are bytes)" — no unsupported unit
  asserted for intrinsic `GetSize` on text).
- **Verification:** line numbers checked directly in
  S26; AM-41 remains PARTIALLY RESOLVED with residual
  uncertainty intact.
- **Final disposition:** REMEDIATED.
- **Remaining limitations:** whether intrinsic `GetSize` on
  text is bytes or characters remains UNDOCUMENTED
  (AM-41 residual).

## R1C-F004 — Minor navigational and wording imprecisions

- **Severity:** INFORMATIONAL. **Related:** R1B-SUP-05
  (closed in substance).
- **Original affected passages:** `00` §3 pointer; `03`
  §5.4 row count; `16` §1 S25 row.
- **Primary evidence examined:** `15` heading structure
  (accounting statement is the preamble, before §A);
  S12 Character Name Listing table parse (283 `<tr>`: 1
  header + 265 data + 17 separator rows); S25 TBool
  table/prose.
- **Exact corrective action:** (A) `00` §3 now points to
  "the accounting statement at the head of `15` (preamble,
  before §A)". (B) `03` §5.4 now states "265 data rows
  (1 header row + 265 data rows + 17 separator rows =
  283 HTML table rows in total)". (C) `16` S25 row
  "`TBool` table anomaly" → "`TBool` table-vs-prose
  tension (AM-31)".
- **Modified documents/sections:** `00` §3; `03` §5.4;
  `16` §1 S25 row.
- **Dependent statements reviewed:** none (no dependent
  claims; AM-31 disposition unchanged, no storage width
  selected).
- **Verification:** three passages read against their
  targets; stale scan for "table anomaly" / "§A accounting"
  clean.
- **Final disposition:** REMEDIATED (all three corrections).
- **Remaining limitations:** none.
