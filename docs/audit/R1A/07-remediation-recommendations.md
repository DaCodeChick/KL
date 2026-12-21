# 07 — Remediation Recommendations

All corrections below are **documentation corrections only**,
to be applied to the Phase R1 research documents. No change to
the historical corpus, no new source research, no acceptance,
specification reconciliation, requirements baselining, design,
or implementation is recommended or implied. Remediation
requires explicit owner authorization and, after application,
independent re-verification of the corrected passages.

## 1. Corrections required before Phase R1 acceptance (MAJOR)

| Finding | Correction |
|---|---|
| R1A-F001 | Delete the "lowercase is the later generation (S26, dated example)" inference (`04` §2) and the "prefer the newer generation (lowercase …)" preference (`15` §H.2). State that no chronology between syntax forms is established. |
| R1A-F002 | Record S08's Multi-Value Switch and Action Switch examples as switch-syntax evidence in `09` §5 and `04` §7 (proposal/pattern status preserved); note `default;` (S08) vs `default:` (S23); extend AM-50 with R1A-NA01. |

## 2. Corrections (MINOR / INFORMATIONAL)

| Finding | Correction |
|---|---|
| R1A-F003 | MURL 38 signatures; MArray 51 contents anchors — in `01`, `12`, `16`. |
| R1A-F004 | `02` §6: 16 to-be-added pages; 24 of 47 linked targets present (25 HTML files including S10). |
| R1A-F005 | `05` §2.1 and AM-31: TBool table cells are size 1 / min 0 / max 1; keep the prose-vs-table tension, remove the "10" evidence. |
| R1A-F006 | `03` §5.4: character-name listing is 265 entries. |
| R1A-F007 | Record `MText.Set` as DOCUMENTED via S12 (`Ref[ReadOnly[TText]]` source) in `12` §2 and `14` §2.1. |
| R1A-F008 | Note S18's mixed-generation usage (`cmd Test1` alongside `Command TestPtrs`) in `04` §2, AM-05, `14` §4. |
| R1A-F009 | Record S25's "(and with 32-bit overflow checking)" for upgraded variables in `05` §7 / `07` §5; restate AM-36 as PARTIALLY DOCUMENTED. |
| R1A-F010 | Fix the five cross-references (S25 `@` TO DO; S20→AM-04; remove S08 `translate` mention; `10` §7 pointer table; S02 in `08` §6/`04` §2). Qualify `16` §3's verification claim. |
| R1A-F011 | Five `cmd` blocks; `Initialize` lines 6–135 (`14` §1, `07` §8). |
| R1A-F012 | Reconcile `15` header with §H.4 (AM-19/AM-30/AM-38 as evidence-status notes); recompute the open count; merge/cross-link AM-54 into AM-10. |
| R1A-F013 | Record `inc` (S06) in `08` §4; add register entry R1A-NA02. |
| R1A-F019 | Narrow AM-24 to alias-vs-case-insensitivity, citing documented full/shortcut pairs (S25, S08, S07). |
| R1A-F020 | Distinguish Wayback playback assets from the one original image (`op-pref-form.gif`) in `01` §1 and AM-62; correct the MFile/`MFileSys` parenthetical in `01` §4. |
| R1A-F014 | Record S14's unit definitions in one place (or state `01` §2 is the sole record); fix `16` §1/§2 pointers. |
| R1A-F015 | Add `Load`/`Store` pointer parameter types and `UIntToPtr` default `Ptr[TAny]` to `10` §7. |
| R1A-F016 | Extend `13` §7's `#` inventory (pointer symbols, `#1`/`#2` labels, S25 TO DO). |
| R1A-F017 | No correction needed; `03` §2 of this audit records the independent recomputation (4149). |
| R1A-F018 | Note S21's target list precedes the `OLD INFO` banner in `10` §3. |
| R1A-F021 | Add S20's command-local-only subset restriction to `10` §6. |

## 3. New register entries to add (on remediation)

- **R1A-NA01** — `default;` vs `default:` and stacked-case
  fall-through (extends AM-50).
- **R1A-NA02** — `inc` vs `incr`/`Increment` (S06 vs S25).
- **R1A-NA03** — within-page generation coexistence (S18).
- **R1A-NA04** — `GetSize` on text: bytes vs characters
  (sharpens AM-41).

## 4. Items explicitly NOT recommended

- No recovery, reconstruction, or retrieval of absent sources
  (Function Implementations, Configurations, 588 HCLibDoc
  detail pages, 17 module pages) is recommended by this audit.
  Whether to seek them is an owner decision, not an audit
  finding.
- No canonical syntax generation is selected, and no ambiguity
  is resolved. AM-01–AM-62 remain as the research states them,
  subject to the corrections above.
- No architecture, design, or implementation work follows from
  this audit.

## 5. Re-verification required after remediation

After the owner authorizes and applies §§1–3, an independent
re-verification pass should confirm: (a) the two MAJOR
corrections are applied and no other passage depends on the
withdrawn chronology or the S23-only switch claim; (b) the
AM-31/AM-36/AM-50/AM-24 restatements match primary evidence;
(c) the counts in `01`/`02`/`12`/`16` agree. Phase R1
acceptance, if pursued, should follow that re-verification —
not this audit alone.
