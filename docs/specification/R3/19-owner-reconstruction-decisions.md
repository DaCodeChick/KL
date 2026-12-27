# 19 — Owner Reconstruction Decisions

Finite register of decisions only the project owner can make. R3 proposes canonical readings; R4 ratifies or revises them. No decision below is made by R3.

| ID | Decision | Options | R3 proposal | Evidence | Affected |
|---|---|---|---|---|---|
| OD-R3-01 | Canonical generation | Lowercase KRE generation vs capitalised compiler-tree generation (incl. `::` vs `.`, `=#` vs `#=`, `TUInt32` vs `uint32`) | Lowercase KRE generation | S26 (only complete program); S27–S44 coherence | AM-05, AM-07, CR-01–03, CR-10, CR-13 |
| OD-R3-02 | Text/array model | `TText`/`TArray` variable model vs `RText`/`RNumArray` object model; command-name set (`AppendItem` vs `Append`) | Variable model, TOC/S26 names | S26, S34; S13/S15 bodies variant | AM-06, CR-04, CR-05 |
| OD-R3-03 | Canonical profile ratification | Accept `01` §3 canonical profile as the R4 baseline | Accept as proposed | All specification documents | AM-05, AM-06, AM-07 |
| OD-R3-04 | Operator precedence | `*`/`/` equal precedence left-to-right vs conventional | Equal precedence, left-to-right | S17, S26 (4149) | AM-11, CR-06 |
| OD-R3-05 | `switch`/`translate` admission | Admit `switch` (and fix syntax) vs exclude; `translate` status | Admit `switch` with S08 syntax; `translate` deferred | S08, S23 | AM-09, AM-39, AM-50, CR-12 |
| OD-R3-06 | Memory management | Collector mechanism and lifetime rules | No proposal — owner decision required | S05 claim only | AM-52 |
| OD-R3-07 | Overflow / safety-check defaults | Default checked vs unchecked; safety-check catalogue | Default checked; `Unchecked` opt-out | S05, S32 | AM-12, AM-32, AM-14, CR-15 |
| OD-R3-08 | Entry point | `Info InitCommand` vs `SetInitCmd`; mandatory status | `Info InitCommand` (configuration model) | S27, S26 | AM-25, CR-07 |
| OD-R3-09 | Error propagation | Unwinding vs local handling; `ErrorResponse` scope | No proposal — owner decision required | S06 | AM-57 |
| OD-R3-10 | Pointer/reference model | Reference/pointer distinction, pointer creation, arithmetic | References typed/checked; pointers raw/unchecked | S18, S41 | AM-44, AM-47, AM-48 |
| OD-R3-11 | `GetSize` units | Bytes vs characters | No proposal — owner decision required | S42, S26 | AM-36, AM-41, AM-42, CR-08 |
| OD-R3-12 | Standard-library scope | Which modules/commands are in the R4 baseline (MText/MArray/MURL documented subset vs S22 index vs announcements) | Documented subset only | S10, S13, S15, S16, S22 | AM-08, AM-60, AM-61, AM-63, CR-14 |
| OD-R3-13 | Bare `uint`/`int` width | Fixed width for bare `uint`/`int` | No proposal — owner decision required | S26, S40 | AM-18 |

## Decision dependencies

- OD-R3-01 gates OD-R3-02, OD-R3-03 (canonical spelling determines which model names are canonical).
- OD-R3-04 gates the grammar's precedence productions (`03` §4) — the grammar as written assumes equal precedence; if R4 chooses conventional precedence, `03` §4 and `EXP-030` must be revised.
- OD-R3-05 gates `03` §5 `switch-block` production (currently flagged `PROPOSED`).
- OD-R3-06, OD-R3-09, OD-R3-10, OD-R3-11, OD-R3-13 have no R3 proposal; R4 must supply the decision before R5 freeze.
- No owner decision is required for CR-09/CR-11 (resolved by evidence) or for CR-01's semantics (S39 equivalence; only spelling is OD-R3-01).

## Deferred (not owner decisions)

- AM-23 (default parameter passing) is deferred to architecture/implementation (D1), not an owner reconstruction decision.
- All `UNRESOLVED — INSUFFICIENT EVIDENCE` entries without an owner-decision link are evidence gaps, not decisions; they may be revisited only by new admitted evidence, which R3 does not reopen.
