# 08 — Control Flow

Evidence: S08 (if/repeat/goto/switch), S33 (While/EndWhile, Early Return — admitted in R2), S28 (Return), S26 (usage). All claims labelled.

## 1. Conditional: `if` / `elif` / `else` / `eif`

- `CTL-001` — `if ⟨condition⟩; … [elif ⟨condition⟩; …] [else; …] eif;`. **DOCUMENTED** (S08, S26).
- `CTL-002` — Conditions are boolean expressions evaluated in order; first true branch executes; `else` executes if none. **DOCUMENTED** (S08).
- `CTL-003` — `elif` may repeat; `else` is optional. **DOCUMENTED** (S08, S26).

## 2. Counted repetition: `repeat` / `erepeat`

- `CTL-010` — `repeat ⟨count⟩; … erepeat;` executes the body `count` times. **DOCUMENTED** (S08, S26).
- `CTL-011` — The count expression is evaluated once (S26 `PrintURL` relies on this with manual index increments). **INFERRED** (S26 usage; see `EXP-022`).
- `CTL-012` — A count of zero executes the body zero times. **INFERRED** (no admitted example; natural reading of S08).
- `CTL-013` — `repeat` is convertible to `goto`-based form by the compiler (S08 decompiler note). **DOCUMENTED** as note.

## 3. Conditional repetition: `while` / `ewhile`

- `CTL-020` — `while [⟨condition⟩]; … ewhile [⟨condition⟩];` — the condition may be supplied to `while` (pre-test) or to `ewhile` (post-test, body executes at least once), but not both. **DOCUMENTED** (S33, admitted in R2) — resolves AM-16.
- `CTL-021` — The condition is re-evaluated each iteration. **DOCUMENTED** (S33).
- `CTL-022` — The compiler converts `while`/`ewhile` to `GotoIf`/`GotoIfDecr`-style sequences, choosing pre- or post-test form freely. **DOCUMENTED** (S33, S08).
- `CTL-023` — `While`/`EndWhile` capitalised forms are the compiler-tree variant; `ewhile` is the shortcut. **DOCUMENTED** (S33).

## 4. Switch / translate

- `CTL-030` — `switch` with `case`/`default` is **PROPOSED** (S08 examples; S23 unfinished page shows `default:` with colon and range case `300 .. 399`). Syntax variants conflict (colon vs no colon, `eswitch` ender). **CONTRADICTORY** (CR-12). Owner decision OD-R3-05.
- `CTL-031` — Multi-value switch (`switch a, b; case 1, 60;`) and nested switches are shown as patterns in S08. **EXAMPLE-SUPPORTED** as patterns only; status `PROPOSED`.
- `CTL-032` — `translate`/`aso` mappings must be compile-time determinable (S23). **DOCUMENTED** (S23). `translate` implementation (lookup table, binary search, hashing, if-chains) is compiler-chosen. **DOCUMENTED** (S23).
- `CTL-033` — Whether `switch`/`translate` are distinct features or one feature with two syntaxes is **AMBIGUOUS** (AM-09, AM-39, AM-50).

## 5. Unconditional transfer

- `CTL-040` — `goto ⟨label⟩;` transfers control to `loc ⟨label⟩;`. **DOCUMENTED** (S08, S26).
- `CTL-041` — Labels are `loc ⟨name⟩;`. **DOCUMENTED** (S08, S26).
- `CTL-042` — `goto` is documented as legitimate, not deprecated (S33's Dijkstra discussion). **DOCUMENTED** (S33).
- `CTL-043` — Forward and backward `goto` are both permitted. **DOCUMENTED** (S08).

## 6. Loop control

- `CTL-050` — `break [⟨count⟩];` exits the innermost enclosing loop; `break n` exits `n` nested loops. The count must be a constant. **DOCUMENTED** (S08).
- `CTL-051` — `continue;` proceeds to the next iteration. **DOCUMENTED** (S08).
- `CTL-052` — `break`/`continue` outside a loop are **UNDOCUMENTED** (presumably compile-time errors; not stated).

## 7. Return

- `CTL-060` — `return;` (command) / `return ⟨expression⟩;` (function) terminates the current implementation and returns to the invoker. **DOCUMENTED** (S33, S28).
- `CTL-061` — `return` may appear multiple times; execution after a `return` does not occur. **DOCUMENTED** (S33).
- `CTL-062` — Falling off the end of a command implementation is equivalent to a `return` at the end. **DOCUMENTED** (S33).
- `CTL-063` — `return` within a loop exits the implementation, not just the loop. **DOCUMENTED** (S33: equivalent to `goto` to the end of the implementation).

## 8. Control-flow summary

| Construct | Status |
|---|---|
| `if`/`elif`/`else`/`eif` | `DOCUMENTED FEATURE` |
| `repeat`/`erepeat` | `DOCUMENTED FEATURE` |
| `while`/`ewhile` | `DOCUMENTED FEATURE` (S33) |
| `switch`/`case`/`default` | `PROPOSED` (OD-R3-05) |
| `translate`/`aso` | `UNFINISHED` (S23) |
| `goto`/`loc` | `DOCUMENTED FEATURE` |
| `break`/`continue` | `DOCUMENTED FEATURE` |
| `return` | `DOCUMENTED FEATURE` |
