# 01 — Targeted Specification Corrections (R4-SUP-01 … R4-SUP-07)

All findings verified against the admitted catalogue (`docs/reference/catalogue/SOURCE-CATALOGUE.json`) and the historical source mirrors. R3 documents are not modified; corrections are recorded here and applied to the effective R4 specification.

## R4-SUP-01 — Arithmetic grammar contradicts historical precedence model — CONFIRMED DEFECT

**Evidence (re-verified):** S17 (Operator Precedence) states KL executes expressions in "simple straightforward left-to-right order", that C's higher precedence for `*`/`/` is the contrast case, and that KL "mostly not using operator precedence (or using only minimally), favoring simple left-to-right execution". S07 §"Symbol Infix Shortcut": "there is no operator precedence. The expression is evaluated in the order that it appears (simply left to right). Multiplication and division are NOT evaluated ahead of addition and subtraction." S34 (KRE Expressions) repeats the statement verbatim and gives `Sub[Add[Div[Mul[a, b], c], d], e]` ≡ `a * b / c + d - e` — flat left-to-right. S26's worked example (answer 4149) recomputes correctly under this model.

**Defect:** R3 grammar separates `additive-expr` / `term` / `factor`, which encodes conventional precedence. The grammar, not the prose, is wrong. R3 also conflated precedence with evaluation order: the sources establish **grouping** (flat left-to-right, parentheses as the only grouping mechanism) and separately document **function argument evaluation** (S07: left-to-right). S34 documents `set` reading the pre-assignment value of the target variable, and `InvSign` as a function (no prefix `-` negation; `-` is subtraction/literal-negative with whitespace rules).

**Correction:** The effective grammar uses a single flat `infix-expr` level for all binary operators, left-associative, with parentheses for grouping. Operator families not covered by the flat rule (unary prefix shortcuts per S34, comparison/logical interactions, assignment shortcuts `=`/`+=`/`++` per S39) are treated separately and flagged where the evidence is silent. `6 + 3 * 2` groups as `(6 + 3) * 2` = 18. Remaining genuine decision: none on grouping itself (historically established); only the *scope* of flat grouping across comparison/logical operators is presented to the owner in Group B.

## R4-SUP-02 — Incorrect permanent source citations — CONFIRMED, SYSTEMATIC

The KRE-tree identifiers in R3 were shifted. Verified against the catalogue and source contents:

| R3 cited | Actual source of the claim | Verified by |
|---|---|---|
| S32 (command options) | **S33** Command Implementations (KRE variant) | Options table (`Inline`, `OverloadName`, `Predefined`, …) in `R2-kre-cmd-impls-20081121022402.md` |
| S33 (While/EndWhile, Early Return) | **S35** Flow Control (KRE variant) | `R2-kre-flow-control-20081121055938.md` |
| S42 (GetTargetSize/GetSize byte semantics) | **S38** References (KRE) and **S18** Pointers (original) | Both state "size (in bytes) … Same as GetSize[TargetOf[p]]" |
| S28 (command implementations, options) | S28 is **Function Implementations** (KRE); command material is **S33** | Catalogue; S28 covers `func`/`efunc`/`Return` |
| S34 (variables, parameters, types) | S34 is **Expressions** (KRE); variables are **S39**, types **S24** | S34 headings: Variadic Functions, Unary Prefix Shortcut, Symbol Infix Shortcut, Setting a Variable |
| S41 (references) | S41 is **Expressions** (early capture); references are **S38** | Catalogue |
| S31 (`{ }` comments) | S31 is the **KRE download directory**; comments are **S09** General Syntax | S09: "Comments can be nested" |
| S40 (TBool/type list) | S40 is Literal/Quoted Text (early); `TBool` occurs in S02, S25, S28, S37, S39 | Corpus grep |
| S29 ignored (MFile) | **S29** MFile (contents) exists: 11 signatures (Open, OpenIfExists, Create, Close, GetSize, Load, Store, SetData, Append, Truncate, Preallocate); TOC only, corroborates S26 | `R2-compiler-MFile-20080605011122.md` |

S32, S30, S31 are download-directory captures, not documentation pages. Every R3 rule, grammar production, contradiction record, owner decision, and traceability row citing the shifted identifiers is corrected in `06-effective-specification-amendments.md` and the effective manifests. Citations verified correct and retained: S03, S07, S08, S09, S11, S12, S13, S15, S16, S17, S18, S19, S24, S25, S26, S27, S37, S39, S43, S44.

## R4-SUP-03 — Parameter semantics improperly deferred — CONFIRMED DEFECT

R3 deferred AM-23 (default parameter passing) wholesale to architecture. The historical evidence is substantially stronger:

- **S03 and S33** document three directions — Input (copy-in), Output (`Out[T]`, copy-back on return), In/Out (`InOut[T]`) — with worked examples: modifying an input parameter has no effect on the invoker because input parameters are copies; `set outNum, 666` copies into the caller's variable on return.
- **S03** documents reference parameters: the reference is copied, the target is not; `set` on a reference parameter modifies the target.
- **S34** documents `set` semantics: the expression reads the pre-assignment value of the target.
- **S39** documents assignment shortcuts (`=`, `+=`, `++`, …) and `=#`/`#=` rebinding.

Observable parameter semantics (copy-in, copy-back, reference copy, target modification) are therefore **historically established** and are specified in R4. Only implementation mechanism (calling convention, storage representation) defers to D1. AM-23's reconstruction disposition changes accordingly (see `07`).

## R4-SUP-04 — "Lowercase KRE generation" terminology — CONFIRMED MISLEADING

The admitted corpus contains no clean lowercase/capitalized generation boundary: the KRE tree itself uses capitalized syntax in S33/S35 (`While`, `EndWhile`, `Command`-style headings, `Variable` in S39 examples), and S26 mixes lowercase declarations with `Ref TFile`. The term **Canonical Historical Reconstruction Profile** replaces "lowercase KRE generation". Individual syntax choices are justified by their supporting sources; compiler-tree and KRE-tree provenance is preserved per choice; no chronology is implied. A mechanical keyword-case replacement table is recorded as a *variant mapping*, not a proven dialect transformation.

## R4-SUP-05 — Size-unit contradiction — APPEARANT, NOT GENUINE

Re-examination of S26 `PrintURL` (lines 240–262): `MText.GetSize urlText, lastSlashOffset;` records the size *before* appending `'/'`; after the loop, `MText.Truncate urlText, lastSlashOffset;` removes the trailing slash when the last item is not a folder. All appended content is ASCII, so the example cannot distinguish byte offsets from character offsets. The supposed contradiction dissolves:

- `GetSize` / `GetTargetSize` (intrinsic): **bytes** — DOCUMENTED (S18, S38).
- `MText.GetSize` / `MText.Truncate`: unit undocumented (S15 TOC only); byte-consistent with the intrinsic functions. Operation-specific policy required (Group E), not a universal unit.
- Text storage size, logical text length, array length, and array storage size remain operation-specific (Group E).

CR-08 is reclassified: not a genuine historical contradiction; an evidence gap on MText size units. The contradiction record is preserved with this correction.

## R4-SUP-06 — Grammar completeness and consistency — CONFIRMED DEFECTS

Static inventory of the 49 R3 productions (checker: nonterminal reachability from `program`, defined/used analysis, no parser):

- **Unreachable:** `create-stmt`, `named-value`, `record-decl`, `tuple-decl` (never referenced from `module-member`).
- **Undefined nonterminals:** `type-declaration`, `unary-op` (plus lexical `identifier`, `literal`, `lvalue` — acceptable only if declared lexical).
- **`SetInitCmd` unrepresentable:** `program` admits only configurations and modules; S26's post-`emodule` `SetInitCmd` invocation is outside the grammar — the R3 reconciliation claim that S26 conforms is not supported by the R3 grammar.
- **Missing ordinary assignment forms:** S39 documents `n = 123`, `n += 3`, `n++`, `--`, and the full `+=`/`-=`/`*=`/`/=`/`%=`/`&=`/`^=`/`|=`/`<<=`/`>>=` set; the R3 grammar admits only `set` and `#=`/`=#`.
- **Missing qualified function calls:** function calls are bare `identifier[...]`; S34's unary-prefix shortcut (`Not x`, `Not Equal[a,b]`) and qualified invocations are unrepresented.
- **Missing `ErrorResponse`/`Finally` constructs:** S06 documents a full ErrorResponse section model; the grammar has no production for it.
- **Inferred enders** (`erecord`, `etuple`, `eenum`, `eswitch`) were included as if established; they are flagged as reconstruction-policy productions in R4.
- **Proposed constructs** (`switch`, `case`) were included without status marking in the production list.

The effective grammar (`05`) repairs reachability, adds the documented forms above, and marks every production as historically established, variant, proposed, or reconstruction policy.

## R4-SUP-07 — Conformance requirement granularity — CONFIRMED GAP

12 broad requirements for 297 rules is insufficiently traceable. The effective conformance set (`09`) is subdivided by observable domain (lexical, arithmetic grouping, overflow, type compatibility, assignment, parameters, references, error propagation, control flow, configuration, runtime dependencies), each with a future verification method. No arbitrary numerical target is imposed; coverage is driven by the observable-behaviour inventory.

## Disposition summary

| Finding | Disposition |
|---|---|
| R4-SUP-01 | Confirmed defect — grammar corrected (flat left-to-right infix); scope question to Group B |
| R4-SUP-02 | Confirmed systematic citation error — remapped and verified (table above) |
| R4-SUP-03 | Confirmed defect — observable parameter semantics specified; mechanism defers to D1 |
| R4-SUP-04 | Confirmed misleading terminology — replaced by Canonical Historical Reconstruction Profile |
| R4-SUP-05 | Apparent contradiction — reclassified as MText unit evidence gap (Group E) |
| R4-SUP-06 | Confirmed defects — effective grammar rebuilt with reachability/evidence marking |
| R4-SUP-07 | Confirmed gap — conformance set subdivided by observable domain |
