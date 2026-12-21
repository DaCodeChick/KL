# 02 — Finding Closure Matrix

## Dispositions used (defined consistently)

- **CLOSED** — correction independently verified against
  primary evidence and present in all affected research
  passages.
- **CLOSED — NO CHANGE REQUIRED** — original research
  independently verified as correct and no change was
  justified. *(No finding received this disposition:
  every finding required a change or an audit-record
  correction, and the one purported instance, R1A-F017,
  did change — see below.)*
- **CLOSED — AUDIT CORRECTION VERIFIED** — the defect lay
  in an audit-internal statement; the correction in the
  remediation records superseding it was independently
  verified and the committed audit was preserved unchanged.
- **PARTIALLY CLOSED** — correction valid but incomplete,
  or a residual defect in the same area remains.
- **OPEN** — required correction absent or inadequate.
- **REGRESSION** — remediation introduced a new defect
  (in the historical sense; new minor documentation slips
  are recorded as R1C findings instead).
- **UNVERIFIABLE** — available evidence does not permit
  independent verification.

Original severities are those in R1A `06`. Severities for
R1B-SUP-01…05 were not established in the audited
repository and are **not fabricated** here; SUP-06 and
SUP-07 severities are determined by this audit (both MINOR).

## Closure totals

| Disposition | Count | IDs |
|---|---|---|
| CLOSED | 21 | F001, F003–F011, F013–F016, F018–F021, SUP-01, SUP-04, SUP-05 |
| CLOSED — AUDIT CORRECTION VERIFIED | 1 | SUP-03 |
| PARTIALLY CLOSED | 6 | F002, F012, F017, SUP-02, SUP-06, SUP-07 |
| CLOSED — NO CHANGE REQUIRED | 0 | — |
| OPEN / REGRESSION / UNVERIFIABLE | 0 | — |
| **Total** | **28** | |

---

## R1A findings

### R1A-F001 — MAJOR — Unsupported chronology (lowercase "later")
- **R1B disposition:** REMEDIATED. **Independent disposition: CLOSED.**
- **Primary evidence examined:** S26 (no date/metadata);
  Wayback capture timestamps S03/S09/S25 (2008-06-05) vs
  S02/S18 (2009-01-05); `01` §5 caveat.
- **Passages inspected:** `04` §2, `15` AM-05 and §H.2;
  diff confirms inference and preference deleted, "no
  chronology established" stated.
- **Verification:** no chronology, canonical preference, or
  capture-date dating remains in `04`/`15`. AM-05 remains
  open. No new R1C finding.

### R1A-F002 — MAJOR — S23 as "only switch syntax"
- **R1B disposition:** REMEDIATED. **Independent disposition: PARTIALLY CLOSED.**
- **Primary evidence examined:** S08 Switch heading, Multi-Value
  Switch ("This proposed feature…"), Action Switch; S23 switch
  example.
- **Passages inspected:** `09` §5, `04` §7, `14` §3, `15`
  AM-50, `16` S08 row — all correctly record S08 syntax as
  proposal/pattern, `default;` vs `default:`, stacked cases,
  semantics open.
- **Residual:** `04` §3 summary-table Switch row (line 85)
  still states "Body **not documented** … S23 gives …",
  omitting the S08 examples now recorded in §7. See
  R1C-F001 / SUP-06.

### R1A-F003 — MINOR — MURL/MArray counts overstated
- **R1B disposition:** REMEDIATED. **Independent disposition: CLOSED.**
- **Primary evidence examined:** TOCItem anchors in S13
  (53 items: 51 commands + Description/Ordinals), S15
  (46: 45 + Description), S16 (38).
- **Passages inspected:** `01` S13/S15/S16, `12` §2–§4/§9,
  `16` S13/S15/S16. Counts and methodology stated
  consistently. Names verified against TOC.

### R1A-F004 — MINOR — S10 index counts
- **R1B disposition:** REMEDIATED. **Independent disposition: CLOSED.**
- **Primary evidence examined:** S10 document links:
  47 = 22 core + 1 HCLibDoc + 3 modules + 16 to-be-added +
  5 third-party; present 24 (20 core + HCLibDoc + 3),
  S10 itself the 25th HTML file.
- **Passages inspected:** `02` §6 corrected with breakdown;
  `12` §1 and `16` §4 consistent (21 absent = 16 + 5).

### R1A-F005 — MINOR — TBool "10" extraction artefact
- **R1B disposition:** REMEDIATED. **Independent disposition: CLOSED.**
- **Primary evidence examined:** S25 integer-table HTML row
  `TBool | bool | 1 | 0 | 1` (separate cells); Booleans
  prose ("size … not precisely defined", `TBool8`).
- **Passages inspected:** `05` §2.1, `15` AM-31 (PARTIALLY
  RESOLVED), `16` S25 row. Table-vs-prose tension correctly
  stated; effective size remains open. No unsupported
  storage width asserted. See `03` §4.

### R1A-F006 — MINOR — S12 character-name listing "~230"
- **R1B disposition:** REMEDIATED. **Independent disposition: CLOSED.**
- **Primary evidence examined:** S12 Character Name Listing
  table: 266 three-cell rows (header + 265 data) plus 17
  separator rows = 283 `<tr>` total.
- **Passages inspected:** `03` §5.4. Count 265 data rows is
  correct (see R1C-F004 for the separator-row phrasing
  imprecision only).

### R1A-F007 — MINOR — `MText.Set` documented in S12
- **R1B disposition:** REMEDIATED. **Independent disposition: CLOSED.**
- **Primary evidence examined:** S12 "Specifying Characters
  by Name" preamble: `MText.Set`, 2 parameters, second type
  `Ref[ReadOnly[TText]]`, examples.
- **Passages inspected:** `12` §2 (5th documented command),
  `14` §2.1 (command DOCUMENTED via S12; S26 usage
  EXAMPLE-SUPPORTED), `16` S12 row. S15 body still correctly
  described as 4 commands.

### R1A-F008 — MINOR — S18 mixed-generation
- **R1B disposition:** REMEDIATED. **Independent disposition: CLOSED.**
- **Primary evidence examined:** S18 `Command TestPtrs;`
  examples and final `cmd Test1; prm inX, uint16; … ecmd;`
  (Load/Store example).
- **Passages inspected:** `01` S18 row, `04` §2, `15` AM-05,
  `14` §3/§4, `16` S18 row. Mixed-generation recorded in all.

### R1A-F009 — MINOR — AM-36 upgraded-width overflow checking
- **R1B disposition:** REMEDIATED. **Independent disposition: CLOSED.**
- **Primary evidence examined:** S25 Silent Upgrading:
  upgraded `TUInt8` "might actually be a `TUInt32` variable
  with 32-bit arithmetic being performed (and with 32-bit
  overflow checking)".
- **Passages inspected:** `05` §7, `06` §7, `07` §5, `15`
  AM-36 (PARTIALLY RESOLVED). Declared type vs permitted
  representation distinguished; upgrading permitted, not
  guaranteed; non-upgraded case remains open. No general
  promotion model invented. See `03` §5.

### R1A-F010 — MINOR — Five cross-reference slips
- **R1B disposition:** REMEDIATED. **Independent disposition: CLOSED.**
- **Primary evidence examined:** S25 `@` TO DO (not S03);
  S20 → AM-04; S08 contains no `translate` mention
  (grep: 0 hits); `10` §7 pointer table; S02 in `08` §6.
- **Passages inspected:** `01` S03/S08/S20 rows, `16`
  S02/S03 rows, `06` §6, `16` §3 (existence vs section-level
  claim qualified). All five fixed.

### R1A-F011 — MINOR — "Four `cmd` blocks"; `Initialize` lines
- **R1B disposition:** REMEDIATED. **Independent disposition: CLOSED.**
- **Primary evidence examined:** S26: five `cmd` blocks
  (lines 6, 137, 150, 196, 218); `Initialize` cmd line 6,
  `ecmd` line 135.
- **Passages inspected:** `14` §1, `07` §8. Corrected in
  both.

### R1A-F012 — MINOR — Register internal inconsistencies / AM-54 duplication
- **R1B disposition:** REMEDIATED. **Independent disposition: PARTIALLY CLOSED.**
- **Primary evidence examined:** `15` internal consistency;
  S19 AM-10/AM-54 sub-question.
- **Passages inspected:** `15` header/§H.4, AM-10, AM-54,
  AM-19/AM-30/AM-38 treatments, `16` §4.
- **Residual:** derived distinct totals (62 questions, 60
  with residual openness) are correct, but the accounting
  is not exclusive: "Unresolved: 56" includes merged
  AM-54, contradicting `remediation/02`'s four mutually
  exclusive dispositions. See R1C-F002 / SUP-07.

### R1A-F013 — MINOR — `inc` spelling (S06)
- **R1B disposition:** REMEDIATED. **Independent disposition: CLOSED.**
- **Primary evidence examined:** S06 retry example
  `inc retryCount;`; S25 documents `Increment`/`incr` only.
- **Passages inspected:** `08` §4, `07` §6, `15` AM-63
  (new, UNDOCUMENTED). Alias vs example error remains open.

### R1A-F019 — MINOR — AM-24 overstated case ambiguity
- **R1B disposition:** REMEDIATED. **Independent disposition: CLOSED.**
- **Primary evidence examined:** S25 `Set`/`set`,
  `Increment`/`incr`; S08 "either the full name or the
  shortcut name"; S07 `True`/`true`, `Null`/`null`.
- **Passages inspected:** `15` AM-24 (PARTIALLY RESOLVED),
  `07` §6. Narrowed to alias-vs-case-insensitivity; `inc`
  linked via AM-63.

### R1A-F020 — MINOR — `*_files/` nature and MFile status
- **R1B disposition:** REMEDIATED. **Independent disposition: CLOSED.**
- **Primary evidence examined:** all `*_files/` references
  except S17's `op-pref-form.gif` are Wayback assets
  (athena.js, wombat.js, banner CSS, etc.); S10 announces
  `MFileSys`, not `MFile`.
- **Passages inspected:** `01` §1/§4, `15` AM-62 (narrowed).
  Distinction correctly recorded.

### R1A-F014 — INFORMATIONAL — Measurement-unit definitions unrecorded
- **R1B disposition:** REMEDIATED. **Independent disposition: CLOSED.**
- **Primary evidence examined:** S14 (byte = 8 bits,
  KB = 1024 bytes, second, KB/sec).
- **Passages inspected:** new `03` §5.6, `16` §1/§2
  pointers fixed. Definitions recorded as definitions only.

### R1A-F015 — INFORMATIONAL — `Load`/`Store` types; `UIntToPtr` default
- **R1B disposition:** REMEDIATED. **Independent disposition: CLOSED.**
- **Primary evidence examined:** S18 Load second parameter
  `Ptr[ReadOnly[TAny]]`, Store `Ptr[TAny]`; `UIntToPtr`
  second operand optional, default `Ptr[TAny]`.
- **Passages inspected:** `10` §7. Both details added.

### R1A-F016 — INFORMATIONAL — `13` §7 `#` inventory incomplete
- **R1B disposition:** REMEDIATED. **Independent disposition: CLOSED.**
- **Primary evidence examined:** pointer symbols `==#` etc.
  (S07/S18), `#1`/`#2` labels (S17), S25 TO DO on `#` as
  `@` replacement.
- **Passages inspected:** `13` §7 extended; "no directives"
  conclusion unchanged.

### R1A-F017 — INFORMATIONAL — S26 4149 example not recomputed
- **R1B disposition:** VERIFIED — NO CHANGE REQUIRED.
  **Independent disposition: PARTIALLY CLOSED.**
- **Primary evidence examined:** S26 `TestSomeArithmetic`
  (a=6275×100, b=62, x=51, y=28); S25 truncating division.
- **Verification:** recomputation independently confirmed:
  `627562 / 107 = 5865` (truncating), `5865 − 1716 = 4149`.
- **Residual:** the diff *does* change `06` §7 (caveat
  replaced by recomputation), contradicting the
  "NO CHANGE REQUIRED" label and its definition in
  `remediation/01`. `14` §2.4 still points to `06` §7
  "for the verification caveat". See R1C-F003, `03` §7.
  The historical verification itself is closed; the
  disposition accounting is not.

### R1A-F018 — INFORMATIONAL — S21 target list precedes banner
- **R1B disposition:** REMEDIATED. **Independent disposition: CLOSED.**
- **Primary evidence examined:** S21 eight-item target list
  (raw HTML before line 170 `OLD INFO TO UPDATE` banner).
- **Passages inspected:** `10` §3, `01` S21 row. Position
  nuance recorded; AMBIGUOUS treatment retained.

### R1A-F021 — INFORMATIONAL — S20 command-local-only subset restriction
- **R1B disposition:** REMEDIATED. **Independent disposition: CLOSED.**
- **Primary evidence examined:** S20: "References existing
  in places other than command local variables do not
  support a subset range…"
- **Passages inspected:** `10` §6. Restriction added.

---

## Supervisory findings

### R1B-SUP-01 — AM-30 C++ gloss artefact (severity not established in repo)
- **R1B disposition:** REMEDIATED. **Independent disposition: CLOSED.**
- **Primary evidence examined:** S24 three forms
  (`Mul[Add[6,3],2]`, `6+3*2`, `(6+3)*2`, all 18);
  S07/S17 left-to-right.
- **Passages inspected:** `05` §1, `15` AM-30 (RESOLVED).
  C++ parentheses correctly understood as preserving KL
  order; no gloss-artefact characterisation remains; no
  unrelated grammar question resolved (AM-29/AM-37 open).
  See `03` §3.

### R1B-SUP-02 — Ambiguity counts inconsistent (severity not established in repo)
- **R1B disposition:** AUDIT FINDING CORRECTED.
  **Independent disposition: PARTIALLY CLOSED.**
- **Primary evidence examined:** recomputed `15` register
  (63 entries; 2 RESOLVED, 5 PARTIALLY RESOLVED, 56 by
  elimination; distinct 62, distinct open 60).
- **Residual:** derived totals reconcile the audit's
  "60 of 62" and refute "58–59", but the published
  accounting is not exclusive (56 includes merged
  AM-54) and `15`'s Status column mixes evidence classes
  with dispositions. See R1C-F002 / SUP-07.

### R1B-SUP-03 — Announced module pages 16 vs 17 (severity not established in repo)
- **R1B disposition:** AUDIT FINDING CORRECTED.
  **Independent disposition: CLOSED — AUDIT CORRECTION VERIFIED.**
- **Primary evidence examined:** S10 to-be-added list = 16;
  absent module pages = 21 (16 + 5 third-party).
- **Passages inspected:** R1A `07` §4 / `08` limitation 1
  use 17; R1A `01`/`06` use 16. Research `02` §6 corrected
  (F004); `16` §4 now states 21 by category. Committed
  audit preserved unchanged. The audit-internal defect
  is correctly superseded in the remediation records.

### R1B-SUP-04 — F002 remediation omitted `14` (severity not established in repo)
- **R1B disposition:** REMEDIATED. **Independent disposition: CLOSED.**
- **Primary evidence examined:** R1A `07` §1 lists only
  `09`/`04` for F002, while `06` F002 and `02`/`05`
  include `14`.
- **Passages inspected:** diff for `14` §3 (S08 switch
  row, S23 qualification, S18 mixed row) — present and
  correct.

### R1B-SUP-05 — PARTIALLY DOCUMENTED undefined (severity not established in repo)
- **R1B disposition:** REMEDIATED. **Independent disposition: CLOSED.**
- **Primary evidence examined:** `00` §3 existing classes;
  R1A F009/AM-36/AM-41 usages.
- **Passages inspected:** `00` §3 partial-evidence rule;
  `15` AM-19/24/31/36/41 carry PARTIALLY RESOLVED
  disposition only, with granular DOCUMENTED/AMBIGUOUS/
  UNDOCUMENTED sub-claims. No new evidence class
  introduced. (One wrong cross-reference to `15` §A in
  `00` §3 is recorded as informational R1C-F004.)

### R1B-SUP-06 — Residual switch summary-table omission (severity: MINOR, determined by this audit)
- **R1B disposition:** none (identified after R1B delivery).
  **Independent disposition: PARTIALLY CLOSED** (as a
  closure-audit input; F002 itself is PARTIALLY CLOSED
  for the same reason).
- **Primary evidence examined:** S08 Switch / Multi-Value
  Switch / Action Switch; S23 switch example.
- **Passages inspected:** `04` line 85 (§3 Switch row) —
  still "Body **not documented** … S23 gives …", omitting
  S08 examples; `04` §7, `09` §5, `14` §3, `15` AM-50
  correct. See R1C-F001.

### R1B-SUP-07 — Merged-ambiguity disposition accounting (severity: MINOR, determined by this audit)
- **R1B disposition:** none (identified after R1B delivery).
  **Independent disposition: PARTIALLY CLOSED.**
- **Primary evidence examined:** recomputed `15` register
  from the Status column (see `04`).
- **Passages inspected:** `15` header/§H.4, `16` §4,
  `remediation/00`, `01`, `02`, `03`, `04`.
- **Finding:** distinct totals are mathematically correct
  (62 questions, 60 with residual openness), and AM-54
  traceability is preserved, but no document implements
  the exclusive accounting (2 / 5 / 55 / 1 merged). See
  R1C-F002.

## Remaining limitations

The six partially closed findings are all minor documentation
completeness/accounting residuals. No partially closed finding
indicates a historical error in the detailed research text.
Residual remediation required is listed in `07`.
