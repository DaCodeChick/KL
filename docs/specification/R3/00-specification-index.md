# 00 — Specification Index

**Phase:** R3 — Historical Specification Reconciliation
**Status:** R3 deliverable. Specification only; no compiler implementation, no architecture, no requirements freeze.
**Evidence base:** formally admitted corpus — 45 primary historical documents (S01–S45), 2 secondary contextual sources (CX-01–CX-02), 104 preserved representations, governed by the unified catalogue in `docs/reference/catalogue/`.
**Accepted starting point:** R2 acceptance at `297ce4af0b30aee80006e9ae9f99f8a8d4bec6d4` (owner acceptance, `docs/research/acceptance/R2-ACCEPTANCE.md`).
**Authority rule:** historical fidelity takes precedence over implementation convenience. Where the historical evidence conflicts, the conflict is preserved and recorded — never silently resolved.

## 1. Purpose

This specification reconstructs a coherent, implementation-oriented description of the historical Haxial KL language from the admitted historical evidence alone. It consolidates documentation, reconciles complementary evidence, preserves substantive contradictions, distinguishes documented / proposed / obsolete / inferred / undocumented behaviour, and hands a finite set of owner reconstruction decisions to R4.

## 2. Evidence classifications

Every normative statement in this specification carries one of:

| Classification | Meaning |
|---|---|
| `DOCUMENTED` | Stated as a rule in an admitted historical document. |
| `EXAMPLE-SUPPORTED` | Shown only in a historical example (notably S26 `ExampleProgram.kl` or inline examples). |
| `INFERRED` | Reasoned from admitted evidence, not directly stated. |
| `AMBIGUOUS` | Admitted evidence permits more than one reading. |
| `CONTRADICTORY` | Admitted evidence states incompatible behaviour; see `18-contradictions-register.md`. |
| `UNDOCUMENTED` | No admitted evidence addresses the point. |

Feature status is recorded separately from evidence classification:

`DOCUMENTED FEATURE`, `PROPOSED`, `UNFINISHED`, `OBSOLETE`, `EXPLICITLY REMOVED`, `IMPLEMENTATION STATUS UNVERIFIED`, `STATUS UNDETERMINED`.

## 3. Specification structure

| Document | Content |
|---|---|
| `00-specification-index.md` | This index; reading order; conventions. |
| `01-reconciliation-method-and-evidence-model.md` | Method, source weighting, generation model, treatment of contradictions. |
| `02-lexical-structure.md` | Identifiers, literals, comments, tokenisation, character names. |
| `03-formal-grammar.md` | EBNF grammar (candidate, implementation-oriented). |
| `04-type-system.md` | Types as expressions; primitive, composite, reference, pointer types; compatibility. |
| `05-expressions-and-operators.md` | Prefix/infix forms, precedence, evaluation order, assignment forms. |
| `06-declarations-modules-and-scope.md` | Modules, variables, parameters, records, tuples, enumeration, scope. |
| `07-commands-and-functions.md` | Command/function implementations, parameters, invocation, options, entry point. |
| `08-control-flow.md` | `if`, `repeat`, `while`, `switch`/`translate`, `goto`, `break`, `return`. |
| `09-records-tuples-and-references.md` | Record/tuple creation, attribute access, references and pointers. |
| `10-memory-and-references.md` | Memory model, automatic management, subsets, nullability, lifetime. |
| `11-error-management.md` | `ErrorResponse`, `MError`, error propagation, diagnostics. |
| `12-text-arrays-and-measurement.md` | Text, arrays, number styles, measurement. |
| `13-configuration-and-compilation-model.md` | Configurations, compilation model, compiler freedoms, diagnostics. |
| `14-runtime-and-standard-library.md` | Runtime claims; MText, MArray, MURL, MError, MCLI, MFile; KLStdLib. |
| `15-example-program-reconciliation.md` | S26 reconciled line-by-line against the specification. |
| `16-object-model-and-removed-features.md` | Object model, removed/obsolete/proposed features. |
| `17-ambiguity-reconciliation.md` | Disposition of all 60 open ambiguity questions plus the 2 resolved and 1 merged entry. |
| `18-contradictions-register.md` | All material contradictions preserved, with resolution posture. |
| `19-owner-reconstruction-decisions.md` | Finite owner decision register for R4. |
| `20-r3-reconciliation-verdict-and-r4-handoff.md` | Verdict, limitations, R4 handoff. |

## 4. Machine-readable manifests

In `docs/specification/R3/manifests/`:

- `SPECIFICATION-RULES.json` — every rule with stable ID, evidence class, feature status, sources.
- `GRAMMAR-PRODUCTIONS.json` — the EBNF productions as data.
- `AMBIGUITY-DISPOSITIONS.json` — all 63 register entries with R3 dispositions.
- `CONTRADICTION-REGISTER.json` — the contradictions register as data.
- `OWNER-DECISIONS.json` — the owner decision register as data.
- `CONFORMANCE-REQUIREMENTS.json` — conformance requirements as data.
- `TRACEABILITY-MATRIX.json` — specification rule → source → evidence class mapping.

Verification: `docs/specification/R3/tools/verify_r3.py`.

## 5. Stable identifiers

| Prefix | Domain |
|---|---|
| `LEX-###` | Lexical rules (`02`) |
| `SYN-###` | Grammar productions and syntax rules (`03`) |
| `TYP-###` | Type system (`04`) |
| `EXP-###` | Expressions and operators (`05`) |
| `DEC-###` | Declarations, modules, scope (`06`) |
| `CAL-###` | Commands and functions (`07`) |
| `CTL-###` | Control flow (`08`) |
| `MEM-###` | Memory and references (`10`) |
| `ERR-###` | Error management (`11`) |
| `CFG-###` | Configuration and compilation (`13`) |
| `LIB-###` | Runtime and standard library (`14`) |

## 6. Reading order

Read `01` first (method), then `02`–`14` for the language model, then `15`–`16` for reconciliation against the example and the object model, then `17`–`19` for open questions, and `20` for the verdict. The manifests are the machine-checkable form of the same content.

## 7. Scope boundaries

- No compiler, architecture, test suite, or implementation decision is made in R3.
- No historical source recovery is reopened. The admitted corpus is closed.
- The original ambiguity register (`docs/research/15-ambiguity-register.md`) is not modified; R3 dispositions live in `17` and `AMBIGUITY-DISPOSITIONS.json`.
- The two authorised catalogue housekeeping corrections (S26 representation labels; CX-02 date labelling) are recorded in `20` §6.
