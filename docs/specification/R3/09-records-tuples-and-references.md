# 09 — Records, Tuples, and References

Evidence: S19 (records/tuples), S37 (Create, dot access — admitted in R2), S41 (references, admitted in R2), S18 (pointers), S26 (usage). All claims labelled.

## 1. Records

- `MEM-001` — A record is a named collection of typed attributes with defaults and storage methods. **DOCUMENTED** (S19, S37).
- `MEM-002` — Record instance creation: `Create ⟨variable⟩ [, (⟨name⟩=⟨value⟩, …)] ;` on a nullable reference variable. **DOCUMENTED** (S37) — resolves AM-51.
- `MEM-003` — `Create` replaces any existing reference in the variable; on failure the variable is unchanged. **DOCUMENTED** (S37).
- `MEM-004` — `Create` sets attributes to defaults, overridable by the named-value list. **DOCUMENTED** (S37).
- `MEM-005` — Unnullable reference attributes require a non-null value at creation, else compiler error. **DOCUMENTED** (S37).
- `MEM-006` — `UnchangingSize` attributes: if no value is supplied, the attribute is set to its default (or zero) and its size cannot change afterwards. **DOCUMENTED** (S37).
- `MEM-007` — The `Create` function form: `Set person, Create[TPerson];` — first parameter is a type; may create a different (compatible) type than the variable's. **DOCUMENTED** (S37).
- `MEM-008` — Attribute access is by dot notation (`person.height`). **DOCUMENTED** (S37).
- `MEM-009` — Attribute storage order is compiler-free. **DOCUMENTED** (S19).
- `MEM-010` — Record instance creation via `Create` is the canonical model; S19's TO DO ("instance creation") is superseded by S37. **DOCUMENTED** (S37) — resolves the S19 TO DO gap.

## 2. Tuples

- `MEM-020` — A tuple is a fixed-size, positionally-initialised group of values. **DOCUMENTED** (S19).
- `MEM-021` — Tuple definition contents are evaluated after all tuple names are registered (deferred evaluation). **DOCUMENTED** (S19).
- `MEM-022` — Tuple creation by `Create` is **INFERRED** (S37 documents `Create` for records; S19's tuple example shows positional initialisation). AM-26 partially clarified.
- `MEM-023` — Tuple attribute access syntax is **UNDOCUMENTED** beyond S19's examples.

## 3. References

- `MEM-030` — `Ref[T]` is a reference to a value of type `T`. **DOCUMENTED** (S34, S39, S41).
- `MEM-031` — `MakeRef[v]` makes and returns a reference to a variable, parameter, or attribute; return type `Ref[GetType[v]]`. **DOCUMENTED** (S41).
- `MEM-032` — `TargetOf[p]` returns the target of a reference directly (not a copy); `TargetOf2` is `TargetOf[TargetOf[p]]`. **DOCUMENTED** (S41).
- `MEM-033` — `GetTargetSize[p]` returns the size in bytes of the target; equals `GetSize[TargetOf[p]]`. **DOCUMENTED** (S41).
- `MEM-034` — `EqualTarget[a, b, …]` compares target values regardless of reference equality. **DOCUMENTED** (S41).
- `MEM-035` — `EqualNull[v]` / `NotEqualNull[v]` test nullness of a reference's target. **DOCUMENTED** (S41). Null-reference semantics partially clarified (AM-49).
- `MEM-036` — References may be nullable or unnullable. **DOCUMENTED** (S37, S41).
- `MEM-037` — Reference rebinding uses `=#`/`#=` (see `EXP-043`/`EXP-044`). **DOCUMENTED** (S39, S09).
- `MEM-038` — Reference subsets: a reference restricted to a sub-range; subset-aware commands exist (`MText::Append`, `MNumArray::GetCount`). **DOCUMENTED** as concept (S13, S15); subset type syntax **UNDOCUMENTED** (AM-24 partially clarified).

## 4. Pointers

- `MEM-040` — `Ptr[T]` is a pointer to a value of type `T`. **DOCUMENTED** (S18, S41).
- `MEM-041` — Pointers bypass safety checks by design. **DOCUMENTED** (S18).
- `MEM-042` — Pointer creation (`PtrMake` / equivalent) is **UNDOCUMENTED** beyond S41's function table (AM-47 partially clarified).
- `MEM-043` — Pointer arithmetic is **UNDOCUMENTED** (AM-48).
- `MEM-044` — Pointer comparison symbols (`==#`, `!=#`, `<#`, `>#`) are compiler-tree variant. **DOCUMENTED** (S07, S18); canonical comparison is **UNDOCUMENTED** (CR-01 family).

## 5. Reference vs pointer (canonical model)

- `MEM-050` — The canonical profile distinguishes references (typed, checked, nullable/unnullable) from pointers (raw, unchecked). **INFERRED** (S18, S41 contrast; no admitted page states the distinction as a rule). Owner decision OD-R3-10.
- `MEM-051` — `TargetOf` works on both references and pointers. **DOCUMENTED** (S41).
