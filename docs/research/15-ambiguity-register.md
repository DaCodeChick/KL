# 15 — Ambiguity Register

All entries are **open** except AM-01, which was resolved by project-owner
confirmation on 2026-12-20 (see below). Nothing here is resolved by
inference from other languages. "Status" uses the evidence classes
from `00` §3. A later specification phase must either resolve each
remaining entry from new primary evidence or make an explicit, recorded
decision — it must not silently adopt one reading.

## A. Corpus / provenance

| ID | Question | Sources | Status |
|---|---|---|---|
| AM-01 | Briefed path `KL-old/refs` does not exist; singular `KL-old/ref/` was used as the intended corpus. Was a different `refs` corpus intended? | Brief vs directory listing; project-owner confirmation, 2026-12-20 | **RESOLVED** — owner confirms `~/Documents/GitHub/KL-old/ref/` is the correct and authorized historical reference corpus; the original `refs/` path was a typographical error. All existing source-access restrictions remain in effect. |
| AM-62 | HTML companion `*_files/` directories and S17's `op-pref-form.gif` are absent; one precedence-form image is unrecoverable. | S17, `01` §1 | **UNDOCUMENTED** (lost evidence). |

## B. Lexical / syntax

| ID | Question | Sources | Status |
|---|---|---|---|
| AM-02 | Are `{ }` comments still legal, or were they removed for `/* */` + `//` as the TO DO proposes? | S09 | **AMBIGUOUS** (unsettled at capture). |
| AM-16 | Is there a reserved-keyword set distinct from command names? | No list anywhere | **UNDOCUMENTED**. |
| AM-17 | Does the first-character rule (lowercase/`_`, no digit) apply to all names or only variables/locations? Capitalised commands/types/records coexist. | S09 vs S25/S08/S19/S03 | **AMBIGUOUS**. |
| AM-18 | Maximum name length: documented only as "within 63 to 255". | S25 | **UNDOCUMENTED** (exact value). |
| AM-19 | Sign-vs-operator whitespace rule (`-3` vs `- 3`, `9-1`) — precise tokenisation, and interaction with `++`/`--` and `**`. | S11, S07, S25 | **DOCUMENTED** in examples; general rule **AMBIGUOUS**. |
| AM-20 | Does `//` act as a word separator, and may it appear mid-command before `;`? | S09 | **UNDOCUMENTED**. |
| AM-21 | Which floating-point type does a fractional/scientific literal take? | S11, S25 | **UNDOCUMENTED**. |
| AM-22 | Grave accent U+0060: forbidden literally, but its name cell is blank in both forbidden lists and no name exists in the character-name listing. | S11, S12 | **UNDOCUMENTED** (name missing). |
| AM-23 | Can a text configuration (`~~"…"`) be reset to the default normal form? | S12 | **UNDOCUMENTED**. |
| AM-24 | Are command names case-sensitive? `Set`/`set`, `If`/`if`, `Null`/`null` are all used. | S09 (names case-sensitive) vs S25/S26/S02 | **AMBIGUOUS**. |
| AM-26 | Named-parameter `name: value` — interaction with expressions, `:` in other contexts. | S03 | **UNDOCUMENTED**. |
| AM-27 | `@output` shortcut (`TestCommand 123, @pizzaNum;`) — TO DO in S25; available or not? | S25 | **UNDOCUMENTED** (proposed). |
| AM-28 | Unary no-bracket function binding/chaining beyond `Not Equal[a,b]` examples. | S07 | **UNDOCUMENTED**. |
| AM-29 | No formal grammar exists. What counts as compile-time-determinable (initial values, type expressions, `aso`)? | All | **UNDOCUMENTED** — grammar to be reconstructed in a later phase, not assumed. |
| AM-05 | Two syntax generations: lowercase `cmd`/`prm`/`var`/`ecmd` (S03, S25, S26) vs capitalised `Command`/`Parameter`/`Variable`/`EndCommand` (S02, S18). Aliases? Revisions? Which is canonical? | S02, S03, S18, S25, S26 | **CONTRADICTORY / AMBIGUOUS**. |
| AM-07 | Qualification: `.` (S09, S26) vs `::` (S15, S13 bodies). Module name: `MArray` (S10, S13 TOC, S26) vs `MNumArray` (S13 body). Command names: `Append`/`Set`/`Get` (S13 body) vs `AppendItem`/`SetItem`/`GetItem` (S13 TOC, S26). | S09, S13, S15, S26 | **CONTRADICTORY / AMBIGUOUS**. |
| AM-42 | Declaration placement rules; do parameters and locals share one namespace? May `var` appear after statements (S26 implies yes)? | S25, S03, S26 | **UNDOCUMENTED** (placement); **INFERRED** (shared namespace). |
| AM-44 | Does an unqualified name resolve to a command in the same module? | S03 (qualified), S08/S26 (bare builtins) | **UNDOCUMENTED**. |
| AM-45 | Forward references: deferred for tuples (S19); general rules for commands/records? | S19 | **UNDOCUMENTED** beyond tuples. |

## C. Types

| ID | Question | Sources | Status |
|---|---|---|---|
| AM-31 | `TBool` size cell reads "10" in S25's table; prose says size is not precisely defined. | S25 | **CONTRADICTORY** (table vs prose) — prose recorded as governing in `05`. |
| AM-32 | Default text format is "usually UTF8". Is it guaranteed? | S24 | **AMBIGUOUS**. |
| AM-34 | Are storage methods enforced at compile time or only by runtime errors (e.g. Constant Size overflow)? | S24 | **UNDOCUMENTED**. |
| AM-35 | General conversion rules (integer sizes/signedness, int↔float, text↔number, boolean); what "compatible" parameters means (S02/S03). | S07, S13, S08 | **UNDOCUMENTED**. |
| AM-36 | Silent upgrading (S25) vs overflow checking width (S01): which width is checked at runtime for an upgraded `TUInt8`? | S25, S01 | **AMBIGUOUS**. |
| AM-33 | `TAny` runtime-check functions (unnamed); reference comparison catalogue; `EqualNull` used but never defined. | S24, S07, S18 | **UNDOCUMENTED**. |
| AM-25 | `enum` semantics: auto-numbering? type vs named constants? conversion? Only one example exists. | S06 | **UNDOCUMENTED** beyond example. |
| AM-30 | S24's C++ gloss for `Mul[Add[6,3],2]` writes "(6+3)*2" — artefact of the gloss, not a KL rule (meaning 18 is stated). | S24 | **AMBIGUOUS** (gloss only; KL meaning documented). |
| AM-46 | May a reference variable be initialised to a non-null constant? | S21 (old: only `null`) vs S19/S26 | **UNDOCUMENTED**. |
| AM-54 | Record-instance creation command (TO DO, S19): how are `UnchangingSize` and unnullable-ref attributes supplied? | S19 | **UNDOCUMENTED**. |
| AM-10 | Record-instance creation command and dot-attribute access rules — both `***** TO DO *****`. | S19 | **UNDOCUMENTED**. |

## D. Expressions / arithmetic

| ID | Question | Sources | Status |
|---|---|---|---|
| AM-12 | `Checked`/`Unchecked`: which functions are checkable? What does unchecked do (wrap/truncate)? Is "circular add" the only circular operation, and what is its syntax/name? | S07, S01 | **UNDOCUMENTED**. |
| AM-13 | Division by zero, modulo sign rules, negative-division rounding, `Power` domain, floating-point NaN/±∞/subnormals/rounding mode, shift overflow, `MulDiv` precision, `InvSign[0]`, `RndToInt` ties. | S07, S11, S25 | **UNDOCUMENTED**. |
| AM-37 | Infix re-bracketing to "minimally-bracketed form" (S07) — does rearrangement preserve overflow/error behaviour? | S07 | **UNDOCUMENTED**. |
| AM-38 | Functions without a symbol: determined by omission from S07's table (`InvSign`, `Clamp`, `If`, …). | S07 | **INFERRED** (by omission). |
| AM-39 | `If[cond,t,f]` laziness; `And`/`Or` short-circuiting; operand evaluation order in prefix form. | S07 | **UNDOCUMENTED**. |
| AM-40 | Variadic comparisons: does `Less[a,b,c]` mean `a<b`, `b<c`, or a chain? | S07 | **AMBIGUOUS**. |
| AM-41 | `IsEmpty`/`GetSize`/`GetCount`/`GetMax*` — applicable types and units (bytes vs characters for text). | S07, S24 | **PARTLY DOCUMENTED** (text sizes = bytes, S24); applicability **UNDOCUMENTED**. |

## E. Commands / functions / control flow

| ID | Question | Sources | Status |
|---|---|---|---|
| AM-09 | Function Implementations page absent. Definition syntax, return semantics, parameter handling (beyond S02's `Function … Return … EndFunction`). | S10, S02 | **UNDOCUMENTED**. |
| AM-47 | Variadic commands? Minimum/maximum parameter counts on invocation? | S07 (functions only) | **UNDOCUMENTED**. |
| AM-48 | Recursion? Explicit return from a command implementation? | — | **UNDOCUMENTED**. |
| AM-43 | Are `src*`/`dst*`/`sd*` parameter-naming conventions enforced (read-only/write-only targets)? | S03 | **UNDOCUMENTED** (convention only). |
| AM-49 | May `goto` jump into/out of `if`/`repeat` sections or over `var` declarations? | S08 | **UNDOCUMENTED**. |
| AM-50 | `switch` semantics (fall-through? `default` required? expression values?) — S08 unwritten; multi-value/action switch are proposals. | S08, S23 | **UNDOCUMENTED / PROPOSED**. |
| AM-51 | `translate`: multi-value `aso 2 5 7, 20;` vs `aso (2,5,7), 20;` — page itself undecided; page is TO DO. | S23 | **AMBIGUOUS**. |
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
2. **Prefer the newer generation** where two generations conflict
   (lowercase syntax, `Ref`/`RefN`, `TText`/`TArray` variables) only as
   a *working hypothesis for a later decision*, recorded as such — the
   corpus never states a migration or deprecation policy. AM-03/AM-05/
   AM-06/AM-07 remain open until a decision is authorised.
3. **Missing pages** (Function Implementations, Configurations, most
   module pages) are evidence gaps, not permissions to invent APIs.
   Later phases need either recovered primary sources or explicit
   design decisions, labelled as decisions.
4. Entries marked **DOCUMENTED** in this register (AM-19 partially,
   AM-38 by omission) are not open questions; they are recorded here
   only to make their evidence status explicit.
