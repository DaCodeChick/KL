# 11 — Error Management

Evidence: S06 (MError, `ErrorResponse`), S15/S13 (error lists), S27 (compiler errors in Configurations), S28/S34 (admitted pages). All claims labelled.

## 1. The `ErrorResponse` model

- `ERR-001` — `ErrorResponse` wraps a command invocation; on error it selects a response path. **DOCUMENTED** (S06).
- `ERR-002` — Responses include `ContinueError` (resume after the error) and `CancelError` (abort the current implementation). **DOCUMENTED** (S06).
- `ERR-003` — `Finally` runs unconditionally after the protected invocation. **DOCUMENTED** (S06).
- `ERR-004` — Error codes are enumerated (`enum kMyError` — the only `enum` evidence in the corpus). **EXAMPLE-SUPPORTED** (S06).
- `ERR-005` — Error propagation across command boundaries (who catches, whether errors unwind) is **UNDOCUMENTED** (AM-57).

## 2. `MError`

- `ERR-010` — `MError` provides error-manipulation commands (error lists, codes, options). **DOCUMENTED** (S06).
- `ERR-011` — `MError.kError.*`, `MError.kOption.*`, `MError.kModule.*` constants are referenced, never defined. **UNDOCUMENTED** (AM-56).
- `ERR-012` — No standalone MError page exists in S10's index; evidence is S06 only. **DOCUMENTED** (S10, S06).

## 3. Error lists in module commands

- `ERR-020` — `MText::Append` returns an error list (S15); `MNumArray::Insert` with `inAtOrdinal > count` produces an `InvalidOrdinal` error (S13). **DOCUMENTED** (S15, S13).
- `ERR-021` — Whether module-command errors integrate with `ErrorResponse` is **UNDOCUMENTED**.

## 4. Compile-time errors

- `ERR-030` — End-ender name mismatch → compiler error. **DOCUMENTED** (S03, S28).
- `ERR-031` — Unknown character name → error message. **DOCUMENTED** (S12).
- `ERR-032` — Constant outside declared `var` range → disallowed at compile time. **DOCUMENTED** (S25).
- `ERR-033` — Duplicate `Info` type in a `Configuration` → compiler error (except multi-allowed types). **DOCUMENTED** (S27).
- `ERR-034` — Missing mandatory `Info Name` → compiler error. **DOCUMENTED** (S27).
- `ERR-035` — Diagnostic format, recovery strategy, and error-code system are **UNDOCUMENTED** (AM-59).

## 5. Runtime safety

- `ERR-040` — The no-crash guarantee is conditioned on "safety checks" being enabled (S05). **DOCUMENTED** as conditional claim.
- `ERR-041` — The safety-check catalogue, defaults, and configuration mechanism are **UNDOCUMENTED** (AM-14 partially clarified by S27 Configurations; the check list itself is still absent).
- `ERR-042` — Pointers bypass safety checks by design (S18). **DOCUMENTED**.

## 6. Error-model status

| Aspect | Status |
|---|---|
| `ErrorResponse`/`ContinueError`/`CancelError`/`Finally` | `DOCUMENTED FEATURE` |
| Error propagation | `UNDOCUMENTED` (OD-R3-09) |
| `MError` constants | `UNDOCUMENTED` |
| Compile-time errors | `DOCUMENTED FEATURE` (examples) |
| Diagnostic format | `UNDOCUMENTED` |
| Safety-check catalogue | `UNDOCUMENTED` |
