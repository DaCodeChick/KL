# 10 — Memory and References

Evidence: S05 (automatic memory management claim), S15/S13 (object lifetimes), S37/S41 (admitted KRE pages), S18 (pointers). All claims labelled. This document is mostly about what the evidence does *not* establish.

## 1. Automatic memory management

- `MEM-100` — "No delete command; memory is automatically managed." **DOCUMENTED** as design claim (S05).
- `MEM-101` — The collector mechanism (tracing, reference counting, regions) is **UNDOCUMENTED**. No admitted source names a collector. AM-52 remains `UNRESOLVED — INSUFFICIENT EVIDENCE` (see `17`).
- `MEM-102` — Lifetime rules (when a `Create`d record becomes collectable, whether references keep targets alive) are **UNDOCUMENTED** (AM-52).

## 2. Object lifetime in the module model

- `MEM-110` — `MText::Create` replaces an existing reference and leaves the variable unchanged on failure (S15). **DOCUMENTED** (S15).
- `MEM-111` — `MNumArray::Create` creates an array object; `GetCount` returns the subset count if the reference is a subset (S13). **DOCUMENTED** (S13).
- `MEM-112` — Whether the canonical `TText`/`TArray` variable model (S26) has any lifetime semantics at all is **UNDOCUMENTED** — S26 shows no creation/destruction commands for `TText`/`TArray` variables. CR-04.

## 3. Nullability

- `MEM-120` — References may be nullable or unnullable. **DOCUMENTED** (S37, S41).
- `MEM-121` — `EqualNull[v]` tests whether a reference's *target* is null (not whether the reference is null). **DOCUMENTED** (S41).
- `MEM-122` — Null dereference behaviour is **UNDOCUMENTED** (presumably a safety-check failure; the check catalogue is absent — AM-14).
- `MEM-123` — `Create` requires a nullable reference variable. **DOCUMENTED** (S37).

## 4. Subsets

- `MEM-130` — A reference may be a subset of a larger target (e.g. a text sub-range). **DOCUMENTED** as concept (S15, S13).
- `MEM-131` — Subset creation, bounds, and conversion rules are **UNDOCUMENTED** (AM-24 partially clarified).

## 5. Pointers and safety

- `MEM-140` — Pointers bypass safety checks by design. **DOCUMENTED** (S18).
- `MEM-141` — Pointer lifetime, dangling-pointer behaviour, and pointer arithmetic are **UNDOCUMENTED** (AM-48).

## 6. Memory-model status

| Aspect | Status |
|---|---|
| No delete command | `DOCUMENTED FEATURE` (claim) |
| Collector mechanism | `UNDOCUMENTED` (OD-R3-06) |
| Lifetime rules | `UNDOCUMENTED` |
| Nullability | `DOCUMENTED FEATURE` (S37, S41) |
| Subsets | `UNDOCUMENTED` (concept only) |
| Pointer safety bypass | `DOCUMENTED FEATURE` (design intent) |

No memory-model decision beyond the above is made in R3. The collector and lifetime questions are owner decisions (OD-R3-06), not implementation conveniences.
