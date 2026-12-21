# 05 — Coverage and Consistency Audit

## 1. Source coverage

All 26 sources were examined by the research and independently
re-examined by this audit. The research's coverage matrix (`16`)
is broadly accurate, with the following coverage defects
established against primary evidence:

| Source | Coverage defect | Finding |
|---|---|---|
| S12 | `MText.Set` documented in S12 (destination/source, `Ref[ReadOnly[TText]]` second parameter, compatibility with quoted text) is recorded nowhere; `12` §2 treats `Set` as contents-list only, `14` §2.1 calls S26's usage example-only. | R1A-F007 |
| S08 | Multi-Value Switch and Action Switch sections (switch syntax, `default;`, nested switches) are recorded only as "proposals" without their syntax being captured as switch evidence; `09` §5/§7 and `04` §7 state S23 is the only switch evidence. | R1A-F002 |
| S18 | Lowercase `cmd Test1; prm …; ecmd;` example omitted; S18 characterised as capitalised-only. | R1A-F008 |
| S06 | `inc retryCount;` spelling omitted everywhere (only `incr` recorded). | R1A-F013 |
| S25 | Upgraded-variable "(and with 32-bit overflow checking)" detail omitted from `05`/`06`/`07`. | R1A-F009 |
| S18 | `Load`/`Store` pointer parameter types (`Ptr[ReadOnly[TAny]]` / `Ptr[TAny]`) and `UIntToPtr` optional operand (default `Ptr[TAny]`) omitted. | R1A-F015 |
| S14 | Measurement-unit definitions (binary data units, time, data-speed) recorded nowhere except the one-line inventory summary; `16`'s pointers (`03` §5, `02` §5, `12` §1) do not contain them. | R1A-F014 |
| S20 | Subset restriction to command-local variables (and the offset/ordinal convention) omitted from `10` §6. | Informational (see §3) |
| S04 | Polemical detail (Stroustrup quote, 2008 C++ criticism, GCC error-message example) not recorded — **not a defect**: research correctly treats S04 as opinion/rationale only, and `02` §4 captures the naming rationale. | — |

No source was found to be marked "examined" without findings being
carried anywhere; the gaps above are omissions *within* examined
sources, not unexamined sources. The research's claim in `16` §1
that all 26 sources are recorded is therefore true at source
level and false at the detail level for the rows above.

## 2. Topic coverage (brief objectives)

| Objective | Coverage | Audit result |
|---|---|---|
| Philosophy / design objectives | `02` from S05; S04 as opinion | Complete |
| Lexical structure, comments, identifiers, literals | `03`, `04` | Complete (count correction R1A-F006) |
| Command invocation / implementations | `04`, `08` | Complete (generation correction R1A-F001/F008) |
| Modules and declarations | `07`, `04` §2 | Complete; import/linking correctly UNDOCUMENTED |
| Variables and attributes | `07`, `05`, `10` §2 | Complete |
| Type expressions and storage methods | `05` | Complete (TBool correction R1A-F005) |
| Expressions and operator behaviour | `06` | Complete; 4149 example independently confirmed |
| Arithmetic and overflow | `06` §7, `11` §7 | Complete with partial-evidence correction (R1A-F009) |
| Scope and name resolution | `07` §3 | Complete; inferences flagged |
| Control flow | `09` | **Incomplete on switch** (R1A-F002) |
| Records and tuples | `10` §2, `05` §5 | Complete; instance creation correctly missing |
| References and reference subsets | `10` §3, §6 | Complete; two generations correctly separated |
| Pointers and memory semantics | `10` §1, §7 | Complete (parameter-type omissions R1A-F015) |
| Error management | `11` | Complete |
| Measurement units | — | **Not recorded** (R1A-F014); correctly assessed as non-language content |
| Runtime and standard modules | `12` | Complete with count corrections (R1A-F003) and `MText.Set` omission (R1A-F007) |
| Compiler behaviour / executable | `13` | Complete |
| Historical example programs | `14` | Complete (minor errors R1A-F011) |

## 3. Omitted evidence — severity assessment

The omissions above are all **within** subsystems whose overall
characterisation is correct. The largest, `MText.Set` (R1A-F007),
shows the research's evidence-class discipline failing in one
direction (labelling documented behaviour EXAMPLE-SUPPORTED).
The switch omission (R1A-F002) is the only one that changes what
evidence a later grammar phase would see for a whole construct,
hence MAJOR. The S20 command-local-only subset restriction is a
genuine detail omission (subsets "existing in places other than
command local variables do not support a subset range", S20) but
subsets are superseded-intent material, so its downstream impact
is low; it is recorded here as a completeness note, not a
numbered finding.

## 4. Cross-document consistency

**Consistent (verified):**
- Source IDs S01–S26 and AM-01–AM-62 exist and are used
  consistently; no invented IDs.
- Generational contradictions (AM-03/05/06/07) are flagged, not
  harmonised, across `04`, `08`, `10`, `12`, `14`, and `15`.
- Evidence labels are applied consistently in substance: S26
  behaviour is EXAMPLE-SUPPORTED throughout; S22 anchors are
  never treated as API semantics; S04 is opinion only.
- AM-01's owner resolution is stated identically in `00`, `01`,
  `15`, and `16`.

**Inconsistent (findings):**

| Inconsistency | Locations | Finding |
|---|---|---|
| S10 counts: 17 to-be-added / 25 of 47 vs correct 16 / 24 | `02` §6 (only place the wrong numbers appear; `12` §1 table lists 16 correctly) | R1A-F004 |
| MURL 42 / MArray ~55 repeated | `01`, `12`, `16` | R1A-F003 |
| `@` TO DO in S03 vs S25 | `01` S03, `16` S03 vs `04`, `08`, `15` (correct: S25) | R1A-F010 |
| S20 → AM-03 vs AM-04 | `01` S20 vs `16` (correct: AM-04) | R1A-F010 |
| Pointer function table in `10` §3 vs §7 | `06` §6 vs actual `10` §7 | R1A-F010 |
| S02 recorded in `07` §7 (enumerations) | `16` §1 | R1A-F010 |
| S14 recorded in `03` §5 / `02` §5 / `12` §1 (none contain it) | `16` §1, §2 | R1A-F014 |
| "All entries open except AM-01" vs AM-19/AM-38 not open | `15` header vs §H.4 | R1A-F012 |
| "S23 is the only switch evidence" vs S08 switch examples unrecorded | `04` §7, `09` §5 | R1A-F002 |
| "four `cmd` blocks" vs five in S26 | `07` §8, `14` §1 | R1A-F011 |

`16` §3's claim that cross-references were grep-verified is not
borne out for section-level references (AM/S *existence* was
verified; section pointers were not). This is a process claim in
the research, corrected by the findings above.

## 5. Downstream consequences of confirmed errors

- **R1A-F001 (chronology)** propagates to `15` §H.2 guidance and
  would, if followed, bias a later specification phase toward
  lowercase syntax on dating grounds that do not exist. The
  AM-05/AM-07 entries themselves remain correctly open, so the
  damage is confined to the two inference statements.
- **R1A-F002 (switch)** propagates to `04` §7 (grammar inventory),
  `09` §5, `14` §3, and AM-50: a later grammar phase working only
  from the research would miss the `default;` form and the
  stacked-case examples entirely.
- **R1A-F003/F004/F006 (counts)** propagate across `01`, `12`,
  `16` (`02` for F004). They do not affect any semantic finding.
- **R1A-F005 (TBool)** propagates to AM-31 only; the governing
  prose conclusion is unaffected.
- **R1A-F007 (`MText.Set`)** propagates to `12` §2 and `14` §2.1:
  one documented command's evidence class is understated.
- No confirmed error propagates into the headline findings
  (`00` §5) except the switch-adjacent §5.7 wording, which
  correctly states `switch` is "MORE INFO TO BE WRITTEN" (S08)
  without claiming S23 exclusivity.

## 6. Coverage verdict

**Partially Confirmed.** The research covers all 26 sources and
all brief objectives at source level, and its evidence discipline
is generally sound. Coverage defects are the switch evidence
(MAJOR), the `MText.Set` omission, and the unrecorded measurement
units — plus the count/cross-reference corrections. No topic was
found to be wholly unexamined.
