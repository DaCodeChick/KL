# 08 — Commands and Functions

**Sources:** S03 (command implementations), S07 (functions), S02
(command/function references), S18 (pointer commands), S09, S26.
All claims labelled.

## 1. Commands vs functions

| | Command | Function |
|---|---|---|
| Invocation | line: `Name params;` | inside expression: `Name[operands]` |
| Nesting | flat list; cannot nest invocations | hierarchical tree |
| Side effects | often | none (documented for intrinsics) |
| Return | 0 or many outputs | exactly 1 return value |
| Use | anywhere in an implementation | only within a command invocation (in an expression) |

**DOCUMENTED** (S07 Differences Between Functions and Commands; S09).
User-defined function implementations: definition page absent — see §6.

## 2. Defining a command implementation

- `cmd Name; … ecmd [Name];` inside a `module … emodule` block.
  The implementation is the list of invocations executed on invocation.
  **DOCUMENTED** (S03).
- `ecmd`/`emodule` optional ender name must match exactly (compiler
  error otherwise). **DOCUMENTED** (S03).
- Invoker/invokee terminology: the invoking implementation is the
  *invoker*; the invoked one is the *invokee*. **DOCUMENTED** (S03).
- `Stub` option (S02): a command with no body other than parameter
  definitions, used as a signature template, no code generated. See §6.
  Whether `Stub` is a parameter of `cmd`/`Command` in the lowercase form
  is **UNDOCUMENTED** (S02 uses only the capitalised form).

## 3. Parameters

### 3.1 Directions

Three distinct kinds (S03): **input** (unidirectional incoming),
**output** (unidirectional outgoing), **in/out** (bidirectional).
Terminology is precise: "input parameter" means input *only*; "incoming"
means input **or** in/out; likewise "output" vs "outgoing".
**DOCUMENTED** (S03 Parameters).

- Declared via `prm name, type;`, output via `Out[type]`, in/out via
  `InOut[type]` in the type expression. **DOCUMENTED** (S03, S24).
- Input values are **copied** into the implementation; modifying an
  input parameter does not affect the invoker. **DOCUMENTED** (S03).
- Output values are copied back **when the implementation returns**.
  Setting an output parameter does not directly modify the invoker's
  variable. **DOCUMENTED** (S03).
- Parameter initial/default values work like `var` (compile-time
  constant; default zero/null). **DOCUMENTED** (S03).

### 3.2 Reference parameters (value vs reference)

The corpus is unusually explicit here (S03 "Incoming and Outgoing
References"):

- A reference parameter's direction governs the **reference**, not the
  target. An incoming reference parameter copies the reference; the
  target is **not** copied. Modifying the *target* through an input
  reference **is** visible to the invoker; reassigning the reference
  itself is not. **DOCUMENTED** (S03).
- An outgoing reference parameter transfers the reference on return; the
  invoked command may create a new value and pass it via an output /
  in-out reference. **DOCUMENTED** (S03).
- An input reference parameter may be used to write outgoing *data*
  (e.g. fill a text object the invoker supplied) — direction describes
  the reference's travel, not the data's. **DOCUMENTED** (S03).
- Naming conventions `in*`/`out*`/`io*`/`src*`/`dst*`/`sd*` (see `07` §2)
  are **convention only** (S03). Whether `src*`/`dst*` imply read-only /
  write-only enforcement is **UNDOCUMENTED** (AM-43).

### 3.3 Omission and named invocation

- Omit a value with `Omit` or a blank slot. Omitted incoming parameter:
  keeps its initial value. Omitted outgoing parameter: value is set but
  not transferred (no dummy variable needed). The implementation cannot
  tell omission from supplying the initial value. **DOCUMENTED** (S03).
- Named invocation `Name inNumB: 46, inNumA: 123;` — any order if all
  named; mixed named/positional must stay in definition order.
  **DOCUMENTED** (S03).
- `@output` shortcut: `**** TO DO ****` (S25) — **not documented as
  available**. See AM-27.

### 3.4 Parameter counts and variadic commands

- Whether a command may be invoked with *fewer* parameters than defined
  (other than via `Omit`) or with extra parameters is **UNDOCUMENTED**.
  S02 states "a value must be supplied for each parameter" for command
  references — **INFERRED** that the same holds generally, but the
  `Omit` mechanism already covers "supplying" a placeholder.
- Variadic *commands* are not documented (only variadic *functions*,
  S07). See AM-47.

## 4. Intrinsic / built-in commands documented in the corpus

Only a handful of non-module commands are defined anywhere:

- `set` / `Set`, `incr`, `decr`, assignment shortcuts (S25); `inc` in
  S06's retry example (third spelling — AM-63).
- `if`/`elif`/`else`/`eif`, `ifnot`, `goto`, `loc`, `repeat`/`erepeat`,
  `break`, `continue`, conditional gotos `GotoIf`, `GotoIfNot`,
  `GotoIfEQZ`, `GotoIfNEQZ`, `GotoIfDecr` (S08).
- `ErrorResponse`, `ContinueError`, `CancelError`, `Finally` (S06).
- `translate`/`etranslate`/`aso`, `ntranslate`, `ntranslaterev`,
  `translation`/`etranslation` (S23).
- `Invoke` / `ivk` for command references (S02).
- Pointer commands: `MakePtr`, `Set` (→ `SetTarget` on pointers),
  `SetTarget`, `SetPtr`, `SetPtrNull`, `MovePtrFwd`, `MovePtrBack`,
  `IncrPtr`, `DecrPtr`, `Load`, `Store` (S18).
- Subset commands (old model): `SetSubsetRange`, `SetSubsetExtent`,
  `GetSubsetRange`, `GetSubsetExtent`, `MakeSubsetRange`,
  `MakeSubsetExtent`, `DisableSubset` (S20 — superseded intent).
- `SetInitCmd` (S26 only, EXAMPLE-SUPPORTED): selects the first command
  to run. No documentation page defines it. See AM-15.

**There is no complete built-in command catalogue in the corpus.**
Module commands (MText, MArray, MURL, MError, MCLI, MFile, …) are
catalogued in `12`; most are TOC-only or example-only.

## 5. Command invocation parameter rules

- Parameters are "information to pass to the command"; most are input,
  some output, some in/out. **DOCUMENTED** (S09).
- Output parameters require a destination storage location, not an
  expression. **DOCUMENTED** (S09).
- Which parameter forms a given command accepts (expression vs variable
  vs reference) is per-command documentation — mostly absent. See `12`.

## 6. Command and function references

- A **Command Reference** refers to a Command Implementation and can
  invoke it (S02). It is typed by a *signature template*: a `Stub`
  command with the desired parameters, e.g.
  `RefN[MyProgram.ActionCmd]`. The reference may be set (via `set`) to
  any implementation with the same/compatible parameters.
  **DOCUMENTED** (S02).
- Invocation via reference: `Invoke` command (shortcut `ivk`); first
  parameter is the reference, rest are passed through. **DOCUMENTED**
  (S02).
- **Function References** are analogous for Function Implementations.
  `Invoke` is both a command (command references) and a function
  (function references, `Invoke[inAction, …]`); the function's return
  value is the invoked function's return value. **DOCUMENTED** (S02).
- The S02 examples use the capitalised syntax generation
  (`Module`/`Command`/`Parameter`/`Variable`/`Function`/`Return`) and
  `Stub` after the name. Whether lowercase equivalents exist is
  **UNDOCUMENTED** (AM-05, AM-09).
- "Same or compatible parameters" — compatibility rules are
  **UNDOCUMENTED** (AM-35). Passing a command by value (e.g.
  `MyProgram.PerformOperation 1000, MyProgram.StdAction;`) is shown in
  S02 as a parameter of type `Ref[MyProgram.ActionCmd]` — **DOCUMENTED
  by example**; the general rule for when a bare command name is a
  reference value is unstated.
- Recursion: not addressed anywhere in the corpus. **UNDOCUMENTED**
  (AM-48).

## 7. Functions (intrinsic)

See `06` for the complete intrinsic function catalogue, notation, and
evaluation rules. User-defined functions are documented only via S02's
`Function … Return … EndFunction` examples and S10's absent
`func-impls.html` link. **Function-implementation definition, return
semantics, parameter handling, and naming are UNDOCUMENTED** (AM-09).
The intrinsic functions are the only functions whose behaviour this
research can state.
