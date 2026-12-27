# 13 — Configuration and Compilation Model

Evidence: S27 (Configurations, admitted in R2), S05 (executable model), S44 (KRE landing), S43 (compiler landing), S25/S24/S19/S23/S07 (compile-time requirements, freedoms). All claims labelled.

## 1. Configurations

- `CFG-001` — A configuration is written in-source: `Configuration ⟨name⟩; … Info … ; EndConfiguration;`. **DOCUMENTED** (S27).
- `CFG-002` — Multiple configurations may appear in one file (variations or different programs). **DOCUMENTED** (S27).
- `CFG-003` — `Info` first parameter is the information type; remaining parameters supply the information. **DOCUMENTED** (S27).
- `CFG-004` — Duplicate `Info` type in one configuration → compiler error, except multi-allowed types. **DOCUMENTED** (S27).
- `CFG-005` — Documented `Info` types (S27): `Name` (mandatory; 2 or 4 parameters), `FileName` (2 parameters; defaults to `Name`; compiler may append `.kex`/`.exe`; existing output file is overwritten), `ShortDescription`, `LongDescription`, `Comment`, `Version`, `InitCommand`, `ProgramType`, `UserInterfaceMode`, `Optimize`. **DOCUMENTED** (S27).
- `CFG-006` — `Info InitCommand, MyProgram.Initialize;` selects the entry command. **DOCUMENTED** (S27) — see `CAL-051` for the `SetInitCmd` conflict (CR-07).
- `CFG-007` — `Info Optimize, On;` — optimization toggle. **DOCUMENTED** (S27 example). The set of optimization options is **UNDOCUMENTED**.
- `CFG-008` — Safety-check configuration: **UNDOCUMENTED**. S27's `Info` catalogue does not include a safety-check type in the admitted extract; AM-14 remains partially clarified (the Configurations page now exists, but the check catalogue does not).
- `CFG-009` — `Info` types beyond the S27 extract (the page continues past the admitted sections) are **UNDOCUMENTED** in R3's evidence base; no inference is made from the page's continuation.

## 2. Compilation model

- `CFG-010` — KL source compiles to a portable, verifiable executable format; on the user's machine it is converted to native code optimised for the CPU model and OS. **DOCUMENTED** as design intent (S05).
- `CFG-011` — Direct standalone native compilation is also supported. **DOCUMENTED** (S05).
- `CFG-012` — The portable format "can be verified" before conversion against malicious/unsafe actions. **DOCUMENTED** as intent only; no format, verification algorithm, or security property is specified. **UNDOCUMENTED** (AM-14).
- `CFG-013` — S44 (KRE landing) describes `KLCompiler.exe` reading `TestProgram.kl` and producing `UntitledProgram.kex`, executed by `KRE.exe`. **DOCUMENTED** (S44) — the only invocation-level evidence. Compiler command-line options are **UNDOCUMENTED**.
- `CFG-014` — S43 (compiler landing) is a product page; it evidences distribution, not language behaviour. **DOCUMENTED** as context only.

## 3. Compile-time requirements

- `CFG-020` — The compiler must determine values at compile time for: `var`/`prm`/`atr` initial/default values (S25, S03, S19); type-expression arithmetic (S24); `ConstantSize`/`Preallocated` sizes and `TMatrixCS` dimensions (S24); `translate`/`aso` associations (S23); `break` counts (S08). **DOCUMENTED** in each place.
- `CFG-021` — General constant-expression rules are **UNDOCUMENTED** (AM-29).

## 4. Compiler freedoms

- `CFG-030` — Silent upgrading of local variables/parameters (S25); deferred evaluation of tuple contents (S19); record attribute storage order (S19); infix re-bracketing (S07); `translate` implementation choice (S23); fused multiply-add for `AddProd` (S07). **DOCUMENTED** as freedoms. Whether any historical compiler exercised them is unverifiable.
- `CFG-031` — `while`/`ewhile` conversion choice (S33) and `repeat`→goto conversion (S08). **DOCUMENTED** as freedoms.

## 5. Diagnostics

- `CFG-040` — Compile-time errors are documented only as examples (ender mismatch, unknown character name, invalid number forms, range violations, duplicate `Info`, missing `Info Name`). **DOCUMENTED** as examples.
- `CFG-041` — Diagnostic format, recovery, and error-code system are **UNDOCUMENTED** (AM-59).

## 6. Compilation-model status

| Aspect | Status |
|---|---|
| In-source Configurations | `DOCUMENTED FEATURE` (S27) |
| Portable verifiable executable | `DOCUMENTED FEATURE` (design intent) |
| Verification mechanism | `UNDOCUMENTED` |
| Safety-check configuration | `UNDOCUMENTED` |
| Compiler invocation | `EXAMPLE-SUPPORTED` (S44 only) |
| Compile-time requirements | `DOCUMENTED FEATURE` |
| Compiler freedoms | `DOCUMENTED FEATURE` |
