# 02 — Research Document Audit (all 17 Phase R1 deliverables)

Each document was audited against primary evidence. "Confirmed" means
the document's substantive claims were independently verified;
findings are cross-referenced to `06-consolidated-findings.md`.

## 00 — Research Index

**Assessment: Confirmed, with one inherited count error.**
Authority hierarchy, AM-01 resolution handling, evidence-class
definitions, and the S01–S26 table are correct. Headline findings 1–7
were each re-verified (command model S09/S03; prefix + left-to-right
S07/S17; overflow-as-error S01; type expressions S24; references vs
pointers S24/S18 with two generations S21/S20; error unwinding S06;
corpus incompleteness). §5/§7 are accurate. The §6 statement that
"S10 lists 22 core … plus 17 module pages" repeats R1A-F004 (16, not
17). No other defect found. *Status: Confirmed (minor correction).*

## 01 — Source Inventory

**Assessment: Confirmed in substance; minor slips.**
Provenance (URLs, dates, sizes), completeness characterisations, the
S22 analysis (588/58/456/38/36 all recomputed and confirmed), and the
linked-but-absent table are correct. Defects: `@` TO DO attributed to
S03 instead of S25; S20 cited as AM-03 instead of AM-04; S08
"translate cross-ref" (none exists); MArray "~55" and MURL "42"
counts (R1A-F003); `*_files/` described as companion directories
without noting most are Wayback playback assets (R1A-F020); MFile
conflated with announced modules (R1A-F020). *Status: Partially
Confirmed — corrections required, inventory remains usable.*

## 02 — Language Overview

**Assessment: Confirmed, with one count error.**
Philosophy, audience, central command-invocation model, distinct
enders rationale (verified in S03 "Rationale for Ending Commands"),
design claims correctly labelled as author claims, S04 correctly
kept as opinion only, and the "what KL is not" list (no `string`, no
import mechanism — grep-verified) are all supported. The only
defect is §6: "17 module pages 'to be added' … Only 25 of those 47
linked targets exist" — 16 and 24 respectively (R1A-F004). §5's
claim that measurement units are recorded in `02` §5 is false
(R1A-F014). *Status: Confirmed (minor corrections).*

## 03 — Lexical Structure

**Assessment: Confirmed, with one count error and one extraction
artefact avoided.**
Whitespace, names, symbol operators, comment forms (including the
unsettled `{ }` TO DO in S09), and all literal rules were verified
against S09/S11/S12/S25, including the sign-vs-operator whitespace
rule, multi-character packing order, configured-text forms, and the
blank grave-accent name cell (confirmed in the raw HTML tables of
both S11 and S12). Defect: character-name listing count "~230" —
actual 265 (R1A-F006). The document's refusal to re-type the S12
tables was sound. *Status: Confirmed (minor correction).*

## 04 — Syntax and Grammar

**Assessment: Partially Confirmed — one MAJOR defect.**
The descriptive inventory of documented shapes (definitions,
sections, parameter forms, function-expression syntax, literals) is
faithful and appropriately refuses to define a grammar. Two defects:
(1) **R1A-F001 (MAJOR):** the inference that lowercase syntax is the
later generation "(S26, dated example)" — S26 is undated, and
capture dates do not establish revision order (lowercase S03/S09/S25
were captured 2008-06-05, capitalised S02/S18 on 2009-01-05; capture
date ≠ revision date, as the research itself warns in `01` §5).
(2) **R1A-F002 (MAJOR):** §7's claim that S23 is "the only switch
evidence" — S08's Multi-Value Switch and Action Switch sections give
`switch`/`case`/`default;`/`eswitch` examples (with `default;`, no
colon, vs S23's `default:`). §2 also omits S18's lowercase `cmd
Test1` example (R1A-F008). *Status: Partially Confirmed — MAJOR
corrections required.*

## 05 — Type System

**Assessment: Partially Confirmed — one transcription error.**
The type-expression function table, storage methods, text formats,
`TAny`, conversions gap, and silent-upgrading account are all
verified against S24/S25/S19. Defect: **R1A-F005** — §2.1 and AM-31
claim the `TBool` size cell reads "10" (ambiguous artefact). The raw
HTML table has three separate cells: size `1`, min `0`, max `1`.
The research's governing conclusion (prose: size not precisely
defined; use `TBool8` for exact size) remains correct, but the
stated evidence for the anomaly is an extraction artefact, not a
source anomaly. §7 also omits S25's explicit "(and with 32-bit
overflow checking)" for an upgraded variable (R1A-F009). *Status:
Partially Confirmed — corrections required.*

## 06 — Expressions and Operators

**Assessment: Confirmed, with one cross-reference slip.**
The expression model, notation forms, symbol table (all 30 symbols
verified against S07), function catalogue, `Checked`/`Unchecked`,
and the overflow/circular-add account are faithful; AMBIGUOUS/
UNDOCUMENTED flags for variadic comparisons, laziness, `Sub`/`Div`
fold wording, and `MulDiv` precision are all appropriate. The S26
4149 example was **independently recomputed and confirmed** (see
`03` §2) — the research's caveat that it did not recompute is
honest but now superseded. Defect: §6 points to "`10` §3 for the
pointer function table" — the table is in `10` §7 (R1A-F010).
*Status: Confirmed (minor correction).*

## 07 — Declarations and Scope

**Assessment: Confirmed, with minor slips.**
Declaration forms, naming rules, scope (usable from `var` to end of
implementation), pre-initialisation, silent upgrading, `set` /
assignment shortcuts, and the single `enum` example are verified
against S25/S03/S19/S06/S08. The inferred shared parameter/local
namespace is correctly flagged as INFERRED (AM-42). Defects: §8
says "four `cmd` blocks" — S26 has five (R1A-F011); §5 omits the
32-bit-overflow-checking detail (R1A-F009). *Status: Confirmed
(minor corrections).*

## 08 — Commands and Functions

**Assessment: Confirmed.**
Command/function distinction, parameter directions and
reference-parameter semantics (verified in detail against S03),
omission, named invocation, command/function references with
`Stub` and `Invoke` (S02), and the built-in command inventory are
all supported. The document correctly refuses to state a
lowercase `Stub`/`Function` form. One omission: the `inc`
spelling used in S06's retry example is not recorded anywhere
(R1A-F013) — this document's §4 list records only `incr`/`decr`
from S25. *Status: Confirmed (minor omission).*

## 09 — Control Flow

**Assessment: Partially Confirmed — one MAJOR defect.**
`if`/`elif`/`else`, `goto`/`loc`, `repeat`/`break`/`continue`
(count evaluated once; unsigned typecast), conditional gotos, and
`translate` are verified against S08/S23. Defect: **R1A-F002
(MAJOR)** — §5 states "S23 gives the only switch syntax". S08
contains switch syntax in its Multi-Value Switch and Action Switch
sections (including `default;` without colon and stacked cases),
which the research does not record as switch evidence. The
document correctly calls multi-value switch a proposal and the
S08 `Switch` heading unwritten, but the "only" claim is false and
the `default;`/`default:` discrepancy is missed. *Status:
Partially Confirmed — MAJOR correction required.*

## 10 — Memory and References

**Assessment: Confirmed, with two omissions.**
Automatic management, boxed/unboxed records, the two-generation
contradiction (correctly grounded in S21/S20 self-markings, not
dates), subsets, and the pointer model (functions, commands,
`Load`/`Store`, endian/alignment) are verified. Omissions:
`Load`/`Store` pointer parameter types (`Ptr[ReadOnly[TAny]]` /
`Ptr[TAny]`) and `UIntToPtr`'s optional second operand (default
`Ptr[TAny]`) are not recorded (R1A-F015, informational). The
reference-target list is cited to S21, whose list in fact precedes
the `OLD INFO` banner; the research's AMBIGUOUS treatment is
defensible but the nuance is unrecorded (R1A-F018). *Status:
Confirmed (informational corrections).*

## 11 — Error Management

**Assessment: Confirmed.**
Error objects, `ErrorResponse` unwinding, `ContinueError` /
`CancelError`, optional parameters, `Finally` mutual exclusivity,
error-type number format, safety levels, and overflow-as-error are
verified against S06/S01. The AM-57 ambiguity (S01 "remainder of
the command" vs S06 implementation-level skipping) is correctly
flagged. *Status: Confirmed. No findings.*

## 12 — Runtime and Standard Modules

**Assessment: Partially Confirmed — count errors and one omission.**
The announced-module catalogue, MText/MArray partial-documentation
account, MURL contents-only characterisation, HCLibDoc index
analysis, MError, and example-only MCLI/MFile are verified. Defects:
(1) **R1A-F003:** MURL "42 signatures" (actual 38) and MArray
"~55" (actual 51) — the listed names themselves are correct, only
the counts are wrong. (2) **R1A-F007:** `MText.Set` is documented
in **S12** (destination/source semantics; second parameter
`Ref[ReadOnly[TText]]`, compatible with quoted text) — §2 treats
`Set` as contents-list only and `14` §2.1 treats S26's `Set` usage
as example-only. *Status: Partially Confirmed — corrections
required.*

## 13 — Compiler Behavior

**Assessment: Confirmed, with one incomplete inventory.**
Output model, safety checks, compile-time requirements, compiler
freedoms, diagnostics, entry point, and the "no directives"
conclusion are verified. §7's `#` inventory is incomplete (`==#`
pointer symbols, `#1`/`#2` temporary labels in S17, and S25's TO DO
suggesting `#` as a future `@` replacement are not mentioned) —
conclusion unaffected (R1A-F016, informational). *Status:
Confirmed (informational correction).*

## 14 — Historical Examples

**Assessment: Confirmed in substance; minor errors.**
The section-by-section analysis of S26 is faithful (declarations,
text/array usage, outputs, arithmetic examples, number styles,
control flow, MURL/MFile), and the "things S26 does not show"
list is correct. Defects: "All four `cmd` blocks" (five) and
"lines 4–131" for `Initialize` (actual 6–135) (R1A-F011); the
S23 switch examples are called "EXAMPLE-SUPPORTED only" while the
parallel S08 switch examples are not listed (R1A-F002); S26's
`MText.Set` is called example-only, missing S12's documentation
(R1A-F007). *Status: Confirmed (minor corrections).*

## 15 — Ambiguity Register

**Assessment: Partially Confirmed — 60 of 62 entries sound; two
entries defective, one internal inconsistency.**
AM-01 correctly preserves owner resolution. AM-02–AM-61 are
generally well-sourced and appropriately classified; the audit's
per-entry verdicts are in `04-ambiguity-register-audit.md`. Defects:
(1) **R1A-F005:** AM-31's premise (size cell "10") is an extraction
artefact. (2) **R1A-F012:** the header ("All entries are open
except AM-01") contradicts §H.4 (AM-19/AM-38 "are not open
questions"); AM-10/AM-54 are duplicative. (3) **R1A-F001:**
§H.2's "prefer the newer generation (lowercase …)" rests on the
unsupported chronology. (4) AM-36 overstates ambiguity (R1A-F009);
AM-24 is wider than the evidence requires (R1A-F019). *Status:
Partially Confirmed — corrections required; register remains the
correct structure for the open questions.*

## 16 — Research Coverage Matrix

**Assessment: Partially Confirmed — coverage claims overstate two
sources.**
The source-by-source table is broadly accurate, but: S14 is claimed
recorded in `03` §5 / `02` §5 / `12` §1 — none of these contains
measurement-unit definitions (R1A-F014); S02 is claimed recorded
in `07` §7 (enumerations) — wrong section (R1A-F010); S13/S16
counts repeat R1A-F003; S03's residual gap repeats the `@`
misattribution (R1A-F010); §3's claim that all cross-references
were grep-verified is not borne out by the slips above (the AM/S
*existence* check itself is correct: all AM-01–AM-62 and S01–S26
cited exist). *Status: Partially Confirmed — corrections required.*

## Summary table

| Doc | Audit status | Findings |
|---|---|---|
| 00 | Confirmed (minor) | F004 |
| 01 | Partially Confirmed | F003, F010, F020 |
| 02 | Confirmed (minor) | F004, F014 |
| 03 | Confirmed (minor) | F006 |
| 04 | Partially Confirmed | **F001 (MAJOR)**, **F002 (MAJOR)**, F008 |
| 05 | Partially Confirmed | F005, F009 |
| 06 | Confirmed (minor) | F010, F017 (info) |
| 07 | Confirmed (minor) | F009, F011 |
| 08 | Confirmed (minor) | F013 |
| 09 | Partially Confirmed | **F002 (MAJOR)** |
| 10 | Confirmed (info) | F015, F018 |
| 11 | Confirmed | — |
| 12 | Partially Confirmed | F003, F007 |
| 13 | Confirmed (info) | F016 |
| 14 | Confirmed (minor) | F002, F007, F011 |
| 15 | Partially Confirmed | F001, F005, F009, F012, F019 |
| 16 | Partially Confirmed | F003, F010, F014 |
