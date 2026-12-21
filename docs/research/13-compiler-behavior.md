# 13 — Compiler Behaviour

**Sources:** S05 (executable model, claims), S10 (missing pages),
S25/S19/S24 (compile-time requirements, deferral, upgrading), S12
(tokenisation-level configuration), S07/S23 (compiler freedoms),
S26 (entry point), S08 (decompiler note). All claims labelled.
**Scope:** This document records what the corpus says the compiler *does*.
It contains no compiler design. Where the corpus describes an intent
without a mechanism, that is stated plainly.

## 1. Output model

- KL source is compiled to a **portable and verifiable executable
  format**; programs are distributed in that format. On the user's
  machine it is converted to native machine code, optimised for the
  particular CPU *model* and OS. Compiling directly to a standalone
  native program file is **also supported**. **DOCUMENTED as design
  intent** (S05 Portable Verifiable Executable Format).
- Verification: before conversion, the portable format "can be verified
  to ensure that it does not perform various malicious or unsafe
  actions". **DOCUMENTED as intent only** (S05). No format, verification
  algorithm, or security property is specified. **UNDOCUMENTED** (AM-14).
- No compiler invocation, file formats, command-line options, or
  build-process documentation exists in the corpus. **UNDOCUMENTED**.

## 2. Safety checks

- The no-crash guarantee is conditioned on "safety checks" being enabled
  (S05 Crashes). Pointers bypass them by design (S18). **DOCUMENTED as
  conditional claim.**
- The `Configurations` page (S10 link, `configurations.html`) that
  would presumably document safety-check configuration is **absent**.
  Which checks exist, their defaults, and how they are toggled are
  **UNDOCUMENTED** (AM-14).
- Checked arithmetic (`Checked`/`Unchecked`, S07) is the only
  check-related mechanism actually documented — and even its function
  coverage is unstated (AM-12).

## 3. Compile-time requirements

The compiler must be able to determine values at compile time for:

- `var` / `prm` / `atr` initial/default values (S25, S03, S19).
- Type-expression arithmetic (S24).
- `ConstantSize` / `Preallocated` sizes, `TMatrixCS` dimensions (S24).
- `translate` / `aso` associations (S23: "It must be possible for the
  compiler to determine both values at compile-time").
- `break` counts (constant number, S08).

**DOCUMENTED** in each place. What counts as compile-time-determinable
(general constant-expression rules) is **UNDOCUMENTED** — the corpus
gives examples, not a definition (AM-29).

## 4. Documented compiler freedoms / optimisations

- **Silent upgrading** of local variables/parameters to larger sizes
  (S25) — see `05` §7.
- **Deferred evaluation** of tuple definition contents until all tuple
  names are registered; "on demand" evaluation strategies permitted
  (S19).
- **Record attribute storage order** is free (S19).
- **Infix re-bracketing**: unnecessary parentheses removed, expression
  reordered/rearranged to a minimally-bracketed form (S07).
- **`translate` implementation choice**: lookup table / binary search /
  hashing / if-chains, chosen by the compiler (S23).
- **Fused multiply-add** for `AddProd` (S07: "May optimize by using
  fused-multiply-add instruction").
- `SubRev`/`DivRev`/`DivRemRev` "may be used by an optimizer" (S07).
- **Compiler-generated code for `var`**: none — `var` is compile-time
  information only; pre-initialisation is a single step at invocation
  (S25).
- SIMD/vector commands as a speed technique (S05) — no command list
  exists; this is a claim about a facility, not a documented feature.

Each freedom is **DOCUMENTED** as stated; whether the compiler actually
exercises it is not verifiable from the corpus.

## 5. Diagnostics (as evidenced)

Mentioned in passing only:

- `ecmd`/`emodule` ender-name mismatch → compiler error (S03).
- Unknown character name → error message (S12).
- Invalid operator (`,+`), invalid number forms (S09, S11) → error.
- Constant outside declared `var` range → disallowed at compile time
  (S25).
- `ErrorResponse`/`Finally` misuse, unconfigured configured-text →
  error (S06, S12).

No diagnostic format, recovery strategy, or error-code system is
documented. **UNDOCUMENTED** (AM-59). The corpus's repeated promise of
"better (more accurate and understandable) error messages" (S03) is a
design goal, not a specification.

## 6. Entry point and program structure

- S26 ends with `SetInitCmd MyProgram.Initialize;` after `emodule`,
  commented "{Select which Command Implementation will run first when
  the program is run.}". **EXAMPLE-SUPPORTED only.** No documentation
  defines `SetInitCmd`, its arity, whether it is mandatory, or what
  happens without it. **UNDOCUMENTED** (AM-15).
- No `import`/`include`/`use`/library mechanism is documented anywhere;
  how multiple files or standard modules are linked is **UNDOCUMENTED**
  (AM-15). Modules in S03 are defined in the same file as their users;
  standard modules (`MText`, …) appear to be pre-available.

## 7. Compiler directives

**None are documented.** There is no `#`-directive, `pragma`, or
configuration syntax in any page (grep-verified). `#` appears in the
corpus in: `<#hex>` character-by-number syntax (S11/S12); pointer
comparison symbols (`==#`, `!=#`, `<#`, `>#`, …) (S07, S18); temporary
labels `#1` / `#2` in S17's precedence discussion; S25's TO DO suggesting
`#` as a future replacement for the proposed `@` shortcut; and C++
`#include` in S04's criticism. None of these is a compiler directive. The only tokenisation-level directive-like facility is the
text-configuration `~~"…"` (S12), which is not a compiler directive in
the usual sense and is processed before commands. The `Configurations`
page that might have defined directives is absent. **UNDOCUMENTED**
(AM-14).

## 8. Decompilation / disassembly note

S08 notes a decompiler/disassembler may emit `GotoIf`/`GotoIfDecr` etc.
instead of reconstructing `if`/`repeat` — evidence that conditional
gotos are the low-level form the compiler targets. **DOCUMENTED as a
note** (S08). No decompiler specification exists.

## 9. What this research does *not* claim

No claim is made here about implementation strategy, target
architecture, intermediate representation, or whether any historical
compiler actually implemented the documented freedoms. The corpus is
documentation and one example — not a compiler. See `01` §5.
