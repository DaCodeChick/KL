# 01 — Finding Disposition Matrix

## Dispositions used

- **REMEDIATED** — the finding was verified against primary evidence
  and every identified affected research document (plus any other
  location found by corpus-wide search) was corrected.
- **VERIFIED — NO CHANGE REQUIRED** — the finding was verified
  against primary evidence and the research already states the
  correct position; no document change was justified.
- **AUDIT FINDING CORRECTED** — the inconsistency lies in the
  audit's own statements (not in the research); it is corrected in
  these remediation records, and the committed audit documents are
  preserved unchanged as historical records.
- *Not used:* PARTIALLY REMEDIATED, DEFERRED WITH JUSTIFICATION —
  no finding required either disposition; every finding could be
  fully dispositioned from primary evidence in hand.

Additional independent review findings are identified as
**R1B-SUP-01…05** (authorization §5.1–§5.5), distinct from
R1A-F001…F021.

## MAJOR findings

| ID | Severity | Description | Verification | Primary evidence | Affected docs | Remediation | Remaining limitation | Disposition |
|---|---|---|---|---|---|---|---|---|
| R1A-F001 | MAJOR | "Lowercase is the later generation (S26, dated example)"; preference for newer generation | Confirmed defect: S26 has no date/metadata; capture dates (2008-06-05 lowercase pages vs 2009-01-05 capitalised) are not revision dates | S26 (no dating); S02/S03/S09/S18/S25 Wayback banners; `01` §5 caveat | `04` §2, `15` §H.2 | Inference and preference deleted; "no chronology established" stated in both places | AM-05 remains open (aliases/revisions/canonical form) | **REMEDIATED** |
| R1A-F002 | MAJOR | S23 claimed as "the only switch syntax"; S08 switch examples omitted | Confirmed defect: S08 Multi-Value/Action Switch give complete examples, `default;` (no colon), stacked cases | S08 Multi-Value Switch, Action Switch; S23 switch example (`default:`) | `09` §5, `04` §7, `14` §3, `15` AM-50, `16` S08 row | S08 syntax recorded as proposal/pattern evidence in all three docs; `default;`/`default:` discrepancy recorded; AM-50 extended; `16` completeness corrected | Stacked-case fall-through/grouping, `default` requirement, expression values undocumented (AM-50) | **REMEDIATED** |

## MINOR findings

| ID | Description | Verification | Primary evidence | Affected docs | Remediation | Remaining limitation | Disposition |
|---|---|---|---|---|---|---|---|
| R1A-F003 | MURL "42" / MArray "~55" contents counts overstated | Confirmed: TOCItem counts — MArray 53 items (51 commands + Description/Ordinals), MURL 38, MText 46 (45 + Description) | S13, S16, S15 HTML TOCItems | `01` S13/S15/S16, `12` §2/§3/§4/§9, `16` S13/S15/S16 | All counts replaced with command-entry counts and counting methodology stated | TOC-only commands remain undocumented (AM-07/AM-60) | **REMEDIATED** |
| R1A-F004 | S10: 17 to-be-added; 25 of 47 present | Confirmed: 47 links = 22 core + 1 HCLibDoc + 3 modules + 16 to-be-added + 5 third-party; present 24 (20 core + HCLibDoc + 3) | S10 HTML link parse | `02` §6 | Corrected to 16 / 24 of 47, with breakdown; S10 itself noted as 25th HTML file | Absent pages unrecoverable from corpus | **REMEDIATED** |
| R1A-F005 | TBool size cell "10" presented as source anomaly | Confirmed artefact: S25 HTML cells are `1 \| 0 \| 1` (size/min/max) | S25 integer table | `05` §2.1, `15` AM-31, `16` S25 row | Table corrected to size 1; tension restated as table-vs-prose; AM-31 PARTIALLY RESOLVED | Effective `TBool` size when `TBool8` unused remains open | **REMEDIATED** |
| R1A-F006 | S12 character-name listing "~230" | Confirmed: 265 data rows (266 incl. header) | S12 Character Name Listing table | `03` §5.4 | Corrected to 265 data rows | None (count only) | **REMEDIATED** |
| R1A-F007 | `MText.Set` treated as contents-list/example-only | Confirmed omission: S12 documents `MText.Set` (destination/source; `Ref[ReadOnly[TText]]` second parameter) | S12 "Specifying Characters by Name" preamble | `12` §2, `14` §2.1, `16` S12 row | `Set` recorded as documented via S12 (5th documented MText command); S26 usage remains EXAMPLE-SUPPORTED | Other MText commands remain TOC-only | **REMEDIATED** |
| R1A-F008 | S18 characterised as capitalised-only | Confirmed: final `Load`/`Store` example uses `cmd Test1; prm …; ecmd;` | S18 (both examples) | `04` §2, `15` AM-05, `14` §3/§4, `16` S18 row, `01` S18 row | S18 recorded as mixed-generation within one page everywhere | AM-05 open; no chronology follows | **REMEDIATED** |
| R1A-F009 | AM-36 overstated: S25's 32-bit overflow checking for upgraded variable omitted | Confirmed: S25 "with 32-bit arithmetic being performed (and with 32-bit overflow checking)" | S25 Silent Upgrading of Size | `05` §7, `06` §7, `07` §5, `15` AM-36 | Statement recorded in all three topical docs; AM-36 PARTIALLY RESOLVED (upgraded width documented; non-upgrade case open) | Whether checking is at declared width when not upgraded is undocumented | **REMEDIATED** |
| R1A-F010 | Five cross-reference slips | Confirmed each: `@` TO DO in S25 (not S03); S20 → AM-04; S08 has no `translate` mention; pointer table in `10` §7; S02 in `08` §6 not `07` §7 | S03/S25/S08/S20; `06`, `16` targets | `01` S03/S08/S20 rows, `16` S02/S03 rows, `06` §6, `16` §3 | All five pointers fixed; `16` §3 verification claim qualified (existence vs section-level) | None | **REMEDIATED** |
| R1A-F011 | "Four `cmd` blocks"; `Initialize` lines 4–131 | Confirmed: five `cmd` blocks; `Initialize` lines 6–135 | S26 (`grep -n '^cmd '`) | `14` §1, `07` §8 | Corrected in both | None | **REMEDIATED** |
| R1A-F012 | Register header vs §H.4 contradiction; AM-54 duplication; open count unsupported | Confirmed | `15` (internal); S19 (AM-10/54) | `15` (header, §H, AM-54/AM-10) | Accounting statement added with reproducible counts; AM-54 merged into AM-10 (retained for history); §H.4 rewritten | 60 distinct questions remain open (see `02`) | **REMEDIATED** |
| R1A-F013 | `inc` spelling (S06) recorded nowhere | Confirmed: S06 retry example `inc retryCount;`; S25 documents `Increment`/`incr` only | S06 Goto example; S25 Shortcuts | `08` §4, `07` §6, `15` (new AM-63) | `inc` recorded in both docs; new register entry AM-63 added | Alias vs example error undocumented | **REMEDIATED** |
| R1A-F019 | AM-24 overstated: full/shortcut pairs documented | Confirmed: S25 `Set`/`set`, `Increment`/`incr`; S08 "either the full name or the shortcut name"; S07 `True`/`true`, `Null`/`null` | S25, S08, S07 | `15` AM-24, `07` §6 | AM-24 narrowed to alias-vs-case-insensitivity; `07` §6 rewritten | Alias mechanism undocumented | **REMEDIATED** |
| R1A-F020 | `*_files/` nature and MFile status conflated | Confirmed: only S17's `op-pref-form.gif` is an original asset; S10 announces `MFileSys`, not `MFile` | S17, S10 to-be-added list | `01` §1/§4, `15` AM-62 | Wayback assets distinguished; AM-62 narrowed; `01` §4 corrected | Lost image unrecoverable | **REMEDIATED** |

## INFORMATIONAL findings

| ID | Description | Verification | Primary evidence | Affected docs | Remediation | Remaining limitation | Disposition |
|---|---|---|---|---|---|---|---|
| R1A-F014 | Measurement-unit definitions recorded nowhere; `16` pointers false | Confirmed: no unit definitions in `02`/`03`/`12` before remediation | S14 (byte = 8 bits; KB = 1024 bytes; second; KB/sec) | `03` §5.6 (new), `16` §1/§2 | Definitions recorded in `03` §5.6; `16` pointers fixed to `03` §5.6, `01` §2 | None — closed by exclusion (not a language feature) | **REMEDIATED** |
| R1A-F015 | `Load`/`Store` pointer parameter types; `UIntToPtr` optional operand omitted | Confirmed: `Load` second param `Ptr[ReadOnly[TAny]]`, `Store` `Ptr[TAny]`; `UIntToPtr` second operand optional, default `Ptr[TAny]` | S18 Load and Store Commands; Pointer Functions | `10` §7 | Both details added | AM-55 enforcement remains undocumented | **REMEDIATED** |
| R1A-F016 | `13` §7 `#` inventory incomplete | Confirmed: pointer symbols `==#` etc. (S07/S18), `#1`/`#2` labels (S17), S25 TO DO for `#` as `@` replacement | S07, S18, S17, S25 | `13` §7 | Inventory extended; conclusion (no directives) unchanged | None | **REMEDIATED** |
| R1A-F017 | S26 4149 example not recomputed by research | Confirmed by recomputation from primaries: `627562/107 = 5865` (truncating division, S25); `5865 − 1716 = 4149` | S26 TestSomeArithmetic; S25 division rule | `06` §7 | Recomputation recorded in `06` §7 with the calculation shown (R1B Git diff `d2a7323..51a8408` changes `06` §7) | None | **REMEDIATED** (R1C-F003/R1D correction: as originally committed this row was mislabelled VERIFIED — NO CHANGE REQUIRED, although `06` §7 was changed; historical result unchanged) |
| R1A-F018 | S21 target list precedes the `OLD INFO` banner | Confirmed: eight-item list appears before the banner | S21 | `10` §3 | Position nuance recorded; AMBIGUOUS treatment of the list retained | List's reliability against newer model remains open (AM-03) | **REMEDIATED** |
| R1A-F021 | S20 command-local-only subset restriction omitted | Confirmed: "References existing in places other than command local variables do not support a subset range" | S20 | `10` §6 | Restriction added | Subsets superseded-intent (AM-04) | **REMEDIATED** |

## Additional independent review findings

| ID | Description | Verification | Primary evidence | Affected docs | Remediation | Remaining limitation | Disposition |
|---|---|---|---|---|---|---|---|
| R1B-SUP-01 | AM-30: C++ `(6+3)*2` wrongly characterised as gloss artefact | Confirmed against primary: S24 gives prefix `Mul[Add[6,3],2]`, KL shortcut `6+3*2`, C++ `(6+3)*2`, all meaning 18. Under KL left-to-right (S07/S17) `6+3*2` = `(6+3)*2`; C++ parentheses preserve KL order. Audit `04` AM-30 entry also overstated this | S24 ConstantSize example; S07/S17 | `05` §1, `15` AM-30 | Characterisation removed; equivalence explained; AM-30 RESOLVED. Not generalised beyond the documented left-to-right rule | None for this example | **REMEDIATED** (audit's AM-30 characterisation superseded by `02`; audit document preserved) |
| R1B-SUP-02 | Ambiguity counts inconsistent (60 open vs ~58–59) | Confirmed audit inconsistency: `08` states 60 of 62 genuinely open; `04` §3 suggests 58–59 after treating AM-19/30/38 as notes | `15` register (recomputed) | `15` (accounting), `16` §4, `02` | Exclusive accounting: 63 entries; 2 fully resolved, 5 partially resolved, 55 unresolved, 1 merged (AM-54 into AM-10); 62 distinct questions, 60 with residual openness. Method in `02` (R1C-F002/R1D correction of the original non-exclusive 56) | 60 distinct questions remain open by design | **AUDIT FINDING CORRECTED** (audit count statements superseded; audit preserved) |
| R1B-SUP-03 | Announced module pages: 16 vs 17 | Confirmed: S10 to-be-added list = 16 (MGUI…MBinDataMaker). Audit `01`/`06` use 16; audit `07` §4 and `08` limitation 1 use 17. Research `02` §6 used 17 (fixed under F004); other research statements distinguished categories | S10 link parse | `02` §6 (F004), `16` §4 (category gloss) | Correct count and category distinctions (announced 16 / present 3 / absent 21 = 16+5 third-party / partial MText+MArray, contents-only MURL) recorded in research and `02` | Absent pages unrecoverable | **AUDIT FINDING CORRECTED** (audit's 17s superseded; audit preserved) |
| R1B-SUP-04 | F002 remediation omitted `14` | Confirmed: audit `07` §1 lists only `09` and `04` for F002, while `06` F002 and `02`/`05` include `14` | S08, S23 | `14` §3 (plus `09`, `04` under F002) | `14` §3 corrected: S08 switch examples added, S23 row qualified, S18 mixed-generation row | Switch semantics remain open (AM-50) | **REMEDIATED** |
| R1B-SUP-05 | PARTIALLY DOCUMENTED proposed without definition | Confirmed: audit uses PARTIALLY DOCUMENTED (F009, AM-36/AM-41) without defining it as an evidence class; research had no such class (AM-41 used "PARTLY DOCUMENTED") | `00` §3 (existing classes) | `00` §3, `15` AM-36/AM-41/AM-19/AM-24/AM-31 | No new class introduced: partial evidence labelled at sub-claim level; register entries carry PARTIALLY RESOLVED *disposition* only (`00` §3 rule) | None | **REMEDIATED** |

## Audit-internal discrepancies discovered during R1B

Recorded here, not concealed; audit documents preserved unchanged:

1. **Counts:** audit `08` (60 of 62 open) vs audit `04` §3
   (58–59 after note treatment) — reconciled by the R1B accounting
   method (see `02`). Audit `07` §4 / `08` (17 module pages) vs audit
   `01`/`06` (16) — 16 is correct (SUP-03).
2. **AM-30:** audit `04` treated the C++ form as a "gloss artefact";
   the primary S24 example shows three equivalent forms (SUP-01).
3. **F002 scope:** audit `07` §1 omits `14` from the F002 correction
   list although `06`/`02`/`05` identify it as affected (SUP-04).
