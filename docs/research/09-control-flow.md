# 09 — Control Flow

**Sources:** S08 (authoritative for if/goto/repeat), S23 (switch/translate,
unfinished), S06 (ErrorResponse/Finally — summarised, detail in `11`),
S07 (condition expressions), S26 (examples). All claims labelled.

## 1. `if` / `elif` / `else` / `eif`

- `If condition; … EndIf;` executes the section iff the condition is
  true; otherwise skips it. Shortcuts: `if`/`ifnot`/`elif`/`else`/`eif`.
  **DOCUMENTED** (S08).
- `Else` is optional, at most one, and must be last. Multiple `elif`s
  allowed; conditions evaluated sequentially top-to-bottom; first true
  branch executes, later conditions not evaluated. **DOCUMENTED** (S08,
  with a 5-branch worked example).
- `IfNot` = `If` with inverted interpretation (≡ `If Not[condition];`).
  **DOCUMENTED** (S08).
- Nesting allowed; documented depth "at least 10 levels deep".
  **DOCUMENTED** (S08) — no hard maximum is stated.
- Comparison/logical operators in conditions: `==`, `!=`, `<`, `>`,
  `<=`, `>=`, `&&`, `!&&`, `||`, `!||` (S08 table; full set in `06` §3).
  Conditions are expressions, evaluated left-to-right (S08's example:
  `If a == b && x == y;` ≡ `If ((a == b) && x) == y;`).
- S26 uses `if Not[isEmpty]; … eif;` and `elif (val == 14) || (val == 15);`
  — **EXAMPLE-SUPPORTED** consistency.

## 2. Unconditional `goto` / `loc`

- `goto name;` jumps within the **current Command Implementation**,
  forwards or backwards; `loc name;` defines the destination.
  Multiple gotos may target one location; duplicate location names are
  forbidden. Location names follow variable-name restrictions.
  **DOCUMENTED** (S08).
- The corpus defends `goto` (Dijkstra 1968 letter discussed at length)
  as useful if not abused — rationale only. **DOCUMENTED as opinion**
  (S08).
- `goto` cannot jump to another command implementation. **DOCUMENTED**
  (S08). Whether `goto` may jump *into* or *out of* `if`/`repeat`
  sections, or over `var` declarations, is **UNDOCUMENTED** (AM-49).
  S26 jumps over a single statement to a `loc` after it — safe case only.
- `goto` may escape an `ErrorResponse` section, effectively cancelling
  the error (retry pattern in S06). **DOCUMENTED** (S06; see `11`).

## 3. `repeat` / `erepeat`

- `repeat; … erepeat;` with no count = infinite loop. **DOCUMENTED** (S08).
- `repeat n;` repeats `n` times; count is an expression evaluated
  **once** at start; the invoker's variable is not modified and changes
  inside the loop do not affect the iteration count. Count `0` = no
  iterations. Count is typecast to unsigned integer; negative → error.
  **DOCUMENTED** (S08).
- Nesting allowed. **DOCUMENTED** (S08).
- `break [k];` exits the current repeat (default 1); `break 2` exits two
  nested repeats. The parameter is a constant number. **DOCUMENTED**
  (S08).
- `continue;` ends the current iteration early and starts the next;
  total iteration count unchanged. Documented as equivalent to a
  `goto` to a label at the section end. **DOCUMENTED** (S08).
- `repeat` is documented as equivalent to a goto arrangement with a
  countdown variable and `GotoIfDecr` (S08). **DOCUMENTED** (as a
  semantic gloss, not as a definition).
- S26 `RepetitionTest` uses `repeat 3 + 1;` (expression count) and nested
  `repeat rowCount;` / `repeat columnCount;` with manual `itemOrd`
  incrementing in `PrintURL` — **EXAMPLE-SUPPORTED**. Note `PrintURL`
  relies on the count being captured once, since `itemOrd` (not the
  count variable) is incremented. **INFERRED** — the example is
  consistent with the documented once-only evaluation.

## 4. Conditional gotos

Two parameters: value/condition, destination name. **DOCUMENTED** (S08):

| Command | Semantics |
|---|---|
| `GotoIf` | jump if value is true (must be boolean) |
| `GotoIfNot` | jump if value is false |
| `GotoIfEQZ` | jump if value == 0 |
| `GotoIfNEQZ` | jump if value ≠ 0 |
| `GotoIfDecr` | if variable > 0, decrement it and jump; if ≤ 0, unchanged, no jump. Cannot overflow/underflow. |

- These are documented as decompiler/disassembler-friendly low-level
  forms equivalent to `if … goto … eif;` arrangements (worked example
  in S08). **DOCUMENTED** (S08).
- Whether `GotoIf*` may be used in normal (non-decompiled) programs is
  not restricted in the text. **INFERRED:** yes.

## 5. `switch` — syntax documented in two places; semantics largely undocumented

- S08's `Switch` heading itself is literally `**** MORE INFO TO BE WRITTEN ****`.
  **DOCUMENTED as a gap** — but the sections that follow it do give
  switch syntax (see below), so S23 is **not** the only switch evidence.
- S23 (self-marked unfinished) gives: `switch sourceVar; case 123; …
  case 300 .. 399; … case 2; case 5; case 7; … default: … eswitch;`
  (note `default:` **with colon** in S23, and the range case `300 .. 399`).
  **DOCUMENTED (in an unfinished page)** (S23).
- S08's **Multi-Value Switch** section ("This **proposed** feature…")
  gives complete examples: nested `switch a; case 1; switch b; case 60;
  … eswitch; … eswitch;` rewritten as `switch a, b; case 1, 60; …`, and
  `switch a, b, c;` with **stacked** `case` lines (`case true, false,
  false; case true, false, true; case true, true, false;` followed by one
  action) and `default;` (**no colon**). The **Action Switch** section
  gives a pattern: an `if/elif/else` sequence selects an `action` value,
  then `switch action; case 1; … eswitch;` performs it. **DOCUMENTED as
  proposal/pattern syntax** (S08) — neither is established behaviour.
- **Discrepancy recorded, not resolved:** S08 uses `default;` (no colon)
  in its switch examples; S23 uses `default:` (colon). Whether stacked
  cases fall through or group, whether `default` is required, whether
  `switch` values may be expressions, and whether cases are exclusive,
  are **UNDOCUMENTED** (AM-50).

## 6. `translate` / `ntranslate` (S23, unfinished page)

- `translate sourceVar, destVar; aso …; default …; etranslate;` maps
  values (numbers and/or text, named constants allowed) at compile time;
  `aso` defines an association, source value(s) → destination value.
  **DOCUMENTED** (S23).
- Forms: `aso 123, 1;`, range `aso 300 .. 399, 10;` (inclusive),
  multi-value `aso 2 5 7, 20;` (the page itself questions whether it
  should be `aso (2,5,7), 20;` — **AMBIGUOUS**, AM-51); `default 0;`
  (1-, and 3-parameter forms distinguishing below-all / in-range-miss /
  above-all). Omitted `default` leaves the destination unchanged.
  **DOCUMENTED** (S23, with the noted uncertainty).
- `translate blah;` ≡ `translate blah, blah;` (in-place).
  **DOCUMENTED** (S23).
- Named definitions: `translation Name; aso …; etranslation;` used via
  `ntranslate Name, sourceVar, destVar;` and reversed via
  `ntranslaterev` (first association wins on reverse duplicates).
  **DOCUMENTED** (S23).
- Implementation strategy (lookup table / binary search / hashing /
  if-chains) is a compiler choice based on association count.
  **DOCUMENTED as compiler freedom** (S23). All associations must be
  compile-time determinable. **DOCUMENTED** (S23).
- The page is headed `******* TO DO: IMPROVE THIS PAGE OF
  DOCUMENTATION. *******` — treat all of the above as **documented but
  unverified** (AM-51). No example in S26 uses `translate`.

## 7. Error-related control flow

`ErrorResponse` / `Finally` / `ContinueError` / `CancelError` transfer
control on error, not on condition. Full semantics in `11`. Key control
facts: an error skips the remainder of the current command and unwinds
to the nearest `ErrorResponse` in the invocation chain; `Finally` runs
on both error and normal completion but is mutually exclusive with
`ErrorResponse`. **DOCUMENTED** (S06).

## 8. Undocumented control mechanisms

- **No** `while`/`until`/`for`/`do` constructs are documented; `repeat`
  (with `break`/`continue`/`goto`) is the only loop. **DOCUMENTED by
  absence** — whether other loop forms existed is UNDOCUMENTED, but no
  evidence supports inventing them.
- Return-from-command: commands have no explicit `return` (outputs are
  via parameters); function implementations use `Return` in S02 only.
  **UNDOCUMENTED** for commands (falling off `ecmd` is the only
  documented exit). See AM-48.
- Recursion, coroutines, threads: **UNDOCUMENTED** anywhere in the corpus.
