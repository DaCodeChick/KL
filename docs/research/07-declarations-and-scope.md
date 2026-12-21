# 07 — Declarations and Scope

**Sources:** S25 (variables), S03 (parameters, modules), S19 (records),
S06 (`enum` example), S09 (names), S08 (`loc`), S24 (types), S26.
All claims labelled.

## 1. Declaration commands

Every declaration is a command invocation (S09, S03). Documented forms:

| Declaration | Syntax | Scope / lifetime |
|---|---|---|
| Module | `module Name; … emodule [Name];` | Groups command implementations, records, etc. Command implementations cannot be defined outside a module (S03). |
| Command implementation | `cmd Name; … ecmd [Name];` | Body = invocations of other commands. |
| Parameter | `prm name, type [, initial];` | Inside a command implementation; same syntax as `var` (S03). |
| Local variable | `var name, type [, initial];` | Inside a command implementation (S25). |
| Record definition | `record TName; atr …; erecord;` | Definition only; no instance created. |
| Tuple definition | `tuple TName; atr …; etuple;` | Definition only. |
| Attribute | `atr name, type [, initial];` | Inside record/tuple. |
| Attribute alias | `alias newName, attribute;` | After the attribute definition (S19). |
| Enumeration | `enum name, type; val Name, value; eenum;` | Single example only (S06). |
| Translation definition | `translation Name; aso …; default …; etranslation;` | S23. |
| Location | `loc name;` | Inside a command implementation, target of `goto`. |

- Optional ender names (`ecmd Test;`, `emodule MyProgram;`) must match
  exactly or the compiler errors. **DOCUMENTED** (S03).
- **Placement rules beyond the above are UNDOCUMENTED** — e.g. may
  `record` appear outside a module? May `var` appear inside `if` (yes —
  see §3)? May declarations appear after statements? S25/S08 imply yes
  for `var` in `if`/loops, but no general rule is stated. See AM-42.

## 2. Naming rules for declarations

- Variable names: first character lowercase `a–z` or `_`; thereafter
  letters/digits/`_`; case-sensitive; 1 char minimum; maximum only known
  to be 63–255. **DOCUMENTED** (S25).
- Command implementation names, module names, record/tuple names:
  capitalised by convention (`MyProgram`, `Test`, `TPerson`); the corpus
  never states a first-character rule for these. **INFERRED (convention
  only)** — see AM-17.
- Parameter naming conventions (S03): `in*` = input, `out*` = output,
  `io*` = in/out, `src*` = input reference, read-only target,
  `dst*` = input reference, write-only target, `sd*` = input reference,
  read-and-write target. **DOCUMENTED as convention** ("by convention it
  should be defined as …"). Whether the compiler enforces any of this is
  **UNDOCUMENTED** (AM-43).
- Location names "have the same restrictions as variable names"
  (S08). Duplicate location names are forbidden (within a command
  implementation — scope stated as "there cannot be 2 locations with the
  same name"; **INFERRED** per-implementation).
- Record definitions "usually named beginning with a capital letter T
  for Type" (S19) — convention, not rule.
- Full-path names disambiguate same-named items in different parents
  (S25). Full path of a variable = `Module.Cmd.var`; of a builtin command
  = root namespace. **DOCUMENTED** (S25).

## 3. Scope and visibility

- A variable is usable **from its `var` command to the end of the
  Command Implementation**, "regardless of whether it is defined inside
  an `if` section (or inside a loop)". **DOCUMENTED** (S25).
- **No duplicate variable names in one Command Implementation**, even in
  different `if` sections. **DOCUMENTED** (S25). The same name in
  different command implementations is fine (S25 example).
- Parameters are like local variables plus copy-in/copy-out (S03) —
  therefore, **INFERRED**, a parameter and a local share one namespace in
  an implementation (the corpus does not state this explicitly; AM-42).
- Record attribute scope: attributes belong to the definition; access is
  via a reference/variable plus dot name (S19, S25 examples
  `set info.isVisible, true;` — dot-access details are `TO DO`, AM-10).
- Module scope: command implementations are invoked as
  `Module.Command` (S03, S26). Unqualified invocation of a command in the
  same module: S03's `AnotherCmd` invokes `MyProgram.Test` (qualified);
  S08/S26 use bare `MCLI.Output` / `goto` / `if`. Whether bare
  same-module names resolve is **UNDOCUMENTED** (AM-44).
- Forward references: tuple definitions may be used before their textual
  definition; evaluation is deferred until all tuple names are registered
  (S19 Order of Evaluation, with a numbered example). **DOCUMENTED** for
  tuples; general forward-reference rules for commands/records are
  **UNDOCUMENTED** (AM-45).

## 4. Initialisation and pre-initialisation

- `var` third parameter = initial value, **required to be compile-time
  determinable** (constant or compile-time expression; not another
  variable, not a runtime-only expression). **DOCUMENTED** (S25).
- If omitted: zero / empty / null by type; **null preferred over zero**
  when both possible. Same rule for `prm` (S03) and `atr` (S19).
  **DOCUMENTED**.
- `var` generates **no instruction**. All variables are pre-initialised
  in a single step **when the Command Implementation is invoked**,
  every invocation — not at the `var` line, not only the first time.
  **DOCUMENTED** (S25 Initial Value).
- Consequences (documented intent): eliminates uninitialised-value
  mistakes; initialisation cost is paid per invocation. **DOCUMENTED**
  (S25).
- Reference-variable initial values: in the obsolete S21 model the only
  possible initial value was `null`. In the current model (S24/S26),
  `var widgey2, RefN TSuperWidget, null;` (S19) and
  `var openedFile, Ref TFile;` (S26, **no** initial value) both occur.
  Whether a non-null constant initial value is ever legal is
  **UNDOCUMENTED** (AM-46).
- `var` initial value for a record attribute (`atr`): same
  compile-time-constant rule. **DOCUMENTED** (S19).

## 5. Silent upgrading (locals and parameters only)

- The compiler may silently upgrade a local variable/parameter to a
  bigger size (e.g. `TUInt16` → `TUInt32`); declared size is a **minimum**.
  Compile-time constant-range checking still uses the declared size, but
  the runtime value may exceed it; programmers must not rely on either.
  S25's example states an upgraded `TUInt8` may be a `TUInt32` "with
  32-bit arithmetic being performed (and with 32-bit overflow checking)".
  **Not** applied to record attributes. **DOCUMENTED** (S25 Silent
  Upgrading of Size). See `05` §7, `06` §7 (AM-36).

## 6. `set`, assignment shortcuts, increment/decrement

- `set dest, value/expression;` (also `Set`). Copy semantics: setting a
  variable to another variable's value copies the content; the variables
  do not become linked. **DOCUMENTED** (S25).
- `=` shortcut: `n = 123;` ≡ `set n, 123;`; left side name (dotted
  allowed), right side expression. **DOCUMENTED** (S25).
- Compound shortcuts: `+=`, `-=`, `*=`, `/=`, `%=`, `&=`, `^=`, `|=`,
  `<<=`, `>>=` (complete list in S25). **DOCUMENTED** (S25).
- `incr`/`decr` commands (1 parameter) and postfix `++`/`--`:
  `n++;` ≡ `set n, n + 1;`. **DOCUMENTED** (S25). Assignment/`++` forms
  are **invalid inside expressions**. **DOCUMENTED** (S25). S06's retry
  example additionally uses a third spelling, `inc retryCount;` —
  whether `inc` is an alias or an example error is **UNDOCUMENTED**
  (AM-63).
- Capitalisation: paired full/shortcut spellings are **DOCUMENTED** —
  S25: "the 'Set' (or 'set') command", "'Increment' (or 'incr')";
  S08: "You can use either the full name or the shortcut name" (`If`/`if`,
  `IfNot`/`ifnot`, `ElseIf`/`elif`, `Else`/`else`, `EndIf`/`eif`); S07:
  `True`/`true`, `Null`/`null`, `False`/`false`. What remains
  **UNDOCUMENTED** is whether these are distinct registered names or
  case-insensitive aliases of one name (S09 says *names* are
  case-sensitive). See AM-24.

## 7. Enumerations

- Only one example exists: `enum kMyError, uint32; val BadSeafood,
  MError.kModule.Program | 128; … eenum;` then `MError.Fail
  kMyError.BadSeafood;` (S06). **EXAMPLE-SUPPORTED / DOCUMENTED-by-example.**
- Whether `val` values must be compile-time constants, whether they are
  auto-numbered, whether an enum defines a new type or just named
  constants, and how enum values convert to integers are all
  **UNDOCUMENTED** (AM-25). S07/S09 mention "enumerations" as a source
  of named constants without defining the mechanism.
- The HCLibDoc index lists 20 enumerations (S22, e.g.
  `CUrl.TPathItemType`, `CText.TCaseStyle`), and S26 uses
  `MURL.TPathItemType.kGoParent` — **EXAMPLE-SUPPORTED** that
  module-qualified enum types exist, but their definition syntax is
  absent.

## 8. Declarations in the example program (S26)

`module MyProgram;` … five `cmd` blocks … `emodule MyProgram;` then
top-level `SetInitCmd MyProgram.Initialize;`. Parameters `prm inMsg,
Ref[TText];`, `prm outTest, Out[uint];`. Locals declared mid-body
(after statements), including a `var` + `set` on the same line
(`var a, uint; set a, 6275 * 100;`). **EXAMPLE-SUPPORTED** for
interleaved declaration/statement order. The entry-point command
(`SetInitCmd`) is undocumented elsewhere — see `08`/`13`, AM-15.
