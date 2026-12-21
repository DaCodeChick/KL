# 06 — Expressions and Operators

**Sources:** S07 (authoritative), S17 (precedence), S01 (overflow),
S11/S25 (sign/number rules), S18 (pointer functions), S24 (type
expressions), S26 (examples). All claims labelled.

## 1. Expression model

- An expression is usually an arithmetic calculation; results are passed
  to a command as parameter values (where expressions are allowed).
  **DOCUMENTED** (S07).
- An expression consists of **invocations of functions**. A function takes
  operands and returns **exactly one** return value (which may contain
  multiple components); return values feed other functions, forming a
  hierarchy. **DOCUMENTED** (S07).
- Operands may be: literal constant; named constant/enumeration value;
  local variable; record attribute (via a local reference variable +
  attribute name); parameter variable. **DOCUMENTED** (S07).
- Functions have **no side effects** and do not modify operands (S07
  Functions preamble). This is stated as a general rule for the intrinsic
  functions listed; whether user-defined function implementations (absent
  page) must obey it is **UNDOCUMENTED** (AM-09).
- `set` evaluates the expression **before** assignment: the variable being
  set may be read in its expression, with its pre-`set` value.
  **DOCUMENTED** (S07 Setting a Variable).

## 2. Notation forms

### 2.1 Prefix (default)

`Add[56, 89]`; `Add[56, Mul[89, 3]]`. No whitespace between name and `[`.
**DOCUMENTED** (S07). Supports any constant arity and variadic functions
— presented as the "universal" syntax. **DOCUMENTED** (S07).

### 2.2 Variadic functions

`Add` accepts ≥2 operands (all added): `Add[1, 2, 3]` ≡ `Add[Add[1,2], 3]`.
`Min`/`Max` are variadic. Other functions are variadic "if it makes sense".
**DOCUMENTED** (S07). The variadic-ness of each catalogue function is
only marked by `...` in its signature; minimum arity for each is **not
uniformly stated** (see §5).

### 2.3 Unary prefix shortcut

Single-operand functions may omit brackets: `Not x` ≡ `Not[x]`;
`Not Equal[a,b]` ≡ `Not[Equal[a,b]]`. **DOCUMENTED** (S07). Chaining /
binding rules beyond these examples are **UNDOCUMENTED** (AM-28).

### 2.4 Infix symbol shortcut

Functions with a symbol may be written infix, **exactly 2 operands**;
variadic functions become non-variadic. E.g. `56 + 89` ≡ `Add[56, 89]`.
Styles may be mixed. **DOCUMENTED** (S07).

**No operator precedence.** Infix expressions evaluate **strictly
left-to-right** as written: `a + b * c - d / 2` = `((((a+b)*c)-d)/2)`.
Parentheses group; the compiler "removes unnecessary round brackets,
reordering/rearranging … to achieve the minimally-bracketed form".
**DOCUMENTED** (S07 Symbol Infix Shortcut; S17). The re-bracketing claim
is an implementation assertion; whether rearrangement preserves
overflow/error behaviour is **UNDOCUMENTED** (AM-37) — see §7.

## 3. Symbol table (S07, complete as documented)

| Function | Symbol | Function | Symbol |
|---|---|---|---|
| `Add` | `+` | `NotAnd` | `!&&` |
| `Sub` | `-` | `Or` | `\|\|` |
| `Mul` | `*` | `NotOr` | `!\|\|` |
| `Power` | `**` | `Minimum` | `<?` |
| `Div` | `/` | `Maximum` | `>?` |
| `DivRem` | `%` | `BitOr` | `\|` |
| `Less` | `<` | `BitXor` | `^` |
| `Greater` | `>` | `BitAnd` | `&` |
| `LessEqual` | `<=` | `BitClear` | `&~` |
| `GreaterEqual` | `>=` | `BitShiftUp` | `<<` |
| `Equal` | `==` | `BitShiftDown` | `>>` |
| `NotEqual` | `!=` | | |
| `Same` | `==#` | `LessPtr` | `<#` |
| `NotSame` | `!=#` | `GreaterPtr` | `>#` |
| | | `LessEqualPtr` | `<=#` |
| | | `GreaterEqualPtr` | `>=#` |
| `And` | `&&` | | |

`Same`/`NotSame`/`*Ptr` are documented in S18 (pointer section); S07's
table includes them. `==` (not `=`) is equality; `=` is assignment.
**DOCUMENTED** (S07). Functions **without** a symbol include `InvSign`
(explicitly: `-` is not negation), `ForcePos`, `ForceNeg`, `Clamp`,
`If`, `BitInvert`, all reference/pointer functions except the `*Ptr`
comparisons, and all math functions. **DOCUMENTED by omission** from the
table — treated as no-symbol (AM-38).

Assignment shortcuts are **not** expression operators: `=`, `+=`, `-=`,
`*=` , `/=` , `%=` , `&=` , `^=` , `|=` , `<<=` , `>>=` , `++`, `--`
are `Set`-equivalent command forms only. **DOCUMENTED** (S25).

## 4. Evaluation order and side effects

- Left-to-right for infix; prefix nesting defines order. **DOCUMENTED**
  (S07, S17).
- Whether operand evaluation order is guaranteed in prefix form, and
  whether `If[cond, t, f]` evaluates only the selected branch, are
  **UNDOCUMENTED** — `If` is described as returning one operand or the
  other, but lazy vs eager evaluation is never stated. See AM-39.
  S06's `MError.FailIf` expansion uses `if … MError.Fail … eif`, which is
  not evidence about `If[]`.
- Short-circuiting of `And`/`Or` is **UNDOCUMENTED** (AM-39).

## 5. Intrinsic function catalogue (S07)

Reproduced faithfully; short names in parentheses. Arity `...` = variadic
as documented. Semantics are quoted/paraphrased only where S07 states
them; entries with no stated semantics are marked.

### Arithmetic

| Function | Documented semantics |
|---|---|
| `Add[a, b, ...]` | sum of all operands |
| `AddProd[n, a, b]` | ≡ `Add[n, Mul[a, b]]`; may use fused-multiply-add |
| `Sub[a, b, ...]` | "each operand subtracted by the next (or from the previous)" — i.e. left-fold `((a-b)-c)…`. Wording is loose; left-fold is **INFERRED** from S07's infix example `Sub[Add[Div[Mul[a,b],c],d],e]`. |
| `SubRev[b, a]` | ≡ `Sub[a, b]` (avoid brackets / optimiser) |
| `Dif[a, b]` | subtract then force positive; ≡ `If[a>b, a-b, b-a]`; unsigned-safe |
| `Mul[a, b, ...]` | product of all operands |
| `MulDiv[a, n, d]` | first × second (double-precision math) ÷ third; ≡ multiply by fraction. **Precision/rounding rules UNDOCUMENTED** (AM-13) |
| `Div[a, b, ...]` | first divided by every subsequent operand (left-fold, **INFERRED**) |
| `DivRev[b, a]` | ≡ `Div[a, b]` |
| `DivRem[a, b]` | remainder of dividing first by second. **Sign rules for negatives UNDOCUMENTED** (AM-13) |
| `DivRemRev[b, a]` | ≡ `DivRem[a, b]` |
| `Power[a, b]` (`Pow`) | first raised to power of second. **Domain/rounding/overflow UNDOCUMENTED** (AM-13) |
| `PowerRem[a, b, m]` (`PowRem`) | power then remainder by third, "as 1 step not 2". No further semantics. |
| `InvSign[n]` | negate (positive→negative, negative→positive); ≡ `Sub[0, n]`. Zero behaviour **UNDOCUMENTED** (is 0 "positive"?). |
| `ForcePos[n]` | if negative → positive, else unchanged; ≡ `If[n<0, 0-n, n]` |
| `ForceNeg[n]` | if positive → negative, else unchanged; ≡ `If[n>0, 0-n, n]` |
| `Maximum`/`Max`, `Minimum`/`Min` | highest / lowest operand (variadic) |
| `Clamp[n, lo, hi]` | ≡ `Min[Max[n, lo], hi]` |
| `IntegerPart[n]` | integer part (2.6 → 2). Negative behaviour **UNDOCUMENTED**. |
| `FractionalPart[n]` | fractional part (2.6 → 0.6). |
| `RoundToIntegral[n]` (`RndToInt`), `RoundDownToIntegral[n]` (`RndDownToInt`, floor), `RoundUpToIntegral[n]` (`RndUpToInt`, ceil) | rounding to integral. Ties rule for `RndToInt` **UNDOCUMENTED**. |
| `SquareRoot[n]` (`Sqrt`), `CubeRoot[n]` (`Cbrt`) | roots. Domain errors **UNDOCUMENTED**. |
| `Sine[n]`/`Cosine[n]`/`Tangent[n]` (`Sin`/`Cos`/`Tan`) | operand in radians. |
| `Logarithm[n, b]` (`Log`), `NaturalLogarithm[n]` (`NatLog`), `EPower[n]` | log base b; natural log; e^n. |
| `GreatestCommonDivisor[a, b]` (`GCD`) | gcd of 2 operands. |

### Comparison and logic

| Function | Documented semantics |
|---|---|
| `Equal[a, b, ...]` (`EQ`) | true if all identical. If operands are references/pointers, targets are compared. If **all** are references/pointers, "same as `EqualTarget[]`". |
| `NotEqual[a, b]` (`NEQ`) | ≡ `Not[Equal[a,b]]` |
| `EqualZero[n]` (`EQZ`), `NotEqualZero[n]` (`NEQZ`) | ≡ `Equal[n,0]`; `NotEqualZero` converts integer → boolean |
| `Less[a, b, ...]` (`LT`), `Greater` (`GT`), `LessEqual` (`LTE`), `GreaterEqual` (`GTE`) | "first less/greater than second" **or** "descending/ascending" for variadic forms. Exact variadic definition **AMBIGUOUS** (AM-40): does `Less[a,b,c]` mean `a<b`, `b<c`, or `a<b<c` chain? |
| `Or[a, b, ...]`, `Xor[a, b, ...]`, `NotOr`/`Nor`, `And[a, b, ...]`, `NotAnd`/`Nand`, `Not[a, ...]` | truth-table semantics stated; `Not[a, ...]` = true if **all** operands false. S08 gives a truth table (with a column layout that is garbled in extraction; the definitions above are from S07 prose). |
| `True`/`true`, `False`/`false` | zero-arity boolean constants. |
| `If[cond, t, f]`, `IfNot[cond, f, t]` | select second/third operand. **Evaluation laziness UNDOCUMENTED** (AM-39). |
| `Null`/`null`, `Omit` | zero-arity; null value; omit parameter default. |

### Bit operations

`BitOr` (`BOr`), `BitXor` (`BXor`), `BitAnd` (`BAnd`), `BitClear` (`BClr`,
≡ `BitAnd[a, BitInvert[b]]`), `BitShiftUp[n, cnt]` (`BShUp`, left),
`BitShiftDown[n, cnt]` (`BShDwn`, right), `BitInvert[n]` (`BInvert`).
Shift counts beyond width, and shift semantics on signed types, are
**UNDOCUMENTED** (AM-13).

### Size / emptiness

`IsEmpty[a]`, `NotEmpty[a]` (≡ `Not[IsEmpty[a]]`), `GetSize[a]`,
`GetCount[a]`, `GetMaxSize[a]`, `GetMaxCount[a]` — parameter may be a
reference or the attribute directly. **DOCUMENTED** (S07). Which types
each applies to, and size units (bytes vs characters for text), are only
partially stated (see S24: text sizes are bytes). See AM-41.

### Checked / Unchecked

`Unchecked[expr]` changes applicable functions to unchecked versions
(overflow/underflow not checked); `Checked[expr]` the reverse. Nested
`Checked`/`Unchecked` do not override each other. **DOCUMENTED** (S07).
**Which functions are checkable, what "unchecked" does (wrap? truncate?),
and whether unchecked is permitted in application code, are
UNDOCUMENTED** (AM-12, AM-13). The only named unchecked-style operation
is "circular add" (S01, §7).

## 6. Reference / pointer functions

Documented in S18 (pointers) and S24 (`TAny`); no general reference-function
catalogue exists (S21 is obsolete). See `10` §7 for the pointer function
table (`MakePtr`, `TargetOf`, `GetTarget`, `MovePtrFwd`, …,
`EqualTarget`, `EqualPtr`, `IsNullPtr`, `PtrToUInt`, `UIntToPtr`).
Reference-specific functions such as `EqualNull` (used in S07's unary
shortcut example) and `EqualTarget` are named but **not defined** in the
corpus. See AM-33.

## 7. Arithmetic, overflow, and "circular" operations

- Default: arithmetic overflow triggers an **overflow error** (see `11`);
  the remainder of the command is skipped and an error message displayed
  if uncaught. No silent truncation. **DOCUMENTED** (S01).
- Overflow is checked against the **destination variable's** capacity in
  S01's example (255). Interaction with silent upgrading (S25): when the
  compiler upgrades a variable, S25 states checking is at the upgraded
  width (32-bit for an upgraded `TUInt8`); upgrading itself is permitted,
  not guaranteed. See AM-36.
- "Circular add" wraps modulo the maximum; never overflows. **DOCUMENTED
  as existence only** (S01): no function name, symbol, or syntax is given.
  **UNDOCUMENTED** (AM-12). Whether circular variants exist for other
  operations is **UNDOCUMENTED**.
- Division by zero, modulo by zero, negative division rounding,
  floating-point overflow/NaN, power domain errors: **UNDOCUMENTED**
  (AM-13). The corpus repeatedly asserts errors rather than crashes, but
  never enumerates the arithmetic error conditions.
- `MulDiv` uses "double-precision math" internally (S07) — precision
  beyond that phrase is unstated.
- S26 confirms left-to-right with a worked example: with `a=627500`,
  `b=62`, `x=51`, `y=28`, `test1 = a + b / Add[x, y*(6/3)] - (52 * Sub[34,1])`
  and the prefix form `Sub[Div[Add[a,b], Add[x,Mul[y,Div[6,3]]]], Mul[52,Sub[34,1]]]`
  are asserted equal with answer **4149**, annotated "divide and multiply
  are NOT given higher precedence". **EXAMPLE-SUPPORTED** (S26).
  Recomputed from the primary sources: `627562 / 107` with truncating
  integer division (S25: fractional part discarded) = 5865, and
  `5865 − 52 × 33` = `5865 − 1716` = **4149** — the example's claimed
  answer, consistent with the documented left-to-right rule.

## 8. Functions vs commands (summary, S07)

Functions: purely functional (no side effects), exactly one return value,
hierarchical, usable only inside command invocations (in expressions).
Commands: may have side effects, zero or multiple outputs, flat list,
invokable without functions. **DOCUMENTED** (S07). User-defined functions
do not fit neatly into this summary because their definition page is
missing (AM-09).
