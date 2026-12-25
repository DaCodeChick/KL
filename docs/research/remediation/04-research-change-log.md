# 04 — Research Change Log (R1B)

Every modified Phase R1 research document is listed. `11` was not
modified (audit: confirmed, no findings). The committed R1A audit
documents and the historical corpus were not modified.

## `00-research-index.md` — SUP-05

- §3: added the partial-evidence rule (no "PARTIALLY DOCUMENTED"
  evidence class; granular labelling; PARTIALLY RESOLVED is a
  register disposition). Justification: preserves the existing
  evidence-class system; audit's F009/AM-36/AM-41 usages needed a
  defined treatment. No dependent conclusion affected.

## `01-source-inventory.md` — F003, F010, F020

- §1: `*_files/` distinguished as Wayback playback assets vs the
  one original image (`op-pref-form.gif`). F020.
- §2 S03: `@` TO DO attributed to S25. F010.
- §2 S08: removed non-existent "`translate` cross-ref"; `Switch`
  heading wording. F010/F002.
- §2 S13: 51 command entries (53 TOC items). §2 S15: 45 entries
  (46 items). §2 S16: 38 signatures. F003.
- §2 S18: mixed-generation examples recorded. F008.
- §2 S20: AM-03 → AM-04. F010.
- §4: to-be-added list marked (16); MCLI/MFileSys vs MFile
  distinguished. F020/SUP-03.
- Primary justification: primary HTML (TOCItem counts; S10 list;
  S18 text). Dependent: `12`, `16` counts (below).

## `02-language-overview.md` — F004

- §6: 17 → 16 to-be-added; 25 of 47 → 24 of 47, with the
  22+1+3+16+5 breakdown and the S10-as-25th-file note.
  Justification: S10 HTML link parse. Dependent: `12` §1 (already
  correct), `16` §4 category gloss.

## `03-lexical-structure.md` — F006, F014

- §5.4: character-name listing ~230 → 265 data rows (266 incl.
  header). Justification: S12 table row parse.
- New §5.6: S14 measurement-unit definitions recorded (byte = 8
  bits; KB = 1024 bytes; second; KB/sec), explicitly no language
  syntax. Justification: S14. Dependent: `16` §1/§2 pointers.

## `04-syntax-and-grammar.md` — F001, F002, F008

- §2: deleted "lowercase is later (S26, dated example)" inference;
  S18 mixed-generation noted; "no chronology established" stated.
  Justification: S26 undated; capture dates ≠ revision dates.
- §7: switch evidence rewritten — S08 Multi-Value/Action examples
  recorded alongside S23; `default;` vs `default:` discrepancy.
  Justification: S08, S23. Dependent: `09` §5, `15` AM-50.

## `05-type-system.md` — F005, F009, SUP-01

- §1: `Mul[Add[6,3],2]` three forms explained as equivalent (18);
  "gloss artefact" removed. Justification: S24 example; S07/S17
  left-to-right. AM-30 resolved.
- §2.1: `TBool` size "10" → 1 (min 0, max 1); table-vs-prose
  tension restated. Justification: S25 raw HTML cells.
- §7: S25's 32-bit overflow checking for upgraded variables
  recorded. Justification: S25 Silent Upgrading of Size.

## `06-expressions-and-operators.md` — F009, F010, F017

- §6: pointer-function table pointer `10` §3 → `10` §7. F010.
- §7: silent-upgrading/overflow interaction restated with the
  upgraded-width statement. F009.
- §7: S26 4149 recomputation shown (627562/107 = 5865; −1716).
  Justification: S26 + S25 truncating division. F017.

## `07-declarations-and-scope.md` — F009, F011, F013, F019

- §5: 32-bit overflow checking statement added. F009.
- §6: `inc` (S06) recorded; capitalisation rewritten as documented
  full/shortcut pairs with alias question residual. F013/F019.
- §8: four → five `cmd` blocks. F011.

## `08-commands-and-functions.md` — F013

- §4: `inc` (S06) added to built-in commands, cross-referenced to
  AM-63. Justification: S06 retry example.

## `09-control-flow.md` — F002

- §5 rewritten: S08 Multi-Value Switch (nested, multi-value,
  stacked cases, `default;`) and Action Switch recorded as
  proposal/pattern syntax; S23 `default:`/range case retained;
  discrepancy preserved. Justification: S08, S23. Dependent:
  `04` §7, `14` §3, AM-50.

## `10-memory-and-references.md` — F015, F018, F021

- §3: S21 target list noted as preceding the `OLD INFO` banner.
  F018.
- §6: command-local-only subset restriction added. F021.
- §7: `Load` `Ptr[ReadOnly[TAny]]` / `Store` `Ptr[TAny]` second
  parameter types; `UIntToPtr` optional second operand default
  `Ptr[TAny]`. F015. Justification: S18.

## `12-runtime-and-standard-modules.md` — F003, F007

- §2: `MText.Set` documented via S12 (5th documented command);
  TOC count 45 entries (46 items). §3: 51 entries (53 items).
  §4: 38 signatures. §9 summary table: counts and full
  16+5 announced list (MCLI restored). Justification: S12, S13,
  S15, S16, S10.

## `13-compiler-behavior.md` — F016

- §7: `#` inventory extended (pointer symbols, `#1`/`#2` labels,
  S25 TO DO). Conclusion (no directives) unchanged.
  Justification: S07, S18, S17, S25.

## `14-historical-examples.md` — F002, F007, F008, F011

- §1: five `cmd` blocks; `Initialize` lines 6–135.
- §2.1: `MText.Set` documented via S12; S26 usage EXAMPLE-SUPPORTED.
- §3: S08 switch-syntax row added; S23 row qualified; S18 row
  corrected to mixed generations. §4: generation contradiction
  updated for mixed S18. Justification: S08, S12, S18, S23, S26.

## `15-ambiguity-register.md` — F001, F005, F008, F009, F012, F013, F019, F020, SUP-01, SUP-02, SUP-05

- Accounting statement added (63 entries; exclusive dispositions:
  2 fully resolved, 5 partially resolved, 55 unresolved, 1 merged
  (AM-54); 62 distinct questions, 60 with residual openness).
- AM-05 extended (mixed S18, no chronology); AM-19, AM-24, AM-31,
  AM-36, AM-41 → PARTIALLY RESOLVED with granular evidence;
  AM-30 → RESOLVED; AM-50 extended (switch syntax forms);
  AM-54 merged into AM-10; AM-62 narrowed; AM-63 added (`inc`).
- §H.2 chronology preference deleted; §H.4 rewritten as accounting
  note. Justification: primary sources per entry; see `02`.

## `16-research-coverage-matrix.md` — F003, F010, F014, F012, SUP-02, SUP-03

- §1: S02/S03/S08/S12/S13/S14/S15/S16/S18/S19 rows corrected
  (counts, `MText.Set`, measurement units, mixed S18, switch
  completeness, AM-54 merge note).
- §2: measurement-units pointer → `03` §5.6, `01` §2.
- §3: verification claim qualified; generation description updated
  (S18 mixed).
- §4: 21 absent module pages stated by category; register
  accounting updated to post-R1B figures.
