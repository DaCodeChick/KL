# 05 — Expressions and Operators

Evidence: S07 (prefix/infix, precedence), S17 (precedence discussion), S26 (worked examples), S39/S42 (admitted KRE pages), S18 (pointers). All claims labelled.

## 1. Prefix function expressions

- `EXP-001` — Functions are invoked in prefix form: `Add[24, 62]`, `Mul[Add[24,62], Add[51,28]]`. **DOCUMENTED** (S07, S26).
- `EXP-002` — Every prefix function expression has an equivalent infix form; prefix and infix are asserted equal (`Mul[Add[24,62], Add[51,28]]` ≡ `(24 + 62) * (51 + 28)`). **DOCUMENTED** (S07, S26).
- `EXP-003` — Functions may be variadic: `Add[a, b, x, y]`, `Max[Add[a, b, x, y], 6500]`. **DOCUMENTED** (S07, S26). Variadic argument binding (how a variadic function distributes arguments) is **AMBIGUOUS** (AM-40).
- `EXP-004` — Built-in functions include `Add`, `Mul`, `Max`, `Min`, `Not`, `GetSize`, `MakeRef`, `TargetOf`, `TargetOf2`, `GetTargetSize`, `EqualTarget`, `EqualNull`, `NotEqualNull`. **DOCUMENTED** (S07, S41, S42). `GetSize` unit semantics are **AMBIGUOUS** (AM-41 partially clarified; see `12`).
- `EXP-005` — `AddProd` fuses multiply-add; compiler may use a fused-multiply-add instruction. **DOCUMENTED** (S07). `SubRev`/`DivRev`/`DivRemRev` "may be used by an optimizer". **DOCUMENTED** (S07).
- `EXP-006` — `Min[a, b, x, y + 1]` ≡ `b <? (y + 1) <? a <? x` — `<?`/`>?` chain comparisons. **DOCUMENTED** (S07, S26).

## 2. Infix operators

- `EXP-010` — Arithmetic: `+`, `-`, `*`, `/`, `%`. **DOCUMENTED** (S07, S26).
- `EXP-011` — Comparison: `==`, `!=`, `<`, `>`, `<=`, `>=`, `<?`, `>?`. **DOCUMENTED** (S07).
- `EXP-012` — Logical: `&&`, `||`, `And`, `Or`, `Not`. **DOCUMENTED** (S07). The exact precedence between `&&` and `||` is **UNDOCUMENTED**.
- `EXP-013` — Bitwise: `&`, `|`, `^`, `~`. **DOCUMENTED** (S07). S26 uses `kDecimal | kDigitGrouping3` for number-style flags — `EXAMPLE-SUPPORTED`.
- `EXP-014` — `AddProd` (fused multiply-add) as an infix operator. **DOCUMENTED** (S07).
- `EXP-015` — Pointer-comparison symbols `==#`, `!=#`, `<#`, `>#`, `<=#`, `>=#` are compiler-tree variant only. **CONTRADICTORY** (CR-01 family; `09` §5).

## 3. Evaluation order

- `EXP-020` — Arguments are evaluated **left-to-right**. **DOCUMENTED** (S07, S26). This is a normative rule of the canonical profile.
- `EXP-021` — The S26 worked example (`a=6275*100`, `b=62`, `x=51`, `y=28`, answer **4149**) independently recomputes correctly under left-to-right, equal-precedence `*`/`/` evaluation (verified in R1 `06` §7). **DOCUMENTED** (S26) with independent verification.
- `EXP-022` — `repeat` count expressions are evaluated once (S26 `PrintURL` relies on this: manual index increment inside the loop). **INFERRED** (from S26 usage; no admitted page states it as a rule).
- `EXP-023` — Short-circuit behaviour of `&&`/`||` is **UNDOCUMENTED**.

## 4. Precedence

- `EXP-030` — S17 states `*` and `/` are **NOT** given higher precedence than `+`/`-` (left-to-right, equal precedence). **DOCUMENTED** (S17, corroborated by S26's 4149 example).
- `EXP-031` — The compiler-tree generation (S07) implies conventional precedence in its infix/prefix equivalences. **CONTRADICTORY** (CR-06). Canonical profile adopts the S17/S26 left-to-right equal-precedence reading (owner decision OD-R3-04 to ratify).
- `EXP-032` — Precedence of comparison vs arithmetic, and of `<?`/`>?` chains vs other comparisons, is **UNDOCUMENTED** beyond the S07 examples.
- `EXP-033` — Unary operators (`-`, `~`, `Not`) bind tighter than binary operators. **INFERRED** (from S07 examples).

## 5. Assignment

- `EXP-040` — `set` is the assignment command: `set temperature, 19;`. **DOCUMENTED** (S25, S26).
- `EXP-041` — Declaration default: `var x, uint, 123;`. **DOCUMENTED** (S09, S25).
- `EXP-042` — Assignment *expressions* (`x = …`) are not documented as a general form; `set` is the assignment mechanism. **DOCUMENTED** (S25, S26).
- `EXP-043` — Reference/pointer rebinding: `=#` sets the reference/pointer contained in a variable (equivalent to `SetRef`/`SetPtr`); `#=` is the KRE-tree spelling of the same operation (S39 explicitly equates the two: "the last 2 lines of the following example are equivalent"). **DOCUMENTED** (S39, S09). Canonical profile uses `#=`; `=#` is the variant spelling. The two spellings are **CONTRADICTORY** as syntax (CR-01) but **semantically equivalent** per S39 — this is the one contradiction R3 can narrow without an owner decision; the choice of canonical spelling remains OD-R3-01.
- `EXP-044` — `set` on a reference sets the *target* (through the reference); `=#`/`#=` sets the reference itself. **DOCUMENTED** (S39).

## 6. Arithmetic semantics

- `EXP-050` — Integer overflow: default checked behaviour is **UNDOCUMENTED**; `Unchecked` option disables overflow checks within a command implementation (S32). **DOCUMENTED** (S32 option); default status is owner decision OD-R3-07.
- `EXP-051` — `Checked`/`Unchecked` as expression-level constructs (S07) are **UNDOCUMENTED** in coverage (AM-12 partially clarified by S32).
- `EXP-052` — Floating-point arithmetic rules (rounding, NaN) are **UNDOCUMENTED** (AM-33).
- `EXP-053` — `MNumArray::Set` truncation (value bigger than item type is truncated) is historical behaviour, flagged in-source as provisional (S13 TO DO). Status: `UNFINISHED`.

## 7. Expression status summary

| Construct | Status |
|---|---|
| Prefix function calls | `DOCUMENTED FEATURE` |
| Infix operators | `DOCUMENTED FEATURE` |
| Left-to-right evaluation | `DOCUMENTED FEATURE` |
| `*`/`/` equal precedence (canonical) | `DOCUMENTED FEATURE` (CR-06, OD-R3-04) |
| `set` assignment | `DOCUMENTED FEATURE` |
| `#=` rebinding | `DOCUMENTED FEATURE` (CR-01, OD-R3-01) |
| Short-circuit `&&`/`||` | `UNDOCUMENTED` |
| Literal overflow | `UNDOCUMENTED` |
