# 06 — Consolidated Findings

Findings are ordered by severity, then by identifier. Severity
follows the assignment: CRITICAL (fundamental misrepresentation),
MAJOR (materially affects requirements/behaviour), MINOR
(localised deficiency), INFORMATIONAL (observation / confirmed
limitation). **Counts: 0 CRITICAL, 2 MAJOR, 13 MINOR,
6 INFORMATIONAL (21 findings).** No finding recommends a change
to the historical reference corpus.

---

## MAJOR

### R1A-F001 — Unsupported chronological inference: lowercase syntax as the "later" generation

- **Severity:** MAJOR · **Evidence classification:** Incorrect
  (inference) / Unsupported
- **Affected research:** `04-syntax-and-grammar.md` §2;
  `15-ambiguity-register.md` §H.2
- **Existing claim:** "`INFERRED:` the lowercase form is the
  later (S26, dated example) one" (`04` §2); "Prefer the newer
  generation where two generations conflict (lowercase syntax,
  `Ref`/`RefN`, `TText`/`TArray` variables) only as a working
  hypothesis" (`15` §H.2).
- **Primary evidence:** `ExampleProgram.kl` contains no date,
  URL, or metadata of any kind. Wayback capture dates: lowercase
  pages S03, S09, S25 captured 2008-06-05; capitalised pages
  S02, S18 captured 2009-01-05. Research `01` §5 itself warns
  capture dates are not revision dates. The only reliable
  generational evidence is self-marking (S21 `OLD INFO TO
  UPDATE`, S20 replacement header), which does not date the
  lowercase/capitalised syntax forms.
- **Independent verification:** parsed Wayback banners from all
  25 HTML files; inspected S26 for any dating metadata (none).
- **Discrepancy:** the inference rests on a "dated example" that
  is undated, and capture order, if used, points the other way.
  No dating evidence in the corpus supports lowercase-later.
- **Downstream impact:** `15` §H.2 guidance would bias a later
  specification phase toward lowercase syntax on false dating
  grounds. AM-05/AM-07 themselves remain correctly open.
- **Recommended correction:** delete the "later (S26, dated
  example)" inference from `04` §2 and the "prefer newer
  generation (lowercase …)" preference from `15` §H.2; record
  that no chronology between the two syntax forms is
  established by any evidence in the corpus.

### R1A-F002 — Switch evidence understated: S23 is not the only switch syntax

- **Severity:** MAJOR · **Evidence classification:** Incorrect
  (omission presented as exhaustiveness)
- **Affected research:** `09-control-flow.md` §5;
  `04-syntax-and-grammar.md` §7; `14-historical-examples.md` §3
- **Existing claim:** "S23 gives the only switch syntax"
  (`09` §5); "S23 is the only switch evidence" (`04` §7).
- **Primary evidence:** S08 (`Flow Control.html`) contains, after
  the `**** MORE INFO TO BE WRITTEN ****` Switch heading, two
  further sections — **Multi-Value Switch** ("This proposed
  feature …") and **Action Switch** — with complete examples:
  `switch a; case 1; … eswitch;`, nested switches, stacked
  `case` lines, and `default;` (no colon). S23's switch example
  uses `default:` (colon).
- **Independent verification:** read the full S08 text
  (Switch, Multi-Value Switch, Action Switch, Conditional Goto);
  compared default punctuation between S08 and S23.
- **Discrepancy:** the research correctly calls multi-value
  switch a proposal and the S08 `Switch` heading unwritten, but
  fails to record the switch syntax present in S08's examples
  and misses the `default;` vs `default:` discrepancy.
- **Downstream impact:** a grammar phase working from the
  research alone would see only S23's (unfinished) switch form
  and never encounter the `default;` variant or stacked-case
  examples. AM-50 needs extension (new ambiguity R1A-NA01).
- **Recommended correction:** in `09` §5 and `04` §7, record S08
  Multi-Value/Action Switch examples as switch-syntax evidence
  (proposal/pattern status preserved), note the `default;` vs
  `default:` discrepancy, and extend AM-50 with R1A-NA01.

---

## MINOR

### R1A-F003 — MURL and MArray contents-list counts overstated

- **Severity:** MINOR · **Evidence classification:** Incorrect
- **Affected research:** `01` §2 (S13, S16 rows); `12` §3, §4;
  `16` §1 (S13, S16 rows)
- **Existing claim:** MArray contents "~55 commands"; MURL "42
  command signatures".
- **Primary evidence:** contents anchors in the HTML: MArray 51
  command anchors (53 including Description/Ordinals); MURL 38
  command anchors. MText's "~45" (45) is correct.
- **Independent verification:** scripted anchor count over the
  three HTML files (excluding toolbar anchors).
- **Discrepancy:** overcounts of 4 in each case, repeated across
  three documents. The listed command *names* are correct.
- **Downstream impact:** none semantic; inflates the apparent
  size of the undocumented API surface.
- **Recommended correction:** replace with 51 (MArray) and 38
  (MURL) in `01`, `12`, and `16`.

### R1A-F004 — S10 index counts wrong (to-be-added 17; existing 25 of 47)

- **Severity:** MINOR · **Evidence classification:** Incorrect
- **Affected research:** `02-language-overview.md` §6
- **Existing claim:** "17 module pages 'to be added' … Only 25
  of those 47 linked targets exist in the corpus."
- **Primary evidence:** S10 (`Haxial Compiler Documentation.html`)
  links: 22 core + 1 HCLibDoc + 3 modules + **16** to-be-added
  (MGUI … MBinDataMaker) + 5 third-party = 47 links. Present:
  20 core + 3 modules + HCLibDoc = **24** targets (25 HTML files
  including S10 itself).
- **Independent verification:** parsed all 47 document links
  from S10's HTML.
- **Discrepancy:** both numbers off by one; `12` §1's table
  (16 rows) is correct, so `02` §6 contradicts `12` §1.
- **Downstream impact:** none semantic.
- **Recommended correction:** `02` §6 → 16 to-be-added; 24 of 47
  linked targets present (25 HTML files including the index).

### R1A-F005 — TBool table "10" is an extraction artefact, not a source anomaly

- **Severity:** MINOR · **Evidence classification:** Incorrect
- **Affected research:** `05-type-system.md` §2.1;
  `15` AM-31
- **Existing claim:** the `TBool` size cell "reads '10' in the
  extracted table, i.e. ambiguous between '1 bit' and a
  typesetting artefact"; AM-31: "TBool size cell reads '10'".
- **Primary evidence:** raw HTML table in `Variables.html`:
  `<td>TBool</td><td>bool</td><td>1</td><td>0</td><td>1</td>`
  — size 1, min 0, max 1, in separate cells.
- **Independent verification:** parsed all S25 table rows from
  the HTML (all other rows also match the research exactly).
- **Discrepancy:** "10" is the concatenation of the size (`1`)
  and min (`0`) cells in plain-text extraction. A genuine
  tension remains between the nominal size-1 table entry and
  the prose ("size … not precisely defined", `TBool8` for exact
  size), but the stated evidence is fabricated by extraction.
- **Downstream impact:** AM-31's premise; the governing prose
  conclusion (prose governs) is unaffected.
- **Recommended correction:** restate `05` §2.1 and AM-31 as:
  table gives size 1, min 0, max 1; prose qualifies the size as
  not precisely defined. Keep the ambiguity, correct the
  evidence.

### R1A-F006 — S12 character-name listing count understated

- **Severity:** MINOR · **Evidence classification:** Incorrect
- **Affected research:** `03-lexical-structure.md` §5.4
- **Existing claim:** "Count of names: ~230 entries (counted
  from S12 table)."
- **Primary evidence:** S12 Character Name Listing table has
  **265** data rows (plus header/separators); the separate
  forbidden-character table has 9 rows.
- **Independent verification:** parsed S12's four HTML tables
  by row.
- **Discrepancy:** undercount of ~35.
- **Downstream impact:** none; the listing is reproduced by
  reference, not re-typed.
- **Recommended correction:** `03` §5.4 → 265 entries.

### R1A-F007 — `MText.Set` is documented in S12, not contents-list / example-only

- **Severity:** MINOR · **Evidence classification:** Omitted
- **Affected research:** `12-runtime-and-standard-modules.md`
  §2; `14-historical-examples.md` §2.1
- **Existing claim:** MText detailed body is 4 commands
  (`Create`, `Append`, `AppendChar`, `AppendInt`); `Set` is
  contents-list only; S26's `MText.Set` usage is
  EXAMPLE-SUPPORTED.
- **Primary evidence:** S12 (`Literal_Quoted Text.html`),
  "Specifying Characters by Name" preamble: `MText.Set` "sets
  the contents/value of a text variable"; 2 parameters, both
  references to text variables; second parameter type
  `Ref[ReadOnly[TText]]`, compatible with quoted text; examples
  `MText.Set message, "Hello, world!";`.
- **Independent verification:** full read of S12's opening
  sections; grep for `MText.Set` across all sources (also in
  S08 repeat examples).
- **Discrepancy:** a fifth documented MText command exists, in
  the newer variable model, and it is the command S26 uses most.
  The 4-command claim is true of S15's body only.
- **Downstream impact:** `12` §2's MText coverage and `14`'s
  evidence class for `Set` are understated.
- **Recommended correction:** record `MText.Set` as DOCUMENTED
  via S12 (with the `Ref[ReadOnly[TText]]` source type) in
  `12` §2 and `14` §2.1, distinguishing it from S15's
  `MText::`-body commands.

### R1A-F008 — S18 characterised as capitalised-only; it is mixed-generation

- **Severity:** MINOR · **Evidence classification:** Omitted
- **Affected research:** `04` §2; `15` AM-05; `14` §4; `16` §1
  (S18 row)
- **Existing claim:** S18 uses capitalised long forms
  (`Module`/`Command`/`Parameter`/`Variable`/`EndCommand`).
- **Primary evidence:** S18's `Load`/`Store` worked example:
  `cmd Test1; prm inX, uint16; … Store BE uint16, …; ecmd;`
  — lowercase generation, on the same page as `Command
  TestPtrs; Parameter inA, Ptr[TUInt32];`.
- **Independent verification:** full read of S18.
- **Discrepancy:** one page contains both generations; the
  research's two-generation framing survives, but its
  page-level attribution does not.
- **Downstream impact:** AM-05 should cite within-page
  coexistence (R1A-NA03); no chronology follows.
- **Recommended correction:** note the mixed usage in `04` §2,
  AM-05, and `14` §4.

### R1A-F009 — AM-36 overstates ambiguity: S25 states 32-bit overflow checking for an upgraded variable

- **Severity:** MINOR · **Evidence classification:**
  Partially Confirmed (partial evidence omitted)
- **Affected research:** `05` §7; `06` §7; `07` §5;
  `15` AM-36
- **Existing claim:** "which width is checked at runtime for an
  upgraded `TUInt8`?" — AMBIGUOUS, with no partial evidence.
- **Primary evidence:** S25, "Silent Upgrading of Size": "at
  runtime the variable might actually be a TUInt32 variable
  with 32-bit arithmetic being performed (**and with 32-bit
  overflow checking**), and it might contain a number bigger
  than 255."
- **Independent verification:** full read of S25.
- **Discrepancy:** when the compiler upgrades, the example
  states checking is at the upgraded width; what remains open
  is whether/when upgrading occurs (it is "permitted", not
  guaranteed).
- **Downstream impact:** AM-36 should be PARTIALLY DOCUMENTED.
- **Recommended correction:** record the 32-bit-checking
  statement in `05` §7 / `07` §5; restate AM-36 accordingly.

### R1A-F010 — Cross-reference slips (five)

- **Severity:** MINOR · **Evidence classification:** Incorrect
- **Affected research:** `01` §2 (S03, S08, S20 rows);
  `16` §1 (S03, S02 rows); `06` §6
- **Existing claims and corrections:**
  1. S03 row: "`@` output shortcut" TO DO — it is in **S25**
     (`01` S03 row, `16` S03 residual gap).
  2. S20 row cites **AM-03** — subsets are **AM-04**.
  3. S08 row mentions a "`translate` cross-ref" — `Flow
     Control.html` contains no `translate` mention.
  4. `06` §6: pointer function table is in "`10` §3" — it is
     in **`10` §7**.
  5. `16` §1: S02 recorded in "`07` §7" — `07` §7 is
     Enumerations; S02 belongs in `08` §6 / `04` §2.
- **Primary evidence:** the cited files/sections as verified
  in this audit.
- **Downstream impact:** navigational only; `16` §3's claim of
  grep-verified cross-references should be qualified to
  AM/S existence (which was correct).
- **Recommended correction:** fix the five pointers as above.

### R1A-F011 — ExampleProgram: "four `cmd` blocks" and wrong `Initialize` line range

- **Severity:** MINOR · **Evidence classification:** Incorrect
- **Affected research:** `14` §1; `07` §8
- **Existing claim:** "All four `cmd` blocks"; "`cmd
  Initialize;` (lines 4–131)".
- **Primary evidence:** `ExampleProgram.kl` has **five**
  `cmd` blocks; `Initialize` is lines **6–135** (line 4 is
  `module MyProgram;`).
- **Independent verification:** `grep -n '^cmd \|^ecmd'`.
- **Downstream impact:** none semantic.
- **Recommended correction:** five blocks; lines 6–135.

### R1A-F012 — Ambiguity-register internal inconsistencies and duplication

- **Severity:** MINOR · **Evidence classification:** Ambiguous
  (register self-consistency)
- **Affected research:** `15` (header; §H.4; AM-10/AM-54)
- **Existing claim:** "All entries are open except AM-01" while
  §H.4 states AM-19 (partially) and AM-38 "are not open
  questions"; AM-10 and AM-54 both cover record-instance
  creation.
- **Discrepancy:** the open count (61 remaining) is therefore
  not exactly supported; AM-54 is a sub-question of AM-10.
- **Downstream impact:** register bookkeeping only.
- **Recommended correction:** state that AM-19/AM-30/AM-38 are
  evidence-status notes (not open questions), recompute the
  open count, and merge or cross-link AM-54 into AM-10.

### R1A-F013 — `inc` spelling in S06's retry example recorded nowhere

- **Severity:** MINOR · **Evidence classification:** Omitted
- **Affected research:** `08` §4 (built-in commands); `07` §6
- **Existing claim:** increment commands are `Increment`/`incr`
  (S25) only.
- **Primary evidence:** S06, "The Goto Command" retry example:
  `inc retryCount; {add 1 to retryCount}`.
- **Discrepancy:** a third spelling exists in primary evidence;
  whether it is an alias or an example error is unstated
  (new ambiguity R1A-NA02).
- **Downstream impact:** built-in command inventory incomplete
  by one spelling.
- **Recommended correction:** record `inc` (S06) in `08` §4;
  add R1A-NA02 to the register on remediation.

### R1A-F019 — AM-24 overstates case ambiguity: full/shortcut pairs are documented

- **Severity:** MINOR · **Evidence classification:**
  Partially Confirmed
- **Affected research:** `15` AM-24; `07` §6
- **Existing claim:** "`Set`/`set`, `If`/`if`, `Null`/`null`
  are all used" — command case-sensitivity AMBIGUOUS.
- **Primary evidence:** S25: "use the 'Set' (or 'set')
  command", "'Increment' (or 'incr')"; S08 shortcut table:
  `If`/`if`, `IfNot`/`ifnot`, `ElseIf`/`elif`, `Else`/`else`,
  `EndIf`/`eif` — "You can use either the full name or the
  shortcut name"; S07 lists `True`/`true`, `Null`/`null`,
  `False`/`false` as paired spellings.
- **Discrepancy:** paired spellings are documented; what
  remains open is only whether they are distinct registered
  names or case-insensitive aliases (and `inc` now joins the
  question, R1A-NA02).
- **Downstream impact:** AM-24 should be narrowed, not closed.
- **Recommended correction:** restate AM-24 as the alias-vs-
  case-insensitivity question, citing the documented pairs.

### R1A-F020 — Provenance nuances: `*_files/` nature and MFile status

- **Severity:** MINOR · **Evidence classification:** Partially
  Confirmed
- **Affected research:** `01` §1, §4; `15` AM-62
- **Existing claim:** HTML references "`*_files/` companion
  directories that are absent"; "(MCLI and MFile behaviour
  appear only in S26, example-only)".
- **Primary evidence:** all `*_files/` references except
  S17's `op-pref-form.gif` are Wayback playback assets
  (athena.js, wombat.js, banner CSS, toolbar icons). S10's
  to-be-added list contains `MFileSys`, not `MFile`; `MFile`
  appears only in S26.
- **Downstream impact:** none semantic; AM-62 should be
  narrowed to the one original image.
- **Recommended correction:** distinguish Wayback assets from
  the one original image in `01` §1/AM-62; correct the MFile
  parenthetical in `01` §4.

---

## INFORMATIONAL

### R1A-F014 — Measurement-unit definitions recorded nowhere (coverage pointer false)

- **Severity:** INFORMATIONAL · **Evidence classification:**
  Omitted
- **Affected research:** `16` §1 (S14 row), §2; `01` §2 (S14
  row is accurate)
- **Existing claim:** S14 recorded in "`03` §5 (by exclusion),
  `02` §5" / "`03` §5, `12` §1 (by exclusion)".
- **Primary evidence:** none of `02`, `03`, or `12` contains
  measurement-unit definitions (binary data units, KB = 1024
  bytes, time units, data-speed). S14 is correctly assessed
  as "not a language feature" and no other page uses the units
  as syntax (verified: only prose mentions in S15/S18).
- **Downstream impact:** none for language reconstruction;
  the brief's measurement-units topic is closed by exclusion
  but the definitions themselves are unrecorded.
- **Recommended correction:** record S14's unit definitions in
  one place (or state explicitly that `01` §2 is the sole
  record) and fix `16`'s pointers.

### R1A-F015 — Pointer `Load`/`Store` parameter types and `UIntToPtr` optional operand omitted

- **Severity:** INFORMATIONAL · **Evidence classification:**
  Omitted (documented behaviour)
- **Affected research:** `10` §7
- **Primary evidence:** S18: `Load` second parameter type is
  `Ptr[ReadOnly[TAny]]`, `Store` second parameter is
  `Ptr[TAny]`; `UIntToPtr[i, pt]` second operand is optional,
  defaulting to `Ptr[TAny]`.
- **Downstream impact:** none for AM-55 (enforcement remains
  undocumented); completeness only.
- **Recommended correction:** add the two parameter types and
  the default to `10` §7.

### R1A-F016 — `13` §7 `#` inventory incomplete; conclusion unaffected

- **Severity:** INFORMATIONAL · **Evidence classification:**
  Partially Confirmed
- **Affected research:** `13-compiler-behavior.md` §7
- **Existing claim:** "`#` appears only in `<#hex>`
  character-by-number syntax and in C++ `#include` in S04".
- **Primary evidence:** `#` also appears in pointer symbols
  (`==#`, `!=#`, `<#`, … S07/S18), temporary labels `#1`/`#2`
  (S17), and S25's TO DO suggesting `#` as a future `@`
  replacement.
- **Downstream impact:** none — no compiler directives exist
  in the corpus, as concluded.
- **Recommended correction:** extend the inventory sentence.

### R1A-F017 — S26 arithmetic example: research did not recompute; audit confirms 4149

- **Severity:** INFORMATIONAL · **Evidence classification:**
  Confirmed (by audit recomputation)
- **Affected research:** `06` §7 (research note)
- **Primary evidence:** S26 `TestSomeArithmetic`:
  `a=627500, b=62, x=51, y=28`, claimed answer 4149.
- **Independent verification:** left-to-right evaluation with
  truncating integer division: `627562 / 107 − 52*33 =
  5865 − 1716 = 4149`. See `03` §2 for the calculation.
- **Downstream impact:** none; the research's caveat was
  honest. The example is now independently confirmed.
- **Recommended correction:** none required; the audit record
  in `03` §2 supersedes the caveat.

### R1A-F018 — S21 reference-target list precedes the `OLD INFO` banner

- **Severity:** INFORMATIONAL · **Evidence classification:**
  Partially Confirmed
- **Affected research:** `01` §2 (S21 row); `10` §3
- **Existing claim:** "Body below the banner is the superseded
  KRE model"; target list treated as part of the obsolete
  material.
- **Primary evidence:** S21's eight-item reference-target list
  appears *before* the `OLD INFO TO UPDATE` banner; only the
  KRE prose below the banner is superseded.
- **Downstream impact:** none — the research's AMBIGUOUS
  treatment of the list is defensible either way.
- **Recommended correction:** note the list's position in
  `10` §3 for precision.

### R1A-F021 — S20 subset restriction to command-local variables omitted (completeness note)

- **Severity:** INFORMATIONAL · **Evidence classification:**
  Omitted
- **Affected research:** `10` §6
- **Primary evidence:** S20: "References existing in places
  other than command local variables do not support a subset
  range. If you wish to use a subset range, you must copy the
  reference to a command local variable first."
- **Downstream impact:** low (subsets are superseded-intent).
- **Recommended correction:** add the restriction to `10` §6.

---

## Finding counts by severity

| Severity | Count | IDs |
|---|---|---|
| CRITICAL | 0 | — |
| MAJOR | 2 | R1A-F001, R1A-F002 |
| MINOR | 13 | R1A-F003–F013, F019, F020 (numbering is non-contiguous by design — see below) |
| INFORMATIONAL | 6 | R1A-F014, F015, F016, F017, F018, F021 |

*Numbering note:* identifiers were assigned as findings were
established and are not renumbered after severity sorting;
R1A-F019–F021 were established during the register/consistency
passes. Total findings: 21.
