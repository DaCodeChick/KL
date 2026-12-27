# 06 — Declarations, Modules, and Scope

Evidence: S03 (modules/commands/parameters), S25 (variables), S19 (records/tuples), S34/S39 (admitted KRE pages), S26 (usage). All claims labelled.

## 1. Modules

- `DEC-001` — A program is one or more `module … emodule` blocks. **DOCUMENTED** (S03, S26).
- `DEC-002` — Module members are command implementations, function implementations, type declarations, and (in S03) inline command invocations. **DOCUMENTED** (S03).
- `DEC-003` — Enders may repeat the module name and must match exactly (compiler error otherwise). **DOCUMENTED** (S03, S28).
- `DEC-004` — Module scope: names declared in a module are visible within it; cross-module visibility rules are **UNDOCUMENTED** (AM-27 partially clarified). Qualified invocation `MyProgram.Initialize` (S26) is `EXAMPLE-SUPPORTED`.
- `DEC-005` — A `Configuration` block (S27) may accompany modules in the same file. **DOCUMENTED** (S27).

## 2. Variables

- `DEC-010` — `var ⟨name⟩, ⟨type⟩ [, ⟨initial-value⟩];` — the initial value, when present, must be compile-time determinable. **DOCUMENTED** (S25, S09, S34).
- `DEC-011` — `var` is compile-time information only: no generated code; pre-initialisation is a single step at invocation. **DOCUMENTED** (S25).
- `DEC-012` — A `var` without initial value is legal; S26 does `var temperature, uint; set temperature, 19;`. **EXAMPLE-SUPPORTED** (rule in S25).
- `DEC-013` — A constant outside the declared `var` range is disallowed at compile time. **DOCUMENTED** (S25).
- `DEC-014` — Uninitialised-value semantics (what a `var` without initial value holds before first `set`) are **UNDOCUMENTED** (AM-53 partially clarified by S34/S39).
- `DEC-015` — Silent upgrading of local variables to larger sizes (S25) — see `TYP-040`.

## 3. Parameters

- `DEC-020` — `prm ⟨name⟩, ⟨type⟩ [, ⟨default⟩];` — parameters are declared inside command/function implementations. **DOCUMENTED** (S03, S28, S34).
- `DEC-021` — Parameter kinds: value (copy-in), `Ref[T]` (reference), `Out[T]` (copy-out on return), `ReadOnly[T]`. **DOCUMENTED** (S03, S12, S26).
- `DEC-022` — Copy-in/copy-out semantics: value parameters are copied in; `Out` parameters are copied back on return. **DOCUMENTED** (S03, S26 `prm outTest, Out[uint];` / `set outTest, 1234;`).
- `DEC-023` — Parameter defaults must be compile-time determinable. **DOCUMENTED** (S25).
- `DEC-024` — Parameter passing default (copy vs reference when no qualifier is given) is **AMBIGUOUS** (AM-23 — deferred to R4 architecture/implementation decision, see `17`).
- `DEC-025` — Named-parameter invocation is **UNDOCUMENTED** (absent from S26 and all admitted pages).
- `DEC-026` — Parameter order is positional. **DOCUMENTED** (all admitted examples).

## 4. Attributes

- `DEC-030` — `atr` declares record attributes. **DOCUMENTED** (S19, S37).
- `DEC-031` — Attribute storage methods include `UnchangingSize` (size fixed after creation). **DOCUMENTED** (S37).
- `DEC-032` — Attribute access is by dot notation (`person.height`) in the canonical profile. **DOCUMENTED** (S37). The compiler-tree generation used `::`-style access — variant profile (CR-03).

## 5. Records and tuples

- `DEC-040` — `record` declares a named attribute collection; `tuple` declares a fixed positional group. **DOCUMENTED** (S19).
- `DEC-041` — Tuple definition contents are evaluated only after all tuple names are registered (deferred evaluation). **DOCUMENTED** (S19).
- `DEC-042` — Record/tuple default values may be overridden at creation by a named-value list (`Create person, (height=177, weight=70+1, father=edward);`). **DOCUMENTED** (S37).
- `DEC-043` — Record instance creation is by the `Create` command (variable form) or `Create` function (type form). **DOCUMENTED** (S37) — resolves AM-51 (see `17`). S19's TO DO on instance creation is superseded by S37 within the admitted corpus.
- `DEC-044` — Unnullable reference attributes require a non-null value at creation, otherwise a compiler error. **DOCUMENTED** (S37).

## 6. Enumeration

- `DEC-050` — `enum` declares named constants (S06 `enum kMyError`). **EXAMPLE-SUPPORTED** only. Declaration syntax beyond the example is **UNDOCUMENTED** (AM-55).

## 7. Scope rules

- `DEC-060` — Names are scoped to the enclosing command/function implementation (locals), module, or program. **INFERRED** (from all examples; no admitted page states a formal scope rule).
- `DEC-061` — `loc` labels share the name space with variables/commands in ways S25 warns about (name clash). **DOCUMENTED** (S25) — a warning, not a rule; canonical profile: labels are scoped to the enclosing implementation. **INFERRED**.
- `DEC-062` — Shadowing rules are **UNDOCUMENTED**.
