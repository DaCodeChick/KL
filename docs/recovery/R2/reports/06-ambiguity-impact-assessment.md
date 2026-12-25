# Phase R2 — Ambiguity-Impact Assessment

**Scope control.** This report assesses *potential* impact only. No
ambiguity-register entry is formally resolved, reclassified or
rewritten by Phase R2; `docs/research/15-ambiguity-register.md` is
unchanged. All 60 distinct questions with residual openness remain
open. "Partially clarifying" means a recovered primary source narrows
the evidence base without removing the ambiguity.

## 1. Entries with recovered primary evidence

| AM | Candidates | Impact |
|---|---|---|
| AM-03 (KRE/runtime model) | R2-S015, R2-S024, R2-S025 | KRE landing page + new References model give the runtime/VM framing missing from R1; the reference model is now better evidenced, but the VM execution model remains undocumented. Partially clarifying. |
| AM-05 (definitions, embedding) | R2-S002, R2-S014 | Records/Tuples variant documents definitions vs instances, embedding rules and the boxed-record reference prohibition. Partially clarifying. |
| AM-06 (references) | R2-S015 | New reference model supersedes the OLD INFO page. Partially clarifying (nullability/dereference rules still variant-dependent). |
| AM-09 (Function Implementations) | R2-S002 | The missing Function Implementations page itself is recovered; return-value and Parameter semantics documented. Partially clarifying — pending owner/research reconciliation. |
| AM-10 (records) | R2-S014 | Substantially fuller record/tuple documentation. Partially clarifying. |
| AM-12 (unchecked variants) | R2-S010 | `Unchecked` command option documented. Partially clarifying. |
| AM-14 (compiler invocation / configuration) | R2-S001, R2-S006–S009, R2-S023, R2-S024 | Configurations page + landing pages + distribution listings. Partially clarifying (invocation and Generate/Debug/Optimize documented; no safety-check catalogue). |
| AM-15 (file organisation, InitCmd) | R2-S001, R2-S023, R2-S024, R2-S005 | `Info SetInitCmd`, Generate targets, and `CfgFC` invocation corroborated. Partially clarifying. |
| AM-19 (variable declarations) | R2-S016 | Capitalised forms confirmed; no new type rules. Partially clarifying. |
| AM-23 (literal text) | R2-S020 | Early capture shows the Configured Literal Text Sequences section was added later; confirms R1 version is the fuller one. Clarifying (chronology of the page only). |
| AM-24 (shortcut forms) | R2-S002, R2-S014, R2-S016 | `#=` SetRef/SetPtr documented in Variables variant; EndFunction/EndModule optional names documented. Partially clarifying. |
| AM-33 (reference functions) | R2-S011, R2-S015, R2-S021 | Catalogue and single-dereference semantics now in two independent variants. Partially clarifying. |
| AM-38 (expression semantics) | R2-S011 | Reference-function semantics in Expressions. Partially clarifying. |
| AM-46 (records/tuples) | R2-S014 | As AM-10. Partially clarifying. |
| AM-47 (overloads) | R2-S010 | `OverloadName` option documented. Partially clarifying. |
| AM-48 (Return) | R2-S002, R2-S012 | Return semantics in both Function Implementations and Flow Control (parameter vs no parameter). Partially clarifying. |
| AM-50 (Switch) | R2-S012 | **No resolution**: the KRE variant's Switch section is still unwritten. Confirms the ambiguity is historical, not an R1 gap. |
| AM-52 (boxed/unboxed) | R2-S014 | Boxed/unboxed definition documented explicitly. Partially clarifying. |
| AM-63 (`inc`) | R2-S012, R2-S016 | **No support**: no recovered page uses `inc`; only `Increment`/`incr`. Confirms AM-63. |

## 2. Entries with no recovered impact

The remaining 44 register entries (of 63) have no new primary evidence
in this phase, including all of AM-16–AM-18, AM-20–AM-22, AM-25–AM-29,
AM-31–AM-32, AM-34–AM-37, AM-39–AM-45, AM-49, AM-51, AM-53–AM-62.
In particular: AM-41 (MText units) is not clarified — the MText page
is a same-digest duplicate of the R1 version; AM-31 (TBool) is not
clarified — the Variable/Attribute Types capture is an exact
duplicate; AM-40 (operator precedence) is not clarified — the
`oper-prec.html` page is a same-digest duplicate of the R1 capture.

## 3. New ambiguities surfaced by recovery

1. **Tree divergence**: the `/kre/` and `/compiler/` trees contain
   different, sometimes contradictory, versions of the same pages
   (e.g. reference-function placement; Records completeness). Which
   tree reflects the shipping compiler is not documented.
2. **Configurations/Function Implementations exist only under `/kre/`**:
   whether the compiler tree ever had them is unknown (no captures).
3. **While semantics**: R2-S012 documents While/EndWhile forms that
   the R1 Flow Control page lacks — whether `While` was in the
   compiler version is undetermined.
4. **Command options**: the `Command` second-parameter options
   (R2-S010) have no counterpart in the R1 Command Implementations
   page; their status (implemented vs planned) is undocumented.

These are recorded as observations only; no new AM entries are created
in this phase.

## 4. Bottom line

19 entries are touched by recovered material; **zero are resolved**.
The recovered evidence materially strengthens AM-09, AM-10/46/52,
AM-14/15, AM-33 and AM-48, and confirms (rather than resolves)
AM-50 and AM-63. Formal disposition remains a Phase R3/R4 matter.
