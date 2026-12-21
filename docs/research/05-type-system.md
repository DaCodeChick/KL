# 05 — Type System

**Sources:** S24 (authoritative), S25 (integer/float tables, booleans),
S19 (records/tuples as types), S07/S18 (type functions in expressions),
S12 (quoted-text type), S26 (example usage). All claims labelled.

## 1. Types are expressions

- "The precise type of a variable or record attribute is actually
  specified as an expression to be evaluated." Simple cases are a bare
  type name; in general a type expression follows expression syntax
  (S07 rules), may contain arithmetic, but only if determinable at
  compile time. **DOCUMENTED** (S24).
- Type-expression functions (S24 table, reproduced with arity and
  restrictions):

| Function | Meaning | Restrictions / notes |
|---|---|---|
| `TArray[t]` | varying-count array of `t` (Dynamic storage by default) | |
| `TText[fmt]` | text with format `fmt` (brackets/format omittable → default, usually UTF8) | Dynamic by default |
| `Ref[t]` | reference to `t` | |
| `RefN[t]` | nullable reference to `t` (= `Nullable[Ref[t]]`) | |
| `Ptr[t]` | pointer to `t` (lower-level, unchecked) | privileged only (S24, S18) |
| `Nullable[t]` / `Unnullable[t]` | nullable / unnullable version | |
| `ReadOnly[t]` | read access only, modification prohibited | |
| `ModifyOnly[t]` | modify only, read prohibited | |
| `Signed[t]` / `Unsigned[t]` | signed / unsigned version of integer type | |
| `Out[t]` | output parameter | parameters only; **cannot** be an operand into another function (`ReadOnly[Out[uint32]]`, `Ref[Out[uint32]]` invalid) |
| `InOut[t]` | input/output parameter | parameters only |
| `ConstantSize[t, n]` | constant-size array/text (`n` > 0, compile-time) | `n` = item count for arrays, **bytes** for text |
| `Preallocated[t, n]` | preallocated max size (`n` > 0, compile-time) | max items / max bytes |
| `Appended[t]` / `UnchangingSize[t]` / `Consolidated[t]` | storage methods (see §4) | |
| `TArrayCS[t, n]` | shortcut for `ConstantSize[TArray[t], n]` | |
| `TArrayPA[t, n]` | shortcut for `Preallocated[TArray[t], n]` | |
| `TMatrixCS[t, w, h]` | shortcut for `TArrayCS[TArrayCS[t,w], h]` | |

  **DOCUMENTED** (S24 Functions). Shortcuts in prose form (`Ref uint`,
  `RefN ReadOnly uint`) use the unary no-bracket form. **DOCUMENTED**
  (S24 examples).

- Worked examples in S24 (preserved, not re-derived): `Ref[uint]`,
  `Nullable[Ref[Nullable[Ref[uint]]]]` (nullable ref to nullable ref),
  `TArray[Nullable[Ref[TMyInfo]]]`, `ConstantSize[TArray[uint],
  Mul[Add[6,3],2]]` = 18 items, `TArrayCS[TArrayCS[uint,4], 4]` = 4×4
  matrix, `Ref[TArray[TArrayCS[uint,4]]]`, etc. **DOCUMENTED** (S24
  Examples). The `Mul[Add[6,3],2]` example is given in three forms —
  prefix `Mul[Add[6,3],2]`, KL shortcut `TArrayCS[uint, 6+3*2]`, and C++
  `unsigned int pickles[(6+3)*2]` — with the stated meaning 18. These
  are equivalent in their respective contexts: under KL's documented
  left-to-right evaluation (`06` §2), `6+3*2` is `(6+3)*2` = 18, and the
  parentheses in the C++ form preserve that order under C++ precedence.
  There is no error or artefact in the C++ translation. See AM-30
  (resolved).

## 2. Primitive numeric types

### 2.1 Integers (S25 table — reproduced exactly)

| Name | Shortcut | Size (bits, bytes) | Min | Max |
|---|---|---|---|---|
| `TUInt8` | `uint8` | 8 (1) | 0 | 255 |
| `TSInt8` | `sint8` | 8 (1) | −128 | +127 |
| `TUInt16` | `uint16` | 16 (2) | 0 | 65,535 |
| `TSInt16` | `sint16` | 16 (2) | −32,768 | +32,767 |
| `TUInt32` | `uint32` | 32 (4) | 0 | 4,294,967,295 |
| `TSInt32` | `sint32` | 32 (4) | −2,147,483,648 | +2,147,483,647 |
| `TUInt64` | `uint64` | 64 (8) | 0 | 18,446,744,073,709,551,615 |
| `TSInt64` | `sint64` | 64 (8) | −9,223,372,036,854,775,808 | +9,223,372,036,854,775,807 |
| `TUInt` | `uint` | 32 (4) | 0 | 4,294,967,295 |
| `TSInt` | `sint` | 32 (4) | −2,147,483,648 | +2,147,483,647 |
| `TBool` | `bool` | 1 | 0 | 1 |
| `TBool8` | `bool8` | 8 (1) | 0 | 255 |
| `TChar` | `char` | 32 (4) | 0 | 4,294,967,295 |

- `TUInt` ≡ `TUInt32`, `TSInt` ≡ `TSInt32`; `TChar` ≡ `TUInt32` used for
  Unicode character numbers. `TUInt` is "the most commonly used variable
  type". **DOCUMENTED** (S25).
- **Table vs prose tension:** the S25 table gives `TBool` size **1**
  (min 0, max 1 — three separate cells; the apparent "10" in plain-text
  extraction is the concatenation of the size `1` and min `0` cells).
  Prose (S25 Booleans) says the size of `TBool` is *not precisely
  defined* — a boolean may be implemented as 8 or 32 bits, only 0 and 1
  are guaranteed — and `TBool8` is the precisely-8-bit form; there is no
  `TBool1`. Both statements are documented; the effective size when
  `TBool8` is not used remains open. See AM-31.
- Signed vs unsigned: unsigned cannot store negatives (interpretation
  aside); unsigned holds twice the magnitude in the same storage.
  Recommendation "use unsigned unless you need negatives". **DOCUMENTED**
  (S25).
- Integer division discards the fractional part (18.4 → 18).
  **DOCUMENTED** (S25). Rounding direction for negative division is
  **UNDOCUMENTED** (see `06`, AM-13).

### 2.2 Floating-point (S25 table — reproduced)

IEEE-754 defined; **no unsigned floating-point**. Columns: name, shortcut,
radix `Rx`, size, exponent min/max, decimal accuracy.

| Name | Shortcut | Rx | Size | Exp Min | Exp Max | Acc. |
|---|---|---|---|---|---|---|
| `TFloat16` | `float16` | 2 | 10+5+1=16 | −14 | +15 | 3 |
| `TFloat32` | `float32` | 2 | 23+8+1=32 | −126 | +127 | 7 |
| `TFloat64` | `float64` | 2 | 52+11+1=64 | −1022 | +1023 | 16 |
| `TFloat128` | `float128` | 2 | 112+15+1=128 | −16382 | +16383 | 34 |
| `TDecFloat32` | `dfloat32` | 10 | 20+11+1=32 | −95 | +96 | 7 |
| `TDecFloat64` | `dfloat64` | 10 | 50+13+1=64 | −383 | +384 | 16 |
| `TDecFloat128` | `dfloat128` | 10 | 110+17+1=128 | −6143 | +6144 | 34 |

**DOCUMENTED** (S25). Caveats documented: some decimals (0.1, 1/3) not
exactly representable in binary; cumulative rounding error; floating-point
is approximate unless exactness is unimportant. **DOCUMENTED** (S25).
Special values (NaN, ±∞, subnormals, rounding mode) are **UNDOCUMENTED**
(AM-13).

### 2.3 Booleans (S25)

- `TBool`: 0 = false, non-zero = true (1 is the normal true
  representation); programs must test `≠ 0`, not `== 1`. May store >1 in
  practice. Size not precisely defined; use `TBool8` where exact size
  matters (record attribute / numeric array). **DOCUMENTED** (S25).
- `bool` appears as a type in S19/S26 (`atr isVisible, bool;`,
  `var isEmpty, bool;`) — **EXAMPLE-SUPPORTED** consistency with S25.

### 2.4 Text types (S24, S12)

- `TText` (optionally `TText[fmt]`). Formats: `UTF8` (1–4 bytes/char),
  `UTF16BE` (2 or 4 bytes), `UTF16LE`, `UTF16HE` (host endian). Default
  "usually UTF8" — **"usually" is not a guarantee** (AM-32). **DOCUMENTED**
  (S24).
- Text sizes in storage-method parameters are in **bytes, not
  characters**. **DOCUMENTED** (S24).
- Quoted text literal type: `ReadOnly[Ref[ReadOnly[ConstantSize[TText,
  n]]]]` (S12). See `03` §5.4.
- `TText` variables in S26 are declared with no format (`var msg, TText;`)
  and then manipulated by `MText.*` commands that take the variable by
  name — the reference model for `TText` variables vs. `RText` objects
  differs between S15 and S26 (AM-06). See `12`.

## 3. `TAny`

- `Ref[TAny]` (shortcut `RefN TAny`) is a nullable reference to any type.
  Runtime checking + safe typecast to a specific type is possible;
  **forcible** typecast is impossible; mismatch generates an error.
  `TAny` cannot bypass read-only protection. A `TAny` reference can also
  be interrogated for "a record containing an attribute of specified name
  and type" and that attribute referenced. **DOCUMENTED** (S24 Any Type).
  **No function/command names for these checks are given** —
  UNDOCUMENTED (AM-33).

## 4. Storage methods (S24)

Default is **Dynamic** (most powerful/least restrictive). Methods apply to
arrays and, "in the same manner", to text. Documented semantics:

- **Dynamic** — suitable for frequent resizes; usually best performance
  for large arrays.
- **Constant Size** — count fixed, specified, same for all instances;
  fastest; attempting beyond count fails.
- **Preallocated** — memory preallocated to a compile-time maximum, same
  for all instances; inserting when full **causes an error**; may waste
  memory.
- **Appended** — memory appended contiguously to the record; resizing
  only when ≤1 reference to the record/attributes exists, otherwise
  **error**; multiple appended attributes supported (second after first).
- **Unchanging Size** — size specified per record instance at creation,
  different per instance, immutable thereafter.
- **Consolidated** — all Consolidated arrays in one record instance share
  one memory chunk; slower resize, faster create/destroy, usually less
  memory.

All **DOCUMENTED** (S24 Storage Methods). Performance claims are author
assertions, not measurements. Whether storage methods are *enforced* by
the compiler (e.g. rejecting a resize on Constant Size at compile time)
or only runtime errors is **UNDOCUMENTED** (AM-34). The internal
distinction between "resizing an array" and "resizing allocated memory"
is described but not operationalised (S24).

## 5. Records and tuples as types

- A record definition name (`TPerson`) is usable as a type; boxed
  (record) instances can only be held by reference; unboxed (tuple)
  instances embed inline in records/tuples/locals. **DOCUMENTED** (S19).
  Details in `10`. Attribute storage order is compiler-chosen.
  **DOCUMENTED** (S19 Storage).

## 6. Conversions

**This is the type system's largest gap.** The corpus documents only:

- `repeat` count is "typecast to an unsigned integer"; negative → error
  (S08).
- Pointer ↔ integer: `PtrToUInt` / `UIntToPtr` (S18).
- `TAny` runtime-checked typecast (S24, no syntax).
- `MArray` `Set`/`Get` value flexibility: supplying a bigger value
  **truncates** (upper bits removed) — with a TO DO suggesting it should
  be a compile-time error (S13). This is a module-specific behaviour,
  not a general conversion rule.
- Integer literal range checking for `var` initial values (S25).

**UNDOCUMENTED:** general implicit/explicit conversion rules between
integer sizes/signedness, integer↔floating-point, text↔number, boolean
conversions, reference compatibility (what "compatible" means in S03/S02),
numeric promotion in mixed expressions. **No conversion function
catalogue exists.** Do not infer C-like promotion rules. See AM-35.

## 7. Type-related compiler freedoms (documented, but consequential)

- **Silent upgrading:** local variables/parameters may be silently
  upgraded to a bigger size (e.g. `TUInt8` → `TUInt32`); the declared size
  is a *minimum*, constant-range checks still apply at compile time, but
  runtime values may exceed the declared range. **Does not apply to
  records.** **DOCUMENTED** (S25). S25's worked example states that an
  upgraded `TUInt8` "might actually be a `TUInt32` variable with 32-bit
  arithmetic being performed (and with 32-bit overflow checking)" — so
  when upgrading occurs, checking is at the upgraded width. Whether
  upgrading occurs is permitted, not guaranteed. See AM-36.
- Record attribute storage order is free (S19).
- `TBool` implementation size is free (S25).
- Type-expression evaluation may be deferred (S19 Order of Evaluation).

## 8. Example-supported types (S26 only)

`TArray[uint32]` (vs. S13's object-based `MNumArray`), `TURL`,
`Ref TFile`, `Ref[TText]`, `Ref ReadOnly TURL`, `MURL.TPathItemType`
(enum type under a module). These confirm the type-expression grammar in
practice but have **no documentation pages**; treat as
EXAMPLE-SUPPORTED only. See `14`.
