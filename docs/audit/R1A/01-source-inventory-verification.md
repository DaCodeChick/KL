# 01 — Source Inventory Verification

**Method:** independent `find` of `~/Documents/GitHub/KL-old/ref/`;
Wayback timestamps and original URLs parsed from each HTML file's
embedded Wayback banner; sizes from the filesystem; anchor/table
counts recomputed by script from the HTML. The research's inventory
(`01-source-inventory.md`) was compared only after this independent
pass.

## 1. Counts — CONFIRMED

| Claim (research) | Independent verification | Status |
|---|---|---|
| 26 files discovered | `find` → 26 files: 25 `.html` + 1 `.kl` | **Confirmed** |
| Directories `ref/` and `ref/examples/` only | `find -type d` → exactly these two | **Confirmed** |
| 17 research documents, ~23,000 words | 17 files `00`–`16`; `wc -w` total 23,124 | **Confirmed** |
| S22: 588 non-toolbar entries → 588 absent detail pages | 588 anchors with `/HCLibDoc/html/` hrefs; 588 **unique** hrefs, 0 duplicates; none present in corpus | **Confirmed** |
| S22: 58 top-level entries (22 classes, 12 structures, 20 enumerations, 2 delegates, + License, + KLStdLib Namespace) | Tree-depth parse: depth ≤ 4 → 58 entries, breakdown exactly as stated | **Confirmed** |
| S22: ~456 methods, 38 constructors, 36 fields | Suffix counts over the 588: Method 456, Constructor 38, Field 36 | **Confirmed** |
| Unique anchor *texts* in S22 | 502 distinct texts (86 duplicates are overloads, e.g. five `IsEmpty Method`) — research does not claim otherwise | Confirmed (clarification) |
| S26: 267 lines, only `.kl` file | `wc -l` → 267; single `.kl` in corpus | **Confirmed** |
| All 26 examined by research | Research documents carry findings for all 26; this audit independently re-examined all 26 | **Confirmed** |

The 588 figure is therefore verified as a count of **unique link
targets**, not merely navigation entries — the distinction the
assignment required. It is not a count of distinct *documents* in any
stronger sense (detail pages are absent), and the research correctly
states it as absent `.htm` detail pages.

## 2. Per-file provenance — CONFIRMED, with two inventory slips

All 25 HTML original URLs and capture dates in research `01` §2 match
the Wayback banners embedded in the files exactly (e.g. S01
`arith-overflow.html` 2009-03-04; S10 `docs/` 2008-11-21; S22
`HCLibDoc/` 2009-01-05; S26 local, no URL). File sizes match the
filesystem for every row. Source IDs S01–S26 are alphabetical by file
name and are used consistently across the research corpus (verified by
grep: all 26 IDs used, none invented).

Two slips in the inventory's *characterisations* (findings, not
provenance errors). The sub-IDs F010a/F010b here correspond to
items 1–2 of consolidated finding R1A-F010 in `06`.

- **R1A-F010a:** S03's row attributes the `@` output-shortcut TO DO
  to `Command Implementations.html`. The TO DO is in **S25**
  (`Variables.html`, "Shortcuts" section). Research `04` §4, `08`
  §3.3, and `15` AM-27 correctly cite S25; only `01` §2 (S03 row)
  and `16` §1 (S03 residual gap) misattribute it.
- **R1A-F010b:** S20's row cites AM-03; reference subsets are AM-04
  (AM-03 is the reference-model generation question). S08's row
  mentions a "`translate` cross-ref" — `Flow Control.html` contains
  no mention of `translate` (verified by grep); translate is S23.

## 3. Completeness of individual sources

Independently confirmed characterisations:

- **Complete as written:** S01, S03, S05, S07, S09, S11, S12, S14,
  S17, S18, S24, S25 (self-contained bodies; TO DO markers noted
  where present).
- **Substantially complete except:** S08 (`Switch` section is
  literally `**** MORE INFO TO BE WRITTEN ****` — but see §5 below:
  S08 does contain switch syntax in its multi-value/action sections);
  S19 (instance creation and dot-access are `***** TO DO *****`).
- **Partial:** S15 (contents list of 45 commands; detailed body for
  only `Create`, `Append`, `AppendChar`, `AppendInt`); S13 (51
  contents entries; detailed body for only 7 `MNumArray::*`
  commands). **Counts corrected:** research says "~55" for S13 and
  "42" for S16 — see §4.
- **Contents list only:** S16 (MURL, 38 signatures, no body).
- **Self-marked obsolete / superseded-intent:** S21 (`OLD INFO TO
  UPDATE` banner; body is the KRE object-reference model), S20
  (header TO DO to replace subsets with iterators / slice storage
  method).
- **Self-marked unfinished:** S23 (`******* TO DO: IMPROVE THIS
  PAGE *******`).
- **Index only:** S10 (22 core links + HCLibDoc + 3 module links +
  16 to-be-added + 5 third-party), S22.

Research `01` §2's completeness column is accurate except for the
counts in §4 and the two cross-reference slips in §2.

## 4. Quantitative corrections

| Item | Research claim | Independent count | Finding |
|---|---|---|---|
| S10 "to be added" module pages | 17 (`02` §6) | **16** (MGUI … MBinDataMaker) | R1A-F004 |
| S10 linked targets existing in corpus | "Only 25 of those 47" (`02` §6) | 47 links in S10; **24** targets present (20 core + 3 modules + HCLibDoc index). 25 is the count of HTML files in the corpus, which includes S10 itself | R1A-F004 |
| MArray contents list | "~55 commands" (`01` S13, `16` S13) | **51** command anchors (53 incl. Description/Ordinals) | R1A-F003 |
| MURL contents list | 42 signatures (`01` S16, `12` §4) | **38** signatures | R1A-F003 |
| MText contents list | "~45" (`01` S15, `12` §2) | **45** (46 incl. Description) | Confirmed |
| S12 character-name listing | "~230 entries" (`03` §5.4) | **265** data rows in the Character Name Listing table | R1A-F006 |
| S12 literal-character listing | not counted by research | 89 data rows | Informational |

The MURL/MArray overcounts appear to come from counting toolbar
anchors or raw `<a>` tags rather than contents anchors. They do not
affect any semantic finding, but they repeat across `01`, `12`, and
`16`, so the correction must be applied in all three.

## 5. Missing companion assets and linked pages

- **Absent from corpus, verified:** `func-impls.html` (Function
  Implementations) and `configurations.html` (Configurations), both
  linked from S10; all 16 to-be-added module pages and all 5
  third-party pages (only the S10 descriptions survive); all 588
  HCLibDoc detail pages. **Confirmed** (research `01` §4, `12` §1).
- **Images:** the only original (non-Wayback) image reference in the
  corpus is S17's `./Operator Precedence_files/op-pref-form.gif`
  (100×60), whose `*_files/` directory is absent. Its content is
  genuinely unrecoverable from the corpus. **Confirmed** (AM-62).
- **Nuance (R1A-F020):** the other `*_files/` references (athena.js,
  wombat.js, banner CSS, toolbar icons, …) are **Wayback playback
  assets**, not original Haxial companion files. Research `01` §1
  calls them "companion directories" without distinguishing this;
  AM-62's wording should be narrowed to the one original image.
- **MFile provenance (R1A-F020):** `MFile` is **not** in S10's
  to-be-added list (that list has `MFileSys`). Research `01` §4's
  parenthetical "(MCLI and MFile behaviour appear only in S26)"
  conflates the two; only MCLI is an announced-but-absent module,
  MFile is simply undocumented anywhere except S26. The substantive
  point (example-only) is correct.

## 6. Historical example provenance

`examples/ExampleProgram.kl` is the sole example program. No URL,
date, or authorship metadata exists in the file or corpus; the
research correctly treats it as an undated local example and labels
all its evidence EXAMPLE-SUPPORTED. The research's statement in
`04` §2 that the lowercase generation is later "because S26 [is a]
dated example" is incorrect — S26 is undated (R1A-F001). The file
contains five `cmd` blocks (not four; R1A-F011) and a self-admitted
bug note (`AppendDecInt` "not working currently") plus a
commented-out file-creation block — both correctly recorded.

## 7. Inventory verdict

The research inventory is **substantially reliable**: counts,
provenance, URLs, capture dates, sizes, and completeness
characterisations are confirmed for all 26 sources, and the 588
figure survives independent recomputation as unique link targets.
The defects are the four count errors in §4, two cross-reference
slips, and two provenance nuances — none invalidates the inventory's
use. **Confirmed with minor corrections required.**
