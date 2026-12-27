# 18 — Contradictions Register

Every material contradiction in the admitted corpus, preserved. No variant is preferred by capture date, modernity, ease of implementation, language resemblance, or documentation-tree membership. Canonical-profile readings are proposals for owner ratification (R4), not historical findings.

| ID | Construct | Reading A | Reading B | R3 posture | Owner decision |
|---|---|---|---|---|---|
| CR-01 | Reference/pointer rebinding assignment | `=#` (S09, compiler tree) | `#=` (S39, KRE tree); S39 explicitly equates the two ("the last 2 lines … are equivalent") | Canonical `#=`; `=#` variant. Semantically equivalent per S39; spelling choice is a reconstruction decision. | OD-R3-01 |
| CR-02 | Keyword generation | Capitalised `Module`/`Command`/`Parameter` (S02, S18) | Lowercase `module`/`cmd`/`prm` (S03, S26, S28–S44) | Canonical lowercase; capitalised preserved as variant profile. | OD-R3-01 |
| CR-03 | Qualification | `::` (`MText::Create`, S15/S13 bodies) | `.` (`MText.Set`, S26, S34) | Canonical dot; `::` variant. | OD-R3-01 |
| CR-04 | Text/array object model | `RText`/`RNumArray` objects via `MText::Create`/`MNumArray::Create` (S15, S13 bodies) | `TText`/`TArray` variables (S26, S34) | Canonical variable model; object model preserved as variant. | OD-R3-02 |
| CR-05 | MText/MArray command names | Body names `Append`/`Set`/`Get` (S13) | TOC/S26 names `AppendItem`/`SetItem`/`GetItem` (S13 TOC, S26) | Canonical TOC/S26 names; body names variant. Unclear whether overloads or revisions. | OD-R3-02 |
| CR-06 | `*`/`/` precedence | Equal precedence, left-to-right (S17; S26 answer 4149) | Conventional higher precedence implied by S07 infix/prefix equivalences | Canonical left-to-right equal precedence (corroborated by S26 recomputation). | OD-R3-04 |
| CR-07 | Entry point | `SetInitCmd MyProgram.Initialize;` after `emodule` (S26 only) | `Info InitCommand, MyProgram.Initialize;` (S27) | Both preserved; precedence undetermined. | OD-R3-08 |
| CR-08 | `GetSize` units | Byte-oriented (S42 `GetTargetSize`/`GetSize`) | Character offset used for `MText.Truncate` (S26 lines 250–257) | Preserved; canonical unit undecided. | OD-R3-11 |
| CR-09 | Record instance creation | Deferred / TO DO (S19) | `Create` command/function (S37) | S37 is the later admitted evidence and documents the mechanism; S19 TO DO treated as superseded *within the admitted corpus* (not as a chronology claim). | — (resolved by evidence, AM-51) |
| CR-10 | Type naming | `TUInt32`, `RText` (compiler tree) | `uint32`, `TText` (KRE tree) | Canonical KRE-tree names; mapping inferred. | OD-R3-01 |
| CR-11 | Command return value | Commands have no return value (S28, S34) | S02-era examples imply command results | S28/S34 reading adopted (AM-03 resolved). | — (resolved by evidence) |
| CR-12 | `switch` syntax | `default;` no colon, stacked cases (S08) | `default:` with colon, range case `300 .. 399` (S23) | Both preserved; `switch` remains `PROPOSED`. | OD-R3-05 |
| CR-13 | Documentation-tree authority | Compiler tree (S01–S26) | KRE tree (S27–S45) | **Historically undetermined.** No chronology invented; canonical profile is a reconstruction proposal. | OD-R3-01 |
| CR-14 | MURL constants | Used in S26 (`kFolder`, `kGoParent`, `kProgramFolder`) | Defined nowhere in S16 or any admitted source | Preserved as `UNDOCUMENTED` (AM-60). | OD-R3-12 |
| CR-15 | Safety checks vs `Unchecked` | Safety checks as a global configuration (S05, S18) | `Unchecked` as a per-implementation option (S32) | Both preserved; relationship undetermined. | OD-R3-07 |

## Resolution posture summary

- Resolved by evidence within the admitted corpus: CR-09, CR-11 (AM-51, AM-03).
- Semantically narrowed but spelling undecided: CR-01 (S39 equivalence).
- Canonical reading proposed, owner ratification required: CR-02, CR-03, CR-04, CR-05, CR-06, CR-10, CR-13.
- Fully open: CR-07, CR-08, CR-12, CR-14, CR-15.
