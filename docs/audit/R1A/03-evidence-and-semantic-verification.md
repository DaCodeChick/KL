# 03 — Evidence and Semantic Verification

Independent verification of substantive language findings, from
primary evidence only. Each section states what was checked, the
result, and any discrepancy (with finding IDs from `06`).

## 1. Command-invocation model — CONFIRMED

S09 states explicitly: except for comments, every line is a command
invocation (name first, comma-separated parameters, terminating
`;`); `module`, `var`, `cmd` are commands; invocations form a flat
list with sections, not a hierarchy; a command name may be qualified
by a dot (`MText.AppendChar`). S03 confirms `cmd`/`ecmd`,
`module`/`emodule`, distinct enders, and the "Rationale for Ending
Commands" (readability + better error messages vs a generic
`end`/`}`). Research `00` headline 1, `02` §2, `04` §1–§3 are
accurate. The one generation-related defect is in `04` §2
(R1A-F001/F008), not in the model itself.

## 2. Expressions, precedence, arithmetic — CONFIRMED (example recomputed)

- **Prefix default, unary shortcut, infix shortcut, left-to-right
  with no precedence:** verified verbatim in S07 and S17
  (`a + b * c - d / 2` evaluated strictly left-to-right).
- **Symbol table:** all 30 symbols in S07's table reproduced
  correctly in research `06` §3.
- **Function catalogue:** arities, short names, and stated
  semantics in `06` §5 match S07, including the loose `Sub`
  wording ("each operand is subtracted by the next") and the
  ambiguous variadic `Less`/`Greater` descriptions. The research's
  INFERRED/AMBIGUOUS flags are appropriate.
- **S26 worked example — independently recomputed:**
  `a = 6275*100 = 627500`, `b = 62`, `x = 51`, `y = 28`.
  Prefix form: `Sub[Div[Add[a,b], Add[x, Mul[y, Div[6,3]]]], Mul[52, Sub[34,1]]]`
  = `627562 / (51 + 28*2) − 52*33` = `627562 / 107 − 1716`.
  With truncating integer division (documented in S25: fractional
  part discarded, 18.4 → 18), `627562 / 107 = 5865`, and
  `5865 − 1716 = **4149**` — exactly the example's claimed answer.
  The infix form evaluates identically left-to-right. The research
  recorded this as "not independently recomputed" (`06` §7); it is
  now verified (R1A-F017, informational). This also confirms the
  example's annotation that divide/multiply receive no higher
  precedence.
- **Overflow:** S01 confirms overflow triggers an overflow error,
  the remainder of the command is skipped, and uncaught errors
  display a message without terminating the program; "circular
  add" wraps modulo the maximum with no function name or syntax
  given. Research `06` §7 / `11` §7 and AM-12 are accurate. The
  interaction with silent upgrading is **partially** answered in
  S25 ("with 32-bit overflow checking" for an upgraded variable),
  which the research omits (R1A-F009).
- **Checked/Unchecked:** S07 states nesting does not override;
  which functions are checkable is unstated. Research correct.

## 3. Types and storage — CONFIRMED (one transcription error)

- S24's type-expression functions, restrictions (`Out` only on
  parameters and not as an operand into another function;
  `ConstantSize`/`Preallocated` sizes compile-time, `n > 0`;
  text sizes in bytes), storage methods, text formats, and `TAny`
  (runtime-checked cast only, no forced cast, read-only not
  bypassable) are all reproduced accurately in research `05`.
- **TBool (R1A-F005):** the raw HTML table in S25 has separate
  cells `1 | 0 | 1` for TBool (size/min/max). Research `05` §2.1
  and AM-31 report the size cell as "10" — an artefact of
  concatenating the `1` (size) and `0` (min) cells in plain-text
  extraction. The prose (size not precisely defined; `TBool8`
  guaranteed 8 bits) does create a genuine tension with a nominal
  1-bit table entry, so an ambiguity remains, but its stated
  evidence is wrong.
- **Conversions:** verified as undocumented in general (only
  `repeat` unsigned typecast, `PtrToUInt`/`UIntToPtr`, `TAny`
  checked cast, and `MNumArray::Set` truncation are documented).
  Research `05` §6 / AM-35 correct.

## 4. Declarations, scope, parameters — CONFIRMED

- `var`/`prm`/`atr` forms, compile-time initial values, default
  zero/empty/null (null preferred), pre-initialisation at
  invocation (not at the `var` line), no duplicate names per
  implementation, usable from definition to end of implementation
  regardless of `if` nesting: verified in S25/S03/S19.
- Parameter directions (input/output/in-out), copy-in/copy-out,
  reference-parameter semantics (reference copied, target shared),
  omission with `Omit`/blank, and named invocation: verified in
  S03 in detail. Research `08` §3 is accurate.
- Silent upgrading (locals/parameters only, not records): verified
  in S25, including the 32-bit-checking detail the research omits
  (R1A-F009).
- Full/shortcut spellings: S25/S08 explicitly present `Set` (or
  `set`), `If`/`if`, `Increment` (or `incr`) as paired names —
  AM-24 should be narrowed accordingly (R1A-F019). S06's retry
  example uses a third spelling, `inc`, recorded nowhere
  (R1A-F013, new ambiguity R1A-NA02).

## 5. Control flow — CONFIRMED except switch evidence (MAJOR)

- `if`/`elif`/`else`/`eif` (else optional, at most one, last;
  sequential evaluation), `goto`/`loc` (same implementation only),
  `repeat` (count evaluated once, unsigned typecast, negative →
  error, `break [k]` constant, `continue`), and conditional gotos
  (`GotoIf`, `GotoIfNot`, `GotoIfEQZ`, `GotoIfNEQZ`,
  `GotoIfDecr`): verified in S08. Research `09` §1–§4 accurate.
- `translate`/`aso`/`ntranslate`/`ntranslaterev`, compile-time
  associations, and the page's own unresolved multi-value `aso`
  syntax: verified in S23. Research `09` §6 accurate.
- **Switch (R1A-F002, MAJOR):** research `09` §5 and `04` §7 claim
  S23 gives "the only switch syntax" because S08's `Switch`
  section is `**** MORE INFO TO BE WRITTEN ****`. In fact S08
  contains two further sections — **Multi-Value Switch** and
  **Action Switch** — with complete `switch a; case 1; … eswitch;`
  examples, nested switches, and `default;` (no colon). S23's
  example uses `default:` (colon). The research therefore (a)
  omits real switch evidence, and (b) misses a genuine syntax
  discrepancy. Multi-value switch is explicitly "This proposed
  feature" (S08) and action switch is a pattern; neither is
  established behaviour — that part of the research is correct.
  AM-50 should be extended (new ambiguity R1A-NA01).

## 6. Memory, references, pointers — CONFIRMED

- Automatic management (no delete; destroyed when last reference
  removed; "immediately or promptly" asserted, algorithm
  undocumented): S05, verified. GC/RC algorithm, cycles, and
  finalisation are genuinely undocumented (AM-52).
- Records/tuples (boxed vs unboxed, definition vs instance,
  instance creation `***** TO DO *****`, deferred evaluation):
  S19, verified. Dot-access rules are `***** TO DO *****`
  (AM-10); the research correctly records the one sentence
  stating dot works whether or not the variable holds a reference.
- Two generations: S21's `OLD INFO TO UPDATE` banner ("object
  references have been removed … the concept of objects is
  basically removed") and S20's replacement header are primary
  evidence; the research's refusal to harmonise is correct. Nuance
  (R1A-F018): S21's reference-target list precedes the banner, so
  it is not part of the obsolete body the research describes.
- Pointers: 32/64-bit unsigned RAM addresses, always nullable
  (null = 0), unchecked, can crash, memory management unaware of
  pointers; `Ptr` types, pointer functions/commands, `Load`/
  `Store`, endian/alignment wrappers: verified in S18/S24.
  Research `10` §7 is accurate apart from the omitted `Load`/
  `Store` pointer parameter types and `UIntToPtr` optional
  operand (R1A-F015).
- **Syntax-generation characterisation (R1A-F008):** research
  presents S18 as a capitalised-generation page. S18's first
  pointer examples use `Command`/`Parameter`/`Variable`, but its
  final `Load`/`Store` example (`cmd Test1; prm inX, uint16; …`)
  uses the lowercase generation — within a single page. The
  "two generations" framing remains a useful description of the
  corpus, but S18 is mixed, not capitalised-only.

## 7. Errors — CONFIRMED

S06 was verified in full: error objects and `MError` accessors,
unwinding to the nearest `ErrorResponse` up the invocation chain,
hidden base `ErrorResponse`, `ContinueError`/`CancelError`
(mandatory terminators, usable mid-section), optional
`ErrorResponse` parameters creating new variables, error-in-handler
automatic continuance, `goto` escape, `Finally` mutual exclusivity,
error-type number format (upper 16 bits module, lower 16 bits
specific, program-specific ≥ 128), five safety levels, and
`MError.Fail`/`FailIf`. Research `11` is accurate throughout,
including the AM-57 command-vs-implementation ambiguity and
AM-58 `Finally` placement gaps.

## 8. Runtime and standard modules — CONFIRMED with corrections

- S10 catalogue, MText/MArray partial documentation, MURL
  contents-only, HCLibDoc index-only: verified. Counts corrected
  in `01` (MURL 38, MArray 51).
- **`MText.Set` (R1A-F007):** S12 documents `MText.Set`
  (destination/source text variables; second parameter
  `Ref[ReadOnly[TText]]`, compatible with quoted text). Research
  `12` §2 lists `Set` as contents-only and `14` §2.1 calls S26's
  `MText.Set` usage example-only. The command is documented (in
  S12, in the newer variable model) — a real, if small, omission.
- S22 class/method correspondence to `M*` modules is inference
  only; research correctly labels it INFERRED (AM-08). S26's
  `kDecimal`/`kHexadecimal`/… number-style constants and
  `AppendUInt32` appear in S26 and as `CText`/`CNumberStyle`
  anchors in S22, with no definitions — AM-61 correct.

## 9. Compiler behaviour — CONFIRMED

Portable verifiable executable, native conversion, safety-check
conditioning, compile-time requirements, compiler freedoms
(silent upgrading, deferred evaluation, storage order,
re-bracketing, `translate` implementation choice, fused
multiply-add), and the absence of directives are all verified.
No directive syntax exists in the corpus (grep-verified; the
`#` inventory in `13` §7 is incomplete but the conclusion holds,
R1A-F016).

## 10. Syntax generations and chronology — NOT CONFIRMED (MAJOR)

Research `04` §2: "**INFERRED:** the lowercase form is the later
(S26, dated example) one, but no dating evidence in the corpus
proves this." And research `15` §H.2: "Prefer the newer generation
where two generations conflict (lowercase syntax, `Ref`/`RefN`,
`TText`/`TArray` variables) only as a working hypothesis."

Independent verification: **S26 has no date anywhere in the
corpus** (no URL, no metadata). Capture dates do not establish
revision order — the research itself states this in `01` §5 — and
in fact lowercase pages (S03, S09, S25) were captured 2008-06-05
while capitalised pages (S02, S18) were captured 2009-01-05, so
capture order, if misused as dating evidence, points the other
way. The only reliable generational evidence is self-marking
(S21/S20 obsolete banners; S19/S24 newer-model descriptions), not
dates. The research's AM-05/AM-03/AM-06 remain correctly open,
but the "lowercase is later" inference and the §H.2 preference
must be withdrawn as unsupported (R1A-F001). No canonical
generation is selected by this audit either.
