# 07 — Commands and Functions

Evidence: S03 (commands/parameters), S28 (command implementations, admitted in R2), S34 (variables), S26 (usage), S32 (options, admitted in R2). All claims labelled.

## 1. The command model

- `CAL-001` — Everything is a command invocation. **DOCUMENTED** (S09). There are no separate statement forms beyond invocations and the control commands of `08`.
- `CAL-002` — A command implementation (`cmd … ecmd`) has no return value. **DOCUMENTED** (S28, S34) — resolves AM-03 (see `17`).
- `CAL-003` — A function implementation (`func … efunc`) returns a value via the `Return` command. **DOCUMENTED** (S28).
- `CAL-004` — Commands and functions are distinguished by the `Return` command's arity: zero parameters in a command, one parameter in a function. **DOCUMENTED** (S28, S33 Early Return).

## 2. Command implementations

- `CAL-010` — `cmd ⟨name⟩ [, ⟨options⟩] ; … ecmd [⟨name⟩] ;`. **DOCUMENTED** (S28, S26).
- `CAL-011` — Options (S32): `Inline` (prefer inlining), `Unchecked` (no overflow checks), `OverloadName` (allow same-name overloads distinguished by parameters; required on *every* same-named implementation), `Export` (library visibility), `Import` (code found elsewhere), `Stub` (no code; definition only), `Predefined` (externally defined, e.g. C; enables `Import`/`Stub`). **DOCUMENTED** (S32).
- `CAL-012` — Overload resolution is by parameter signature. **DOCUMENTED** (S32 `OverloadName`). Default (no `OverloadName`): duplicate names are an error. **DOCUMENTED** (S32: "Must be specified on each and every Command Implementation with the same name").
- `CAL-013` — `Unchecked` disables overflow checking within the implementation. **DOCUMENTED** (S32). Its interaction with expression-level `Checked`/`Unchecked` (S07) is **AMBIGUOUS** (AM-12 partially clarified).

## 3. Function implementations

- `CAL-020` — `func ⟨name⟩, ⟨return-type⟩ [, ⟨options⟩] ; … efunc [⟨name⟩] ;`. **DOCUMENTED** (S28).
- `CAL-021` — `Return ⟨expression⟩;` returns a value of the declared return type. **DOCUMENTED** (S28).
- `CAL-022` — Falling off the end of a function without `Return` is **UNDOCUMENTED** (no admitted page states the behaviour; commands fall through implicitly, functions presumably error — recorded as `INFERRED` error, not rule).
- `CAL-023` — Function evaluation order and purity are **UNDOCUMENTED** (AM-28).

## 4. Invocation

- `CAL-030` — Invocation is by qualified name with positional parameters: `MyProgram.AppendSecretCodeNumber msg, 19, val;`. **EXAMPLE-SUPPORTED** (S26); rule in S03.
- `CAL-031` — Module commands are invoked as `Module.Command …`. **DOCUMENTED** (S03, S26).
- `CAL-032` — Standard-module commands are pre-available (`MText.Set`, `MCLI.Output`, `MFile.Open`) without import statements. **EXAMPLE-SUPPORTED** (S26, S03). The linkage mechanism is **UNDOCUMENTED** (AM-15 partially clarified by S32 `Import`/`Stub`/`Predefined`).
- `CAL-033` — Named-parameter invocation is **UNDOCUMENTED** (absent from all admitted sources).

## 5. Command vs function

- `CAL-040` — A command produces no value; a function produces one. **DOCUMENTED** (S28).
- `CAL-041` — The distinction is syntactic (`cmd` vs `func`) and semantic (`Return` arity). **DOCUMENTED** (S28, S33).
- `CAL-042` — Whether a command may be used in an expression position is **UNDOCUMENTED** (no admitted example does so).

## 6. Entry point

- `CAL-050` — `SetInitCmd MyProgram.Initialize;` (after `emodule`) selects the first command. **EXAMPLE-SUPPORTED** only (S26). Its arity, mandatory status, and behaviour without it are **UNDOCUMENTED** (AM-15/AM-25).
- `CAL-051` — `Info InitCommand, MyProgram.Initialize;` in a `Configuration` block (S27) is the configuration-model equivalent. **DOCUMENTED** (S27). Precedence between `SetInitCmd` and `Info InitCommand` is **CONTRADICTORY** (CR-07; owner decision OD-R3-08).
- `CAL-052` — The entry command must be a command implementation (no parameters). **INFERRED** (S26, S27 examples only).

## 7. Variant-profile forms

- `CAL-060` — Compiler-tree generation: `Command … EndCommand`, `Function … EndFunction`, `Parameter …`, `Set …` — same model, capitalised keywords. **DOCUMENTED** (S02, S18). Mapping to canonical is keyword-case only.
