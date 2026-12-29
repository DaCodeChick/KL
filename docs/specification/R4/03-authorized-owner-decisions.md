# 03 — Authorized Owner Decisions

Records only explicit project-owner authorizations. Recommendations are never recorded as authorizations. Owner-authorized reconstruction policy does not change historical evidence classification.

## Decision Group A — Canonical syntax and historical language profile

**Authorized by project owner, stage 2 response.** Covers OD-R3-01, OD-R3-02, OD-R3-03.

| ID | Decision | Authorized choice | Scope / consequences |
|---|---|---|---|
| A1 | Canonical profile (OD-R3-01, OD-R3-03) | **APPROVED.** Adopt the Canonical Historical Reconstruction Profile, lowercase declaration forms supported by historical evidence; justify syntax choices individually without implying historical chronology. | Single coherent reconstruction target. No compatibility dialects, no automatic syntax normalization, no permissive acceptance of historical variants without separate authorization. |
| A2 | Text/array model (OD-R3-02) | **APPROVED.** `TText`/`TArray` constitute the canonical variable model. `RText`/`RNumArray` preserved as historical variants outside the canonical baseline. | Effective grammar and library rules use `TText`/`TArray`; `RText`/`RNumArray` appear only in the variant register. |
| A3 | Rebinding operator | **APPROVED.** `#=` is the canonical reference/pointer rebinding operator. `=#` preserved as a documented historical variant. | Canonical grammar admits `#=` only; `=#` recorded as variant. Semantic equivalence per S39 preserved. |
| A4 | Qualification | **APPROVED.** Dot qualification is canonical. Double-colon (`::`) qualification preserved as a historical variant. | Canonical grammar admits `.` only. |
| A5 | Case sensitivity | **APPROVED WITH CLARIFICATION.** Identifiers and keywords are case-sensitive. Lowercase canonical declaration spellings do not establish a universal lowercase keyword policy. Exact authorized capitalization of historical commands, functions, control-flow constructs, type names, and other constructs is preserved. | Do not mechanically lowercase the language. E.g. `While`/`EndWhile` (S35), `Create` (S37), `Configuration`/`Info`/`EndConfiguration` (S27), `ErrorResponse` (S06) retain their historical capitalization in the canonical profile. |
| A6 | Alternate historical syntax | **APPROVED.** Alternate historical syntax is preserved in the historical variant register without automatic acceptance in the canonical compiler. | Variant register is documentation, not a second grammar. |

**Remaining uncertainties (not resolved by Group A):** whether any specific variant spelling should later be admitted as an alias requires separate authorization. Historical evidence classification of every A-decision remains as in R3 (canonical choices are owner policy, not newly established history).

## Decision Group B — Expressions, arithmetic, and numeric semantics

**Authorized by project owner, stage 3 response.** Covers OD-R3-04, OD-R3-07, OD-R3-13.

| ID | Decision | Authorized choice | Scope / consequences |
|---|---|---|---|
| B1 | Flat grouping scope (OD-R3-04) | **APPROVED.** Uniform flat left-to-right grouping for all supported binary infix operators (arithmetic, comparison, logical); parentheses override; prefix expressions retain explicit structure. Assignment, unary-prefix, and type-expression operators retain separately established roles. | Arithmetic flat grouping is historically established (S17, S07, S34); extension to comparison/logical operators is owner-authorized policy. Grouping does not imply short-circuit, operand evaluation order, or argument evaluation order — those remain to be resolved before R5. |
| B2 | Checked arithmetic default (OD-R3-07) | **APPROVED.** Safety checks enabled by default (S01). `Unchecked` scope preserved as documented (S33); not expanded into a universal disable. Circular arithmetic wraps without overflow errors. | Unchecked-overflow results that are historically unspecified require explicit policy, not host-language behavior. |
| B3 | Division by zero | **APPROVED.** Division by zero generates a catchable language error in the established error model. No Infinity/NaN/host-exception substitution. | Owner-authorized policy, not established history. |
| B4 | Signed division | **APPROVED.** Truncate toward zero; remainder sign follows dividend (zero remainder is zero); `dividend = quotient × divisor + remainder` for representable results. Overflow and division-by-zero remain subject to the error model. | Owner-authorized policy. |
| B5 | Bare `uint`/`int` width (OD-R3-13) | **APPROVED.** `uint` ≡ `uint32`, `int` ≡ `int32`; fixed across hosts; not host-pointer-width or JS-representation dependent. | Owner-authorized policy. Fixed-width types preserved. |
| B6 | Conversion / float semantics | **APPROVED WITH MODIFICATIONS.** Silent upgrading preserved as compiler freedom only where observable semantics are unchanged. No blanket compile-time rejection of wider-to-narrower assignments; statically provable out-of-range values rejected per historical range rules; runtime conversions keep checked range semantics; no invented conversion functions. Float: `float` = IEEE 754 binary32, `double` = binary64, round-to-nearest ties-to-even; historically evidenced basic float arithmetic supported; no undocumented math functions or conversion APIs; integer overflow/div-by-zero rules not auto-extended to floats. | Owner-authorized policy. Supplemental decision B7 (float special values) requested by owner and presented with Group C. |

## Supplemental Decision B7 — Floating-point special values

**Authorized by project owner, stage 4 response.** IEEE 754 default semantics for binary32/binary64 (B6): signed infinity on nonzero/0, NaN on 0/0, signed zero preserved, no FP errors or traps, unordered NaN comparisons, int→float rounds per B6, float→int truncates toward zero; NaN/infinity/out-of-range float→int conversion is a catchable KL error. Integer arithmetic remains under B2–B4. Owner-authorized policy, not established history.

## Decision Group C — Commands, functions, parameters, references, and memory

**Authorized by project owner, stage 4 response.** Covers OD-R3-06, OD-R3-10, R4-SUP-03.

| ID | Decision | Authorized choice |
|---|---|---|
| C1 | Memory management | **APPROVED.** Automatic management; references never dangle; target alive while reference reachable; assignment does not invalidate other references; scope exit does not invalidate reachable targets; nullable may be Null; unnullable always valid; reclamation timing unobservable. Mechanism deferred to D1 (no tracing/refcount/arena selection). |
| C2 | Pointers | **APPROVED WITH CLARIFICATION.** Checked references vs unchecked raw pointers preserved; null pointer = address 0; no pointer lifetime guarantees; null/invalid dereference = undefined KL-level behavior; `IncrPtr`/`MovePtrFwd` target-size scaling only; no undocumented pointer arithmetic; no mandatory catchable pointer errors; host-system safety must be preserved by the implementation (strategy deferred to D1). |
| C3 | Records/tuples | **APPROVED WITH CLARIFICATION.** Records: reference semantics, `Create` creation, copying copies the reference, shared mutation observable. Tuples: value semantics, assignment/parameters copy, reference-valued attributes copy references only. No deep copying, no class system/inheritance. |
| C4 | Parameter passing | **APPROVED WITH ADDITIONAL REQUIREMENTS.** Input copy-in, `Out` copy-back, `InOut` both; reference-valued parameters copy the reference. Left-to-right argument evaluation. `Out`/`InOut` require writable caller storage (no temporaries/literals/read-only). Copy-in before body; normal-return copy-back in declaration order; later copy-back wins on overlap. Copy-back on error exit carried into Group D. |
| C5 | Reference assignment | **APPROVED WITH CLARIFICATION.** Assignment copies the reference, never the target; rebinding (`#=`), assign-through, target copy, identity vs target comparison distinguished. Null → nullable permitted; Null → unnullable rejected at compile time; no silent nullability violation. |

## Decision Group D — Control flow and error management

**Authorized by project owner, stage 5 response.** Covers OD-R3-05, OD-R3-09.

| ID | Decision | Authorized choice |
|---|---|---|
| D1 | Copy-back on error exit | **APPROVED WITH CLARIFICATION.** Copy-back on normal return, fall-through, and `CancelError` (initialized outputs only); no copy-back on `ContinueError` propagation or unhandled error. Declaration order preserved. Uninitialized `Out` leaves destination unchanged on `CancelError`; `InOut` retains copied-in values. No rollback of completed side effects (reference mutations, record mutations, external operations). Owner-authorized policy. |
| D2 | Switch admission | **APPROVED WITH ADDITIONAL REQUIREMENTS.** Restricted single-value exact-match `switch` admitted as owner-authorized reconstruction: selector evaluated once, compile-time constant cases, no fallthrough, stacked cases share body, `default;` (no colon) after cases, at most one default, no match + no default = continue after switch. Switch is not a `break`/`continue` target. Ranges, multi-value, action switch, fallthrough, alternative default punctuation deferred. |
| D3 | Translate | **APPROVED.** `translate`/`aso` excluded from baseline; evidence preserved; future admission requires dedicated authorization. |
| D4 | Error model | **APPROVED.** S06 model adopted as historically established, including chain search, hidden base, `ContinueError`/`CancelError`, `errType`/`errInfo`, no handler re-entry, `Finally` mutual exclusion. `Finally` runs on both normal and error paths (verified in S06). Implementation deferred to D1. |

## Decision Group E — Text, arrays, indexing, and measurement

**Authorized by project owner, stage 6 response.** Covers OD-R3-11, R4-SUP-05. CR-08 corrected: S26 does not establish a genuine byte-vs-character contradiction.

| ID | Decision | Authorized choice |
|---|---|---|
| E1 | MText size units | **APPROVED WITH CLARIFICATION.** `MText.GetSize`/`Truncate` byte-based on logical encoded content; boundary-validated truncation; invalid offsets/boundaries = catchable error, text unchanged; no silent rounding. Owner-authorized policy. |
| E2 | Character unit | **APPROVED WITH CLARIFICATION.** Unicode scalar values (excluding surrogate range) as logical character unit; per-operation index units independent; invalid scalars/boundaries = catchable error; no U+FFFD substitution, no grapheme indexing, no normalization. |
| E3 | Character count API | **APPROVED.** Character count distinguished from byte size; no undocumented public count API. |
| E4 | Array size semantics | **APPROVED WITH CLARIFICATION.** Count = element count (0-based, subset, shifting preserved); payload formula only for contiguous fixed-size arrays; reference targets excluded; capacity distinct. |
| E5 | Measurement units | **APPROVED WITH CLARIFICATION.** S14 binary units preserved (KB = 1024, etc.). |

## Decision Group F — Configuration and entry point

**Authorized by project owner, stage 7 response.** Covers OD-R3-08.

| ID | Decision | Authorized choice |
|---|---|---|
| F1 | Entry-point coexistence | **APPROVED WITH CLARIFICATION.** Both mechanisms supported; `Info InitCommand` mandatory per Configuration; `SetInitCmd` in included files must not override a selected configuration; same command permitted, different = compile-time conflict; configuration-free programs require unambiguous `SetInitCmd`. |
| F2 | Configuration selection | **APPROVED WITH MODIFICATION.** Single configuration auto-selected; multiple require explicit selection (ambiguity diagnostic otherwise); no enumeration-order dependence; invocation mechanism deferred to D1. |
| F3 | Unknown `Info` types | **APPROVED.** Unknown `Info` types = compile-time error; documented `Info` behavior preserved; no invented directives or global safety-check configuration. |
| F4 | `SetInitCmd` placement | **APPROVED.** Top-level only, after final `emodule`, only in files without a `Configuration` block; invalid placement = compile-time error. |

Source-inclusion mechanisms (`IncludeFile`, `InputFolder`, `InputFolderDescend`, `OutputFolder`) and all other documented `Info` directives are preserved as historically established (S27). Backend availability is classified separately from language-level semantics.

## Decision Group G

Pending. See `02-owner-decision-briefing.md`. No authorization is recorded for any G decision.
