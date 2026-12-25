# 15 — Ambiguity Register

**Accounting (exclusive; see also `remediation/02`):** 63 entries
(AM-01…AM-63), in four mutually exclusive resolution dispositions —
**Fully resolved: 2** (AM-01 by owner authority; AM-30 by primary
evidence); **Partially resolved: 5** (AM-19, AM-24, AM-31, AM-36, AM-41
— part documented, residual question open; partial evidence is
labelled at sub-claim level in the topical documents, per `00` §3, not
with a separate evidence class); **Unresolved: 55**; **Merged: 1**
(AM-54, merged into AM-10 and not counted as a distinct question).
Distinct historical questions: 62 (63 − 1 merged); distinct questions
with residual openness: 60 (55 unresolved + 5 partially resolved).
*Evidence classification vs disposition:* the Status column records
the entry's historical evidence class for most entries
(UNDOCUMENTED/AMBIGUOUS/CONTRADICTORY/INFERRED); for the seven
RESOLVED/PARTIALLY RESOLVED entries it records the resolution
disposition instead. AM-54's Status token is an evidence class
(UNDOCUMENTED) while its disposition is Merged — the exclusive
counts above are derived from the Status tokens plus this single
merge rule, not from the Status column alone. Nothing here is
resolved by inference from other languages. A later specification
phase must either resolve each remaining entry from new primary
evidence or make an explicit, recorded decision — it must not
silently adopt one reading.

## A. Corpus / provenance

| ID | Question | Sources | Status |
|---|---|---|---|
| AM-01 | Briefed path `KL-old/refs` does not exist; singular `KL-old/ref/` was used as the intended corpus. Was a different `refs` corpus intended? | Brief vs directory listing; project-owner confirmation, 2026-12-20 | **RESOLVED** — owner confirms `~/Documents/GitHub/KL-old/ref/` is the correct and authorized historical reference corpus; the original `refs/` path was a typographical error. All existing source-access restrictions remain in effect. |
| AM-62 | S17's `Operator Precedence_files/op-pref-form.gif` is absent; one precedence-form image is unrecoverable. (Other `*_files/` references are Wayback playback assets, not original Haxial files.) | S17, `01` §1 | **UNDOCUMENTED** (lost evidence). |

## B. Lexical / syntax

| ID | Question | Sources | Status |
|---|---|---|---|
| AM-02 | Are `{ }` comments still legal, or were they removed for `/* */` + `//` as the TO DO proposes? | S09 | **AMBIGUOUS** (unsettled at capture). |
| AM-16 | Is there a reserved-keyword set distinct from command names? | No list anywhere | **UNDOCUMENTED**. |
| AM-17 | Does the first-character rule (lowercase/`_`, no digit) apply to all names or only variables/locations? Capitalised commands/types/records coexist. | S09 vs S25/S08/S19/S03 | **AMBIGUOUS**. |
| AM-18 | Maximum name length: documented only as "within 63 to 255". | S25 | **UNDOCUMENTED** (exact value). |
| AM-19 | Sign-vs-operator whitespace rule (`-3` vs `- 3`, `9-1`) — precise tokenisation, and interaction with `++`/`--` and `**`. | S11, S07, S25 | **PARTIALLY RESOLVED** — rule documented in examples; general tokenisation **AMBIGUOUS**. |
| AM-20 | Does `//` act as a word separator, and may it appear mid-command before `;`? | S09 | **UNDOCUMENTED**. |
| AM-21 | Which floating-point type does a fractional/scientific literal take? | S11, S25 | **UNDOCUMENTED**. |
| AM-22 | Grave accent U+0060: forbidden literally, but its name cell is blank in both forbidden lists and no name exists in the character-name listing. | S11, S12 | **UNDOCUMENTED** (name missing). |
| AM-23 | Can a text configuration (`~~"…"`) be reset to the default normal form? | S12 | **UNDOCUMENTED**. |
| AM-24 | Paired full/shortcut spellings are documented (S25 `Set`/`set`, `Increment`/`incr`; S08 `If`/`if` etc. — "either the full name or the shortcut name"; S07 `True`/`true`, `Null`/`null`). Residual: are pairs distinct registered names or case-insensitive aliases? | S25, S08, S07, S09 | **PARTIALLY RESOLVED** — pairs documented; alias mechanism **UNDOCUMENTED**. |
| AM-26 | Named-parameter `name: value` — interaction with expressions, `:` in other contexts. | S03 | **UNDOCUMENTED**. |
| AM-27 | `@output` shortcut (`TestCommand 123, @pizzaNum;`) — TO DO in S25; available or not? | S25 | **UNDOCUMENTED** (proposed). |
| AM-28 | Unary no-bracket function binding/chaining beyond `Not Equal[a,b]` examples. | S07 | **UNDOCUMENTED**. |
| AM-29 | No formal grammar exists. What counts as compile-time-determinable (initial values, type expressions, `aso`)? | All | **UNDOCUMENTED** — grammar to be reconstructed in a later phase, not assumed. |
| AM-05 | Two syntax generations: lowercase `cmd`/`prm`/`var`/`ecmd` (S03, S25, S26) vs capitalised `Command`/`Parameter`/`Variable`/`EndCommand` (S02; also S18, which is mixed — lowercase `cmd Test1` on the same page). Aliases? Revisions? Which is canonical? No chronology is established (S26 is undated; capture dates are not revision dates). | S02, S03, S18, S25, S26 | **CONTRADICTORY / AMBIGUOUS**. |
| AM-07 | Qualification: `.` (S09, S26) vs `::` (S15, S13 bodies). Module name: `MArray` (S10, S13 TOC, S26) vs `MNumArray` (S13 body). Command names: `Append`/`Set`/`Get` (S13 body) vs `AppendItem`/`SetItem`/`GetItem` (S13 TOC, S26). | S09, S13, S15, S26 | **CONTRADICTORY / AMBIGUOUS**. |
| AM-42 | Declaration placement rules; do parameters and locals share one namespace? May `var` appear after statements (S26 implies yes)? | S25, S03, S26 | **UNDOCUMENTED** (placement); **INFERRED** (shared namespace). |
| AM-44 | Does an unqualified name resolve to a command in the same module? | S03 (qualified), S08/S26 (bare builtins) | **UNDOCUMENTED**. |
| AM-45 | Forward references: deferred for tuples (S19); general rules for commands/records? | S19 | **UNDOCUMENTED** beyond tuples. |

## C. Types

| ID | Question | Sources | Status |
|---|---|---|---|
| AM-31 | S25 table gives `TBool` size 1 (min 0, max 1); prose says size is not precisely defined (may be 8/32 bits in practice; `TBool8` is the precise form). Effective size when `TBool8` is not used? | S25 | **PARTIALLY RESOLVED** — both statements documented; effective size **AMBIGUOUS**. |
| AM-32 | Default text format is "usually UTF8". Is it guaranteed? | S24 | **AMBIGUOUS**. |
| AM-34 | Are storage methods enforced at compile time or only by runtime errors (e.g. Constant Size overflow)? | S24 | **UNDOCUMENTED**. |
| AM-35 | General conversion rules (integer sizes/signedness, int↔float, text↔number, boolean); what "compatible" parameters means (S02/S03). | S07, S13, S08 | **UNDOCUMENTED**. |
| AM-36 | Silent upgrading (S25) vs overflow checking width (S01). S25 states an upgraded `TUInt8` may be a `TUInt32` "with 32-bit overflow checking". Residual: upgrading is permitted, not guaranteed — is checking at the declared width when not upgraded, and for other widths? | S25, S01 | **PARTIALLY RESOLVED** — upgraded-width checking documented; non-upgrade case **UNDOCUMENTED**. |
| AM-33 | `TAny` runtime-check functions (unnamed); reference comparison catalogue; `EqualNull` used but never defined. | S24, S07, S18 | **UNDOCUMENTED**. |
| AM-25 | `enum` semantics: auto-numbering? type vs named constants? conversion? Only one example exists. | S06 | **UNDOCUMENTED** beyond example. |
| AM-30 | S24 gives `Mul[Add[6,3],2]` as prefix, KL shortcut `6+3*2`, and C++ `(6+3)*2`, all meaning 18. Are these equivalent? | S24, S07/S17 (left-to-right) | **RESOLVED** — equivalent in their respective contexts: KL evaluates `6+3*2` left-to-right as `(6+3)*2`; the C++ parentheses preserve that order under C++ precedence. No error or artefact. |
| AM-46 | May a reference variable be initialised to a non-null constant? | S21 (old: only `null`) vs S19/S26 | **UNDOCUMENTED**. |
| AM-54 | **Merged into AM-10** (retained for history): how are `UnchangingSize` and unnullable-ref attributes supplied at record-instance creation? | S19 | **UNDOCUMENTED** (evidence class) — disposition: **Merged** into AM-10; counted under AM-10, not as a distinct question. |
| AM-10 | Record-instance creation command and dot-attribute access rules — both `***** TO DO *****`. Includes AM-54's sub-question: how are `UnchangingSize` and unnullable-ref attributes supplied at creation? | S19 | **UNDOCUMENTED**. |

## D. Expressions / arithmetic

| ID | Question | Sources | Status |
|---|---|---|---|
| AM-12 | `Checked`/`Unchecked`: which functions are checkable? What does unchecked do (wrap/truncate)? Is "circular add" the only circular operation, and what is its syntax/name? | S07, S01 | **UNDOCUMENTED**. |
| AM-13 | Division by zero, modulo sign rules, negative-division rounding, `Power` domain, floating-point NaN/±∞/subnormals/rounding mode, shift overflow, `MulDiv` precision, `InvSign[0]`, `RndToInt` ties. | S07, S11, S25 | **UNDOCUMENTED**. |
| AM-37 | Infix re-bracketing to "minimally-bracketed form" (S07) — does rearrangement preserve overflow/error behaviour? | S07 | **UNDOCUMENTED**. |
| AM-38 | Functions without a symbol: determined by omission from S07's table (`InvSign`, `Clamp`, `If`, …). | S07 | **INFERRED** (by omission). |
| AM-39 | `If[cond,t,f]` laziness; `And`/`Or` short-circuiting; operand evaluation order in prefix form. | S07 | **UNDOCUMENTED**. |
| AM-40 | Variadic comparisons: does `Less[a,b,c]` mean `a<b`, `b<c`, or a chain? | S07 | **AMBIGUOUS**. |
| AM-41 | `IsEmpty`/`GetSize`/`GetCount`/`GetMax*` — applicable types and units. S24: storage-method text sizes are bytes; S18: `GetTargetSize` is bytes ("same as `GetSize[TargetOf[p]]`"). S26 (lines 250–257) uses the module command `MText.GetSize urlText, lastSlashOffset;` as the offset for `MText.Truncate urlText, lastSlashOffset;` — module-command evidence, distinct from the intrinsic `GetSize` function, and S07 states no unit for the intrinsic function. Residual: is `GetSize` on text itself bytes or characters, and which types apply? No unit is inferred for any text-size operation from these sources. | S07, S24, S18, S26 | **PARTIALLY RESOLVED** — byte-unit evidence for storage/`GetTargetSize`; `GetSize` on text **AMBIGUOUS**, applicability **UNDOCUMENTED**. |

## E. Commands / functions / control flow

| ID | Question | Sources | Status |
|---|---|---|---|
| AM-09 | Function Implementations page absent. Definition syntax, return semantics, parameter handling (beyond S02's `Function … Return … EndFunction`). | S10, S02 | **UNDOCUMENTED**. |
| AM-47 | Variadic commands? Minimum/maximum parameter counts on invocation? | S07 (functions only) | **UNDOCUMENTED**. |
| AM-48 | Recursion? Explicit return from a command implementation? | — | **UNDOCUMENTED**. |
| AM-43 | Are `src*`/`dst*`/`sd*` parameter-naming conventions enforced (read-only/write-only targets)? | S03 | **UNDOCUMENTED** (convention only). |
| AM-49 | May `goto` jump into/out of `if`/`repeat` sections or over `var` declarations? | S08 | **UNDOCUMENTED**. |
| AM-50 | `switch` semantics. S08's `Switch` heading is unwritten, but its Multi-Value/Action Switch sections give syntax (`default;` no colon, nested, multi-value, stacked cases); S23 gives `default:` (colon) and range cases. Residual: fall-through vs grouping for stacked cases, `default` required?, expression values?, case exclusivity? | S08, S23 | **UNDOCUMENTED / PROPOSED** (syntax documented in two differing forms; semantics open). |
| AM-51 | `translate`: multi-value `aso 2 5 7, 20;` vs `aso (2,5,7), 20;` — page itself undecided; page is TO DO. | S23 | **AMBIGUOUS**. |
| AM-63 | `inc` spelling: S06's retry example uses `inc retryCount;`; S25 documents only `Increment`/`incr`. Third spelling or example error? | S06, S25 | **UNDOCUMENTED**. |
| AM-15 | Entry point (`SetInitCmd` — S26 only), `import`/`include`/`use`/linking, top-level rules, file-extension rules. | S26, S10 | **UNDOCUMENTED**. |

## F. Memory / references / pointers

| ID | Question | Sources | Status |
|---|---|---|---|
| AM-03 | Reference model: S21 declares object references removed; its body is the old KRE model. Which parts of S21's target list survive? | S21, S24, S19 | **CONTRADICTORY** (generations). |
| AM-04 | Reference subsets: to be changed to iterators / slice storage method (S20 header); unresolved design issues. Does any subset feature exist in the new model? | S20 | **AMBIGUOUS / SUPERSEDED**. |
| AM-06 | Text/array model: `RText`/`RNumArray` objects (`Create`, `::`) vs `TText`/`TArray[uint32]` variables (S26). Which is current? | S15, S13, S26 | **CONTRADICTORY**. |
| AM-52 | Automatic memory management algorithm (RC vs tracing), cycles, finalisation, destruction timing. | S05 | **UNDOCUMENTED**. |
| AM-53 | What counts as an "object" for automatic destruction; allocation model of `TArray`/`TText` variables. | S05, S24, S19 | **AMBIGUOUS**. |
| AM-55 | Pointer access enforcement (who may use pointers), provenance/aliasing, 32- vs 64-bit selection. | S24, S18 | **UNDOCUMENTED**. |
| AM-11 | No-crash claim vs pointer crashes and disableable safety checks. | S05, S18 | **CONTRADICTORY** (qualified claim). |

## G. Errors / runtime / compiler

| ID | Question | Sources | Status |
|---|---|---|---|
| AM-56 | `MError` constants (`kError.*`, `kOption.*`, `kModule.*`) and module-ID assignments — referenced, never defined. | S06, S13, S15 | **UNDOCUMENTED**. |
| AM-57 | On error, is the remainder of the *command* (S01) or the *implementation* (S06 examples) skipped? | S01, S06 | **AMBIGUOUS**. |
| AM-58 | `Finally` placement, uniqueness, and whether `ContinueError`/`CancelError` apply inside it. | S06 | **UNDOCUMENTED**. |
| AM-59 | Diagnostic model: formats, recovery, compile-time vs runtime error classification. | S03, S12, S25 | **UNDOCUMENTED**. |
| AM-14 | `Configurations` page absent: safety-check catalogue/defaults, portable-executable format and verification procedure, compiler invocation. | S05, S10 | **UNDOCUMENTED**. |
| AM-60 | MURL: URL grammar, escaping, scheme list, error model. TOC only. | S16 | **UNDOCUMENTED**. |
| AM-61 | Number-style constants (`kDecimal`, `kHexadecimal`, `kDigitGrouping3`, `kMinWholeDigits8`, `kRadixPrefix`, `kBinary`) and `AppendUInt32`/`AppendDecInt` options — S26/S22 only. | S26, S22, S15 | **UNDOCUMENTED**. |
| AM-08 | HCLibDoc `C*` classes ↔ `M*` modules mapping; `(T)` generics, `S`/`T` naming, KL binding. Index only. | S22, S10 | **UNDOCUMENTED**. |

## H. Resolution guidance

1. **Do not resolve by analogy** to C/C++/C#/Rust/etc. The corpus
   explicitly rejects C-like rules in several places (precedence,
   overflow, uninitialised variables) — analogy is the failure mode
   this phase was instructed to avoid.
2. **Do not prefer either generation on chronological grounds.** The
   corpus establishes no chronology between the lowercase and
   capitalised syntax forms, or between the two reference/text models:
   S26 is undated and capture dates are not revision dates. AM-03/AM-05/
   AM-06/AM-07 remain open until a decision is authorised on evidence
   other than dating. (Self-markings in S20/S21 establish only that
   those pages' models were superseded-intent, not a dating of the
   syntax forms.)
3. **Missing pages** (Function Implementations, Configurations, most
   module pages) are evidence gaps, not permissions to invent APIs.
   Later phases need either recovered primary sources or explicit
   design decisions, labelled as decisions.
4. **Accounting note:** AM-19, AM-24, AM-31, AM-36 and AM-41 are
   PARTIALLY RESOLVED (documented in part, residual open); AM-30 is
   RESOLVED; AM-38 is an INFERRED determination by omission from S07's
   symbol table, not documentation — it remains UNRESOLVED as a
   historical question. AM-54 is merged into AM-10. See the accounting
   statement at the top of this register and `remediation/02`.
