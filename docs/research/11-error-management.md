# 11 — Error Management

**Sources:** S06 (authoritative), S01 (overflow as error), S07
(Checked/Unchecked), S18 (null-pointer exception), S05 (no-crash claim),
S13/S15 (module error names), S26 (no error handling shown).
All claims labelled.

## 1. Error model

- An error occurs when a command is unable to complete its action
  (missing file, out-of-range number, …). Normally code need not check
  errors explicitly; the action is aborted and an error message is
  displayed. **DOCUMENTED** (S06).
- A failing command **does not return**; control transfers to an
  `ErrorResponse` section (see §3). **DOCUMENTED** (S06).
- This replaces return-code checking, which S06 describes as tedious
  (hundreds/thousands of checks). **DOCUMENTED as rationale** (S06).

## 2. Error objects and `MError`

- `MError.Create outRef, inType;` creates an error object (usually only
  to initiate an error). **DOCUMENTED** (S06).
- Accessors (all **DOCUMENTED**, S06): `MError.GetType`/`SetType`
  (uint32 type), `MError.GetHostErrID`/`SetHostErrID` (host OS error ID,
  stored as sint32, host-dependent interpretation),
  `MError.GetOptions`/`SetOptions` (`MError.kOption.Fatal` = terminate
  after reporting; `MError.kOption.Silent` = do not report),
  `MError.GetOperation`/`SetOperation` and `MError.GetExtraNumber`/
  `SetExtraNumber` (uint32, "unused … for your own purposes"),
  `MError.GetInfoText`/`SetInfoText` (short text, e.g. file name).
- Initiating errors: `MError.Fail MText.kError.MaxLimit;` (type only)
  or build an object then `MError.Fail errInfo;`. **DOCUMENTED** (S06).
- `MError.FailIf condition, errorType;` ≡ `if condition; MError.Fail …; eif;`
  (S06 example). **DOCUMENTED**.
- **UNDOCUMENTED:** the actual error-type constants (`MText.kError.*`,
  `MError.kOption.*`, `MError.kModule.*`) have no definitions in the
  corpus; `MError`'s command list is not otherwise documented (no MError
  page in S10). See AM-56.

## 3. `ErrorResponse` sections

- Syntax: `ErrorResponse; … ContinueError;` (or `CancelError;`) placed
  **at the end** of a command implementation; **only one** per
  implementation. **DOCUMENTED** (S06).
- On error in the current implementation, control goes to its
  `ErrorResponse`; if none, to the invoker's, then the invoker's
  invoker, and so on up the invocation chain. If none exists anywhere,
  a **hidden base `ErrorResponse`** displays an error message.
  **DOCUMENTED** (S06).
- `ContinueError` transfers to the *next* `ErrorResponse` up the chain
  (the invoker at the time of invocation — which may differ per call);
  `CancelError` returns immediately from the current implementation.
  Either may appear *within* the section, not only at the end, but the
  section must end with one of them. **DOCUMENTED** (S06).
- Optional parameters: `ErrorResponse errType;` creates a **new**
  variable holding the error type number; `ErrorResponse null, errInfo;`
  (first parameter `null` to skip) creates a new variable holding a
  reference to the error object. Modifying the object (e.g.
  `MError.SetOperation`) changes what `ContinueError` passes on.
  **DOCUMENTED** (S06).
- An error **inside** an `ErrorResponse` is treated as if that
  implementation had no `ErrorResponse`: automatic continuance, new
  error overwrites the old; the section is not re-entered.
  **DOCUMENTED** (S06).
- `goto` out of an `ErrorResponse` is permitted and effectively cancels
  the error (retry pattern). **DOCUMENTED** (S06).
- The `ErrorResponse` section may use any variables defined in the
  implementation, including those defined above it. **DOCUMENTED** (S06).
- **UNDOCUMENTED:** whether an error skips only the remainder of the
  *command* or of the *implementation* before transferring — S01 says
  "the remainder of the command where the error occurred is skipped";
  S06's examples skip the remainder of the *implementation* (all
  following commands). The two are consistent if "command" means
  "command implementation", but the corpus never states this explicitly.
  See AM-57.

## 4. `Finally`

- `Finally; …` runs whether or not an error occurred (cleanup pattern).
  **Mutually exclusive** with `ErrorResponse` in one implementation.
  **DOCUMENTED** (S06).
- Error inside `Finally` entered via error = as error inside
  `ErrorResponse`; error inside `Finally` entered normally = as error
  outside any handler. **DOCUMENTED** (S06).
- **UNDOCUMENTED:** `Finally` placement (end only? one per impl.?), and
  whether `ContinueError`/`CancelError` are meaningful in `Finally`.
  S06 does not state them. See AM-58.

## 5. Error-type number format

- A `uint32`: upper 16 bits = module ID, lower 16 bits = specific error.
  Displayed as `module/error` (e.g. two numbers with `/` between).
  **DOCUMENTED** (S06 Format of Error Type Numbers).
- Program-specific types: module part = `MError.kModule.Program`
  (already shifted 16 bits); lower 16 bits should be ≥ 128 (0–127
  reserved for generic errors). Example uses `enum kMyError, uint32;`
  with `val BadSeafood, MError.kModule.Program | 128;`. **DOCUMENTED**
  (S06). The module-ID assignments for `MText`, `MMemory`, etc. are
  **UNDOCUMENTED**.

## 6. Error safety levels (S06)

Five levels, best to worst: **Never fails** (guaranteed success);
**Strong safety** (commit/rollback: failure has no observable side
effects); **Basic safety** (may fail and partially modify, but stored
data remains valid); **Weak safety** (invalid data may be stored, no
crash); **No safety** (may crash). S06 recommends basic as minimum,
strong preferred, and gives a worked reorder/temporary-variable example.
**DOCUMENTED** (S06). These are author guidelines for command authors,
not compiler-enforced checks — nothing in the corpus suggests the
compiler verifies safety levels. **INFERRED.**

## 7. Arithmetic overflow as error

- Overflow triggers an overflow error, catchable via `ErrorResponse`;
  uncaught → message, program not terminated, remainder skipped.
  **DOCUMENTED** (S01, S06).
- `Checked[expr]` / `Unchecked[expr]` toggle overflow checking for
  applicable functions; nesting does not override. **DOCUMENTED** (S07).
  Which functions are applicable and what unchecked does are
  **UNDOCUMENTED** (AM-12). "Circular add" wraps without error
  (S01) — syntax **UNDOCUMENTED**.
- Module errors named in S13/S15 bodies: `MArray::kError::NullObject`,
  `IncorrectObjectType`, `InvalidSubset`, `InvalidOrdinal`, `MaxLimit`,
  `MMemory::kError::Insufficient` (S13); `MText::kError::*` likewise
  (S15). These are old-model names; whether they map to the S06 error
  object model is **AMBIGUOUS** (AM-06, AM-56).

## 8. What errors do *not* cover

- Pointer dereference of a null/invalid pointer **crashes** (S18) —
  outside the error system. The S05 claim that KL programs cannot crash
  is therefore qualified: it holds (per the author) only "unless safety
  checks are disabled" and excluding pointer misuse. See AM-11.
- Compile-time errors (range checks on constants, `ecmd` name mismatch,
  unknown character names, `ErrorResponse` misuse) are mentioned in
  passing but no diagnostic model is documented. **UNDOCUMENTED** (AM-59).
- S26 contains **no** `ErrorResponse`, `MError`, or overflow handling —
  the only example is error-free, so error behaviour is **not**
  example-supported. **EXAMPLE-SUPPORTED: none.**
