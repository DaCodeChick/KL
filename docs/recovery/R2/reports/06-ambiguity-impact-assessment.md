# Phase R2 — Ambiguity-Impact Assessment

**Scope control.** This report assesses *potential* impact only. No
ambiguity-register entry is formally resolved, reclassified or
rewritten by Phase R2; `docs/research/15-ambiguity-register.md` is
unchanged. All 60 distinct questions with residual openness remain
open. "Partially clarifying" means a recovered primary source narrows
the evidence base without removing the ambiguity.

## 1. Entries with recovered primary evidence (11)

Recomputed by R2B against the raw captures for all 60 open questions
in `docs/research/15-ambiguity-register.md` (63 AM identifiers; 60
with residual openness). "Supported" means a recovered primary
source bears directly on the question. **None is resolved**.

| AM | Candidates | Impact |
|---|---|---|
| AM-05 (definitions, embedding) | R2-S002, R2-S014 | Records/Tuples variant documents definitions vs instances, embedding rules and the boxed-record reference prohibition. Partially clarifying. |
| AM-09 (Function Implementations) | R2-S002 | The missing Function Implementations page itself is recovered; return-value and Parameter semantics documented. Partially clarifying — pending owner/research reconciliation. |
| AM-10 (records) | R2-S014 | Substantially fuller record/tuple documentation. Partially clarifying. |
| AM-12 (unchecked variants) | R2-S010 | `Unchecked` command option documented. Partially clarifying. |
| AM-14 (compiler invocation / configuration) | R2-S001, R2-S006–S009, R2-S023, R2-S024 | Configurations page + landing pages + distribution listings. Partially clarifying (invocation and Generate/Debug/Optimize documented; no safety-check catalogue). |
| AM-15 (file organisation, InitCmd) | R2-S001, R2-S023, R2-S024, R2-S005 | `Info InitCommand`, Generate targets, and `CfgFC` invocation corroborated. Partially clarifying. |
| AM-24 (shortcut forms) | R2-S002, R2-S014, R2-S016 | SetRef/SetPtr shortcut documented in Variables variant — but contradictory within the source (`=#` prose vs `x #= y;` example; R2A-OBS-01); EndFunction/EndModule optional names documented. Partially clarifying; no canonical shortcut form selected. |
| AM-33 (reference functions) | R2-S011, R2-S015, R2-S021 | Catalogue and single-dereference semantics now in two independent variants. Partially clarifying. |
| AM-46 (records/tuples) | R2-S014 | As AM-10. Partially clarifying. |
| AM-48 (Return) | R2-S002, R2-S012 | Return semantics in both Function Implementations and Flow Control (parameter vs no parameter). Implicit return applies only to Command Implementations; Function Implementations require `Return` at least once. Partially clarifying. |
| AM-50 (Switch) | R2-S012 | **No resolution**: the KRE variant's Switch section is still unwritten. Confirms the ambiguity is historical, not an R1 gap. |

## 2. Entries checked with no supporting recovered evidence

The other 49 open questions were each checked against the recovered
candidates. The previous version of this report omitted six open
questions entirely (AM-02, AM-04, AM-07, AM-08, AM-11, AM-13) and
used 44-entry arithmetic against the wrong denominator (63 AM
identifiers rather than the 60 open questions). The corrected
accounting is: 11 supported + 49 not supported = 60 open questions.

Not supported (49): AM-02, AM-03, AM-04, AM-06, AM-07, AM-08,
AM-11, AM-13, AM-16, AM-17, AM-18, AM-19, AM-20, AM-21, AM-22, AM-23,
AM-25, AM-26, AM-27, AM-28, AM-29, AM-31, AM-32, AM-34, AM-35,
AM-36, AM-37, AM-38, AM-39, AM-40, AM-41, AM-42, AM-43, AM-44, AM-45,
AM-47, AM-49, AM-51, AM-52, AM-53, AM-55, AM-56, AM-57, AM-58,
AM-59, AM-60, AM-61, AM-62, AM-63.

(Excluded from this accounting, as in the register: AM-01 and AM-30
are fully resolved, and AM-54 is merged into AM-10. 11 supported +
49 not supported = 60 open questions.)

Notes on previously overstated or misattributed entries:

- **AM-03 (KRE/runtime model)**: R2-S024 and R2-S015 frame KRE/KDX 2
  and a new reference model, but no recovered source documents VM
  execution semantics; the claim is not supported at the level
  previously asserted.
- **AM-06 (references)**: R2-S015 is a parallel variant without an
  OLD INFO banner; supersession of R1 S21 is not established.
- **AM-19 (variable declarations)**: R2-S016 confirms capitalised
  forms only; no new type rules. Not supported.
- **AM-23 (literal text)**: R2-S020 shows only that this captured
  representation lacks the Configured Literal Text Sequences section
  present in R1 S12. Capture-date order does not establish that the
  section was "added later"; no chronology is asserted. Not supported.
- **AM-38 (expression semantics)**: R2-S011's reference-function
  catalogue is AM-33 evidence; no distinct expression-semantics
  support was established. Not supported.
- **AM-47 (overloads)**: `OverloadName` is one of several Command
  options in R2-S010; no dedicated overload semantics were
  recovered. Not supported.
- **AM-52 (boxed/unboxed)**: R2-S014 documents the Record/Tuple
  distinction but does not establish a separate boxed/unboxed
  semantics question. Not supported.
- **AM-63 (`inc`)**: **No support**: no recovered page uses `inc`;
  only `Increment`/`incr`. This confirms the negative evidence, it
  does not resolve the entry.
- Same-digest / duplicate captures clarify nothing new: AM-31 (TBool)
  — Variable/Attribute Types is an exact extracted-body duplicate;
  AM-40 (operator precedence) — `oper-prec.html` is a same-digest
  duplicate of the R1 capture; AM-41 (MText units) — the MText page
  is a same-digest duplicate of the R1 version.

## 3. New ambiguities surfaced by recovery

1. **Tree divergence**: the `/kre/` and `/compiler/` trees contain
   different, sometimes contradictory, versions of the same pages
   (e.g. reference-function placement; Records completeness). Which
   tree reflects the shipping compiler is not documented.
2. **Configurations/Function Implementations exist only under `/kre/`**:
   whether the compiler tree ever had them is unknown (no status-200
   captures in the recorded queries).
3. **While semantics**: R2-S012 documents While/EndWhile forms that
   the R1 Flow Control page lacks — whether `While` was in the
   compiler version is undetermined.
4. **Command options**: the `Command` second-parameter options
   (R2-S010) have no counterpart in the R1 Command Implementations
   page; their status (implemented vs planned) is undocumented.
5. **Assignment-shortcut contradiction (R2A-OBS-01)**: R2-S016's prose
   uses `=#` while its example uses `x #= y;` for the same SetRef/SetPtr
   shortcut. Preserved as recovered; no canonical form selected.

These are recorded as observations only; no new AM identifiers are
assigned in this phase.

## 4. Bottom line

11 of 60 open questions have supporting recovered primary evidence;
**zero are resolved**. The recovered evidence materially strengthens
AM-09, AM-10/46, AM-14/15, AM-33 and AM-48, and confirms (rather
than resolves) AM-50 and AM-63. Formal disposition remains a
Phase R3/R4 matter.
