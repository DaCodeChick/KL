# R2C — Ambiguity Impact Assessment

The accepted R1 ambiguity register is the authority for ambiguity identities and questions. The complete 60-row primary matrix is reproduced below (machine-readable form: `derived/inventories/ambiguity-matrix.json`). Exactly one primary impact classification per question.

## 1. Separate accounting

- **AM-01** — RESOLVED (owner authority). Not in matrix.
- **AM-30** — RESOLVED (primary evidence). Not in matrix.
- **AM-54** — Merged into AM-10. Assessed under AM-10.

## 2. Complete 60-row primary matrix

| AM | Accepted historical question (abridged) | Accepted disposition | R2C candidates | Primary impact |
|---|---|---|---|---|
| AM-62 | S17's `Operator Precedence_files/op-pref-form.gif` is absent; one precedence-form image is unrecoverable. (Oth | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-02 | Are `{ }` comments still legal, or were they removed for `/* */` + `//` as the TO DO proposes? | AMBIGUOUS | none | NO NEW EVIDENCE |
| AM-16 | Is there a reserved-keyword set distinct from command names? | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-17 | Does the first-character rule (lowercase/`_`, no digit) apply to all names or only variables/locations? Capita | AMBIGUOUS | none | NO NEW EVIDENCE |
| AM-18 | Maximum name length: documented only as "within 63 to 255". | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-19 | Sign-vs-operator whitespace rule (`-3` vs `- 3`, `9-1`) — precise tokenisation, and interaction with `++`/`--` | PARTIALLY RESOLVED | none | NO NEW EVIDENCE |
| AM-20 | Does `//` act as a word separator, and may it appear mid-command before `;`? | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-21 | Which floating-point type does a fractional/scientific literal take? | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-22 | Grave accent U+0060: forbidden literally, but its name cell is blank in both forbidden lists and no name exist | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-23 | Can a text configuration (`~~"…"`) be reset to the default normal form? | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-24 | Paired full/shortcut spellings are documented (S25 `Set`/`set`, `Increment`/`incr`; S08 `If`/`if` etc. — "eith | PARTIALLY RESOLVED | none | NO NEW EVIDENCE |
| AM-26 | Named-parameter `name: value` — interaction with expressions, `:` in other contexts. | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-27 | `@output` shortcut (`TestCommand 123, @pizzaNum;`) — TO DO in S25; available or not? | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-28 | Unary no-bracket function binding/chaining beyond `Not Equal[a,b]` examples. | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-29 | No formal grammar exists. What counts as compile-time-determinable (initial values, type expressions, `aso`)? | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-05 | Two syntax generations: lowercase `cmd`/`prm`/`var`/`ecmd` (S03, S25, S26) vs capitalised `Command`/`Parameter | CONTRADICTORY / AMBIGUOUS | none | NO NEW EVIDENCE |
| AM-07 | Qualification: `.` (S09, S26) vs `::` (S15, S13 bodies). Module name: `MArray` (S10, S13 TOC, S26) vs `MNumArr | CONTRADICTORY / AMBIGUOUS | none | NO NEW EVIDENCE |
| AM-42 | Declaration placement rules; do parameters and locals share one namespace? May `var` appear after statements ( | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-44 | Does an unqualified name resolve to a command in the same module? | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-45 | Forward references: deferred for tuples (S19); general rules for commands/records? | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-31 | S25 table gives `TBool` size 1 (min 0, max 1); prose says size is not precisely defined (may be 8/32 bits in p | PARTIALLY RESOLVED | none | NO NEW EVIDENCE |
| AM-32 | Default text format is "usually UTF8". Is it guaranteed? | AMBIGUOUS | none | NO NEW EVIDENCE |
| AM-34 | Are storage methods enforced at compile time or only by runtime errors (e.g. Constant Size overflow)? | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-35 | General conversion rules (integer sizes/signedness, int↔float, text↔number, boolean); what "compatible" parame | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-36 | Silent upgrading (S25) vs overflow checking width (S01). S25 states an upgraded `TUInt8` may be a `TUInt32` "w | PARTIALLY RESOLVED | none | NO NEW EVIDENCE |
| AM-33 | `TAny` runtime-check functions (unnamed); reference comparison catalogue; `EqualNull` used but never defined. | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-25 | `enum` semantics: auto-numbering? type vs named constants? conversion? Only one example exists. | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-46 | May a reference variable be initialised to a non-null constant? | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-10 | Record-instance creation command and dot-attribute access rules — both `***** TO DO *****`. Includes AM-54's s | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-12 | `Checked`/`Unchecked`: which functions are checkable? What does unchecked do (wrap/truncate)? Is "circular add | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-13 | Division by zero, modulo sign rules, negative-division rounding, `Power` domain, floating-point NaN/±∞/subnorm | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-37 | Infix re-bracketing to "minimally-bracketed form" (S07) — does rearrangement preserve overflow/error behaviour | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-38 | Functions without a symbol: determined by omission from S07's table (`InvSign`, `Clamp`, `If`, …). | INFERRED | none | NO NEW EVIDENCE |
| AM-39 | `If[cond,t,f]` laziness; `And`/`Or` short-circuiting; operand evaluation order in prefix form. | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-40 | Variadic comparisons: does `Less[a,b,c]` mean `a<b`, `b<c`, or a chain? | AMBIGUOUS | none | NO NEW EVIDENCE |
| AM-41 | `IsEmpty`/`GetSize`/`GetCount`/`GetMax*` — applicable types and units. S24: storage-method text sizes are byte | PARTIALLY RESOLVED | none | NO NEW EVIDENCE |
| AM-09 | Function Implementations page absent. Definition syntax, return semantics, parameter handling (beyond S02's `F | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-47 | Variadic commands? Minimum/maximum parameter counts on invocation? | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-48 | Recursion? Explicit return from a command implementation? | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-43 | Are `src*`/`dst*`/`sd*` parameter-naming conventions enforced (read-only/write-only targets)? | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-49 | May `goto` jump into/out of `if`/`repeat` sections or over `var` declarations? | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-50 | `switch` semantics. S08's `Switch` heading is unwritten, but its Multi-Value/Action Switch sections give synta | UNDOCUMENTED / PROPOSED | none | NO NEW EVIDENCE |
| AM-51 | `translate`: multi-value `aso 2 5 7, 20;` vs `aso (2,5,7), 20;` — page itself undecided; page is TO DO. | AMBIGUOUS | none | NO NEW EVIDENCE |
| AM-63 | `inc` spelling: S06's retry example uses `inc retryCount;`; S25 documents only `Increment`/`incr`. Third spell | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-15 | Entry point (`SetInitCmd` — S26 only), `import`/`include`/`use`/linking, top-level rules, file-extension rules | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-03 | Reference model: S21 declares object references removed; its body is the old KRE model. Which parts of S21's t | CONTRADICTORY | none | NO NEW EVIDENCE |
| AM-04 | Reference subsets: to be changed to iterators / slice storage method (S20 header); unresolved design issues. D | AMBIGUOUS / SUPERSEDED | none | NO NEW EVIDENCE |
| AM-06 | Text/array model: `RText`/`RNumArray` objects (`Create`, `::`) vs `TText`/`TArray[uint32]` variables (S26). Wh | CONTRADICTORY | none | NO NEW EVIDENCE |
| AM-52 | Automatic memory management algorithm (RC vs tracing), cycles, finalisation, destruction timing. | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-53 | What counts as an "object" for automatic destruction; allocation model of `TArray`/`TText` variables. | AMBIGUOUS | none | NO NEW EVIDENCE |
| AM-55 | Pointer access enforcement (who may use pointers), provenance/aliasing, 32- vs 64-bit selection. | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-11 | No-crash claim vs pointer crashes and disableable safety checks. | CONTRADICTORY | none | NO NEW EVIDENCE |
| AM-56 | `MError` constants (`kError.*`, `kOption.*`, `kModule.*`) and module-ID assignments — referenced, never define | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-57 | On error, is the remainder of the *command* (S01) or the *implementation* (S06 examples) skipped? | AMBIGUOUS | none | NO NEW EVIDENCE |
| AM-58 | `Finally` placement, uniqueness, and whether `ContinueError`/`CancelError` apply inside it. | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-59 | Diagnostic model: formats, recovery, compile-time vs runtime error classification. | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-14 | `Configurations` page absent: safety-check catalogue/defaults, portable-executable format and verification pro | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-60 | MURL: URL grammar, escaping, scheme list, error model. TOC only. | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-61 | Number-style constants (`kDecimal`, `kHexadecimal`, `kDigitGrouping3`, `kMinWholeDigits8`, `kRadixPrefix`, `kB | UNDOCUMENTED | none | NO NEW EVIDENCE |
| AM-08 | HCLibDoc `C*` classes ↔ `M*` modules mapping; `(T)` generics, `S`/`T` naming, KL binding. Index only. | UNDOCUMENTED | none | NO NEW EVIDENCE |

For every row: no R2C candidate addresses the question; the only recovered candidate (R2C-S001, 2001 KDX/Wine discussion) predates KL and contains no language evidence. Remaining uncertainty is unchanged from the accepted register.

## 3. Exclusive impact totals

| Primary impact | Count |
|---|---|
| POTENTIALLY RESOLVING | 0 |
| PARTIALLY CLARIFYING | 0 |
| CORROBORATING | 0 |
| CONTRADICTORY | 0 |
| CONTEXTUAL ONLY | 0 |
| NO NEW EVIDENCE | 60 |
| NOT INVESTIGATED | 0 |
| **Total** | **60** |

## 4. New temporary observations

- **R2C-OBS-01** (for R2D): R2B.1's AM-31 source relationship — the accepted TBool ambiguity refers to S25, while the R2B.1 matrix discusses R2-S017 as an extracted-body duplicate of S24. The precise evidentiary relationship warrants independent verification. Recorded as an observation only; not treated as a predetermined error. No remediation phase was initiated.
- **R2C-OBS-02** (for R2D): R2B handoff `06` writes the a-series distribution filenames with a hyphen (`HaxialCompiler_a15-MSWin.zip`); preserved R2 directory listings use underscores (`HaxialCompiler_a15_MSWin.zip`). R2C searched the exact listing form.

## 5. Preservation

No ambiguity was formally resolved. The accepted register was not modified. No new permanent AM identifiers were assigned. No canonical syntax was selected and no compiler behaviour was inferred.
