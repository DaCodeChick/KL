# 04 — Type System

Evidence: S24 (types as expressions), S25 (variables, upgrading), S19 (records/tuples), S34/S39/S40 (admitted KRE pages), S26 (usage). All claims labelled.

## 1. Types are expressions

- `TYP-001` — A type is an expression: type expressions can be computed, passed, and returned. **DOCUMENTED** (S24).
- `TYP-002` — Type-expression arithmetic exists (e.g. computing array dimensions from other types). **DOCUMENTED** as concept (S24); the operator set is **UNDOCUMENTED** (see `03` §3 placeholder).
- `TYP-003` — `ConstantSize` / `Preallocated` sizes and `TMatrixCS` dimensions must be determinable at compile time. **DOCUMENTED** (S24). What counts as compile-time-determinable is **UNDOCUMENTED** (AM-29).

## 2. Primitive types

- `TYP-010` — Integer types: `uint`, `uint8`, `uint16`, `uint32`, `uint64`, `int`, `int8`, `int16`, `int32`, `int64`. **DOCUMENTED** (S26, S34, S39, S40). `uint` (bare) is used in S26 (`var temperature, uint;`); its exact width is **UNDOCUMENTED** — S40's type list (admitted in R2) enumerates fixed-width forms; bare `uint`/`int` width is an owner decision (OD-R3-13).
- `TYP-011` — `char` — a single character, addressed by Unicode number in `MText.AppendChar`. **DOCUMENTED** (S15, S26).
- `TYP-012` — Boolean types: `bool` (canonical) and `TBool` (admitted in S40's type page — R2E corrected the AM-31 citation to S25 and R2-S016; the AM-31 question of `TBool` occurrences in S24/R2-S017 remains **UNRESOLVED** as a *usage* question, but the type's existence is now documented). **DOCUMENTED** (S40, S07 for `True`/`False`).
- `TYP-013` — Floating types: `float`, `double`. **DOCUMENTED** (S34, S40). Their precision/rounding rules are **UNDOCUMENTED** (AM-33).
- `TYP-014` — `TText` (text), `TURL` (URL), `TFile` (file). **DOCUMENTED** (S26, S34). Their internal representation is **UNDOCUMENTED** (S15: UTF8/UTF16-BE/UTF16-LE internally — `DOCUMENTED` as implementation note for `RText`; canonical `TText` mapping is `INFERRED`).

## 3. Composite types

- `TYP-020` — `TArray[T]` — homogeneous, variable-count array, 0-based ordinals, shifting on insert/remove. **DOCUMENTED** (S13 description; S26 usage `TArray[uint32]`). Maximum "indefinitely large" (S13). **EXAMPLE-SUPPORTED** for the variable-based model; the `RNumArray` object model (S13 body) is the compiler-tree variant (CR-04).
- `TYP-021` — `TMatrix` / `TMatrixCS` — matrices with compile-time dimensions. **DOCUMENTED** as concept (S24); no usage example exists. `UNFINISHED`.
- `TYP-022` — Record types: named attribute collections with storage methods (`UnchangingSize`, …). **DOCUMENTED** (S19, S37). Attribute storage order is compiler-free (S19).
- `TYP-023` — Tuple types: fixed-size, positionally-initialised value groups with deferred evaluation. **DOCUMENTED** (S19). Tuple instance creation semantics are **PARTIALLY CLARIFIED** (S37 Create function applies to records; tuple creation by `Create` is `INFERRED`).
- `TYP-024` — Enumeration types: named constant sets. **EXAMPLE-SUPPORTED** only (S06 `enum kMyError`); declaration syntax beyond the example is **UNDOCUMENTED** (AM-55).

## 4. Reference and pointer types

- `TYP-030` — `Ref[T]` — reference to a value of type `T`. **DOCUMENTED** (S34, S39, S41). `Ref[T]` may be nullable or unnullable. **DOCUMENTED** (S37, S41).
- `TYP-031` — `Ptr[T]` — pointer to a value of type `T`. **DOCUMENTED** (S18, S41). Pointers bypass safety checks by design (S18) — `DOCUMENTED` as design intent; the check catalogue is `UNDOCUMENTED` (AM-14).
- `TYP-032` — `Out[T]` — output parameter type: value copied back on return. **DOCUMENTED** (S03, S26 `prm outTest, Out[uint];`).
- `TYP-033` — `ReadOnly[T]` — read-only parameter qualifier. **DOCUMENTED** (S12 `Ref[ReadOnly[TText]]`).
- `TYP-034` — Reference subsets (a reference restricted to a sub-range of a target). **DOCUMENTED** as concept (S15 `MText::Append` subset-aware; S13 `GetCount` subset count). The subset type syntax and rules are **UNDOCUMENTED** (AM-24 partially clarified).
- `TYP-035` — Reference vs pointer distinction: references are bounds-checked/typed targets; pointers are raw addresses. **INFERRED** (S18, S41 contrast; no admitted page states the distinction as a rule). Owner decision OD-R3-10.

## 5. Compatibility and upgrading

- `TYP-040` — The compiler silently upgrades local variables/parameters to larger sizes (S25). **DOCUMENTED** as compiler freedom. When upgrading applies (signedness, lossiness) is **AMBIGUOUS**.
- `TYP-041` — `MNumArray::Set` truncates a value bigger than the item type (S13, with TO DO suggesting compile-time error instead). **DOCUMENTED** as historical behaviour; status `UNFINISHED` — the TO DO indicates the truncation was provisional.
- `TYP-042` — `var` initial/default values must be compile-time determinable. **DOCUMENTED** (S25, S03, S19).
- `TYP-043` — Type compatibility rules between declared and assigned values are **UNDOCUMENTED** beyond the examples (AM-37 partially clarified).

## 6. Type-expression evaluation

- `TYP-050` — Type expressions are evaluated by the compiler; deferred evaluation is permitted for tuple definitions until all tuple names are registered (S19). **DOCUMENTED**.
- `TYP-051` — The general constant-expression rules are **UNDOCUMENTED** (AM-29).

## 7. Variant-profile type names

Compiler-tree generation: `TUInt32`, `TInt`, `RText`, `RNumArray`, `TBool` (S40 is KRE-tree; the `T`-prefix usage overlaps). The mapping `TUInt32 ↔ uint32`, `RText ↔ TText`, `RNumArray ↔ TArray` is `INFERRED` and recorded as CR-04/CR-10. Canonical profile uses the KRE-tree names.
