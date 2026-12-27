# 17 — Ambiguity Reconciliation

**Source register:** `docs/research/15-ambiguity-register.md` (63 entries, AM-01…AM-63; 62 distinct questions; 60 with residual openness). The original register is **not modified**. R3 dispositions are recorded here and in `manifests/AMBIGUITY-DISPOSITIONS.json`.

**Preserved accounting:** 2 resolved (AM-01 by owner authority; AM-30 by primary evidence); 5 partially resolved in R1 (AM-19, AM-24, AM-31, AM-36, AM-41); 55 unresolved; 1 merged (AM-54 into AM-10). R3 re-dispositions all 60 open questions using the admitted corpus (S01–S45, CX-01–CX-02). Dispositions use exactly one of: `EVIDENCE-RESOLVED`, `PARTIALLY CLARIFIED`, `UNRESOLVED — HISTORICAL CONTRADICTION`, `UNRESOLVED — INSUFFICIENT EVIDENCE`, `OWNER RECONSTRUCTION DECISION REQUIRED`, `DEFERRED — ARCHITECTURE OR IMPLEMENTATION DECISION`.

**Disposition totals:** EVIDENCE-RESOLVED 8; PARTIALLY CLARIFIED 27; OWNER RECONSTRUCTION DECISION REQUIRED 3; UNRESOLVED — HISTORICAL CONTRADICTION 1; UNRESOLVED — INSUFFICIENT EVIDENCE 20; DEFERRED — ARCHITECTURE OR IMPLEMENTATION DECISION 1. Total 60.

## 1. Preserved entries

| ID | Original status | R3 treatment |
|---|---|---|
| AM-01 | Fully resolved (owner authority) | Preserved resolved. Not re-dispositioned. |
| AM-30 | Fully resolved (primary evidence) | Preserved resolved. Not re-dispositioned. |
| AM-54 | Merged into AM-10 | Preserved as merged. Disposition follows AM-10. |

## 2. Dispositions

| ID | Question (short) | R3 disposition | Rationale (new evidence) |
|---|---|---|---|
| AM-02 | `{ }` comment semantics | `EVIDENCE-RESOLVED` | S31 (admitted in R2) documents nesting; S26 corroborates. See `LEX-011`. |
| AM-03 | Command vs function return value | `EVIDENCE-RESOLVED` | S28/S34: commands have no return value; `Return` arity distinguishes. See `CAL-002`. |
| AM-04 | Parameter kinds (copy/ref/out) | `PARTIALLY CLARIFIED` | S28 refines kinds; default passing rule still open (AM-23). See `DEC-021`. |
| AM-05 | Capitalised vs lowercase keywords | `OWNER RECONSTRUCTION DECISION REQUIRED` | Canonical profile proposed (lowercase); owner ratification required. OD-R3-01. |
| AM-06 | Two generations: `RText`/`RNumArray` vs `TText`/`TArray` | `OWNER RECONSTRUCTION DECISION REQUIRED` | Canonical model proposed; owner decision required. OD-R3-02. |
| AM-07 | `::` vs `.` qualification | `OWNER RECONSTRUCTION DECISION REQUIRED` | Canonical dot proposed; owner decision required. OD-R3-01. |
| AM-08 | HCLibDoc class/method correspondence | `UNRESOLVED — INSUFFICIENT EVIDENCE` | S22 remains index-only; correspondence is inferred only. |
| AM-09 | `switch`/`translate` distinctness | `UNRESOLVED — INSUFFICIENT EVIDENCE` | S08/S23 only; syntax variants conflict (CR-12). OD-R3-05. |
| AM-10 | (merged target of AM-54) | `PARTIALLY CLARIFIED` | Admitted KRE pages clarify parts; residual openness remains. |
| AM-11 | Operator precedence (`*`/`/` vs `+`/`-`) | `UNRESOLVED — HISTORICAL CONTRADICTION` | S17/S26 left-to-right vs S07 equivalences (CR-06). OD-R3-04. |
| AM-12 | `Checked`/`Unchecked` coverage | `PARTIALLY CLARIFIED` | S32 documents `Unchecked` option; expression-level coverage still open. |
| AM-13 | Overloading mechanism | `EVIDENCE-RESOLVED` | S32 `OverloadName` documents mechanism and default. See `CAL-012`. |
| AM-14 | Safety-check catalogue / configuration | `PARTIALLY CLARIFIED` | S27 Configurations page now admitted; check catalogue itself still absent. |
| AM-15 | Import/linkage mechanism | `PARTIALLY CLARIFIED` | S32 `Import`/`Stub`/`Predefined` document mechanism; standard-module linkage still open. |
| AM-16 | `While`/`EndWhile` condition placement | `EVIDENCE-RESOLVED` | S33 documents pre-/post-test forms and exclusivity. See `CTL-020`. |
| AM-17 | `module`/`emodule` pairing | `EVIDENCE-RESOLVED` | S28 documents optional ender names and matching rule. |
| AM-18 | Type system (primitive set) | `PARTIALLY CLARIFIED` | S40 enumerates types; bare `uint`/`int` widths still open. OD-R3-13. |
| AM-19 | Types as expressions | `PARTIALLY CLARIFIED` | S24 + S40; type-arithmetic operator set still undocumented. |
| AM-20 | Function result mechanism | `EVIDENCE-RESOLVED` | S28 `Return ⟨expression⟩` documents the mechanism. |
| AM-21 | Parameter order / named parameters | `UNRESOLVED — INSUFFICIENT EVIDENCE` | No admitted source shows named-parameter invocation. |
| AM-22 | Command options (`Inline`, `Unchecked`) | `EVIDENCE-RESOLVED` | S32 documents all seven options. See `CAL-011`. |
| AM-23 | Default parameter passing (copy vs reference) | `DEFERRED — ARCHITECTURE OR IMPLEMENTATION DECISION` | Behavioural, not historical; deferred to R4/D1. |
| AM-24 | Reference parameter semantics / subsets | `PARTIALLY CLARIFIED` | S41 `MakeRef`/`TargetOf` clarify references; subset syntax still undocumented. |
| AM-25 | Entry point (`SetInitCmd` vs `Info InitCommand`) | `PARTIALLY CLARIFIED` | S27 documents `Info InitCommand`; precedence vs `SetInitCmd` open (CR-07). OD-R3-08. |
| AM-26 | Tuple contents / creation | `PARTIALLY CLARIFIED` | S37 `Create` clarifies records; tuple `Create` inferred only. |
| AM-27 | Module scope | `PARTIALLY CLARIFIED` | S03/S28 clarify declaration scope; cross-module visibility still open. |
| AM-28 | Function evaluation order | `UNRESOLVED — INSUFFICIENT EVIDENCE` | No admitted source addresses it. |
| AM-29 | Compile-time determinability rules | `UNRESOLVED — INSUFFICIENT EVIDENCE` | Requirements documented; general rules absent. |
| AM-31 | `TBool` occurrences (S24/R2-S017) | `PARTIALLY CLARIFIED` | R2E corrected citation (S25, R2-S016); S40 documents `TBool` existence; usage question remains open. See `TYP-012`. |
| AM-32 | Integer overflow default | `PARTIALLY CLARIFIED` | S32 `Unchecked` documents opt-out; default still open. OD-R3-07. |
| AM-33 | Floating-point arithmetic rules | `UNRESOLVED — INSUFFICIENT EVIDENCE` | No admitted source states rounding/NaN rules. |
| AM-34 | Text model | `PARTIALLY CLARIFIED` | S15 + S26 + S12 clarify `TText`; `RText` variant preserved (CR-04). |
| AM-35 | Array model | `PARTIALLY CLARIFIED` | S13 + S26 clarify `TArray`; `RNumArray` variant preserved (CR-04). |
| AM-36 | `GetSize` units | `PARTIALLY CLARIFIED` | S42 byte-oriented for `GetTargetSize`; S26 character-offset usage conflicts (CR-08). OD-R3-11. |
| AM-37 | Type compatibility | `PARTIALLY CLARIFIED` | S25 upgrading + S13 truncation clarify parts; general rules absent. |
| AM-38 | (INFERRED determination by omission) | `UNRESOLVED — INSUFFICIENT EVIDENCE` | R1 determination by omission is not evidence; remains open. |
| AM-39 | `switch` in flow control | `UNRESOLVED — INSUFFICIENT EVIDENCE` | S08 patterns only; syntax variants conflict (CR-12). OD-R3-05. |
| AM-40 | Variadic binding | `UNRESOLVED — INSUFFICIENT EVIDENCE` | S07/S26 examples only; binding rule absent. |
| AM-41 | `GetSize` intrinsic unit | `PARTIALLY CLARIFIED` | As AM-36; S42 byte-oriented statement vs S26 usage. |
| AM-42 | Text size semantics | `PARTIALLY CLARIFIED` | S15 encodings + S42 clarify parts; unit question remains (CR-08). |
| AM-43 | Measurement units | `UNRESOLVED — INSUFFICIENT EVIDENCE` | No admitted source defines a unit system. |
| AM-44 | Pointer vs reference distinction | `PARTIALLY CLARIFIED` | S41 function table clarifies; rule-level distinction inferred. OD-R3-10. |
| AM-45 | Reference creation | `PARTIALLY CLARIFIED` | S41 `MakeRef` documents creation; subset creation still open. |
| AM-46 | Dereference semantics | `PARTIALLY CLARIFIED` | S41 `TargetOf` documents direct-target semantics. |
| AM-47 | Pointer creation | `PARTIALLY CLARIFIED` | S41 table evidences pointer functions; creation mechanism open. |
| AM-48 | Pointer arithmetic | `UNRESOLVED — INSUFFICIENT EVIDENCE` | No admitted source addresses it. |
| AM-49 | Null references | `PARTIALLY CLARIFIED` | S41 `EqualNull` + S37 nullability clarify; dereference behaviour open. |
| AM-50 | `switch` syntax | `UNRESOLVED — INSUFFICIENT EVIDENCE` | S08 vs S23 syntax variants (CR-12). OD-R3-05. |
| AM-51 | Record instance creation | `EVIDENCE-RESOLVED` | S37 `Create` command/function documents creation. See `MEM-002`. |
| AM-52 | Garbage collection / lifetime | `UNRESOLVED — INSUFFICIENT EVIDENCE` | S05 claim only; no mechanism in admitted corpus. OD-R3-06. |
| AM-53 | Uninitialised values | `PARTIALLY CLARIFIED` | S34/S39 clarify declaration forms; initial-value semantics still open. |
| AM-55 | `enum` declaration syntax | `UNRESOLVED — INSUFFICIENT EVIDENCE` | S06 example only. |
| AM-56 | `MError` constants | `UNRESOLVED — INSUFFICIENT EVIDENCE` | Referenced, never defined. |
| AM-57 | Error propagation | `UNRESOLVED — INSUFFICIENT EVIDENCE` | S06 responses only; propagation absent. OD-R3-09. |
| AM-58 | Record attribute access | `PARTIALLY CLARIFIED` | S37 dot access documents access; remaining attribute rules open. |
| AM-59 | Diagnostic format | `UNRESOLVED — INSUFFICIENT EVIDENCE` | No admitted source specifies diagnostics. |
| AM-60 | MURL constants / URL grammar | `UNRESOLVED — INSUFFICIENT EVIDENCE` | S16 TOC + S26 usage only; constants undefined. |
| AM-61 | Number-style constants | `UNRESOLVED — INSUFFICIENT EVIDENCE` | S26 usage only; definitions absent (S15 TO DO). |
| AM-62 | Configuration system | `PARTIALLY CLARIFIED` | S27 documents Configurations; safety-check config still absent. |
| AM-63 | Standard library (KLStdLib) | `UNRESOLVED — INSUFFICIENT EVIDENCE` | S22 index only; no semantics or binding rules. |

## 3. What R3 does not do

R3 does not modify the original register, does not reclassify the 2 resolved entries, does not split AM-54 from AM-10, and does not claim that any `PARTIALLY CLARIFIED` entry is resolved. Every `OWNER RECONSTRUCTION DECISION REQUIRED` and `DEFERRED` entry is handed to R4 in `19`.
