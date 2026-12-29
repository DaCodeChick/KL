# 02 — Owner Decision Briefing

Decision groups are dependency-ordered. **Group A is presented first; R4 stops and awaits the owner's response.** Groups B–G follow in subsequent stages. Recommendations are recommendations, not authorizations. Historical facts are labelled as such; everything else is a reconstruction policy requiring explicit owner authorization.

## Group A — Canonical syntax and historical language profile

**Covers:** OD-R3-01, OD-R3-02, OD-R3-03, R4-SUP-04.

### Historical evidence

- **Declaration forms:** S26 (the only complete historical program) uses lowercase `module`, `cmd`, `ecmd`, `prm`, `var`, `set`, `if`/`elif`/`else`/`eif`, `repeat`/`erepeat`, `goto`, `loc`. S03 and S33 (Command Implementations, compiler and KRE trees) also use lowercase `cmd`/`ecmd`/`prm` in their examples; S02 (Command and Function References) and S18 use capitalized forms. The KRE tree is *not* uniformly lowercase (S35 `While`/`EndWhile`; S39 `Variable` in examples). **No clean generation boundary exists.**
- **Dot vs `::` qualification:** S26, S27, S34 use `.`; S15/S13 bodies use `::`. Both are historically evidenced.
- **Rebinding spelling:** S39 documents both: `SetRef x, y;` ≡ `x #= y;`, and states the `=#` shortcut sets the reference/pointer contained in a variable. The two spellings are historically co-present, not cleanly generational.
- **Type names:** S26/S39 use `uint`, `uint32`, `TText`, `TArray[uint32]`, `Ref[TText]`, bare `Ref TFile`; S18/S39 examples use `TUInt32`, `RefN[TUInt32]`; S02 uses `TBool`. `uint`/`int` widths are undocumented.
- **Text/array model:** S26 uses `TText` variables (`MText.Set`, `MText.AppendUInt32`) and `TArray[uint32]` (`MArray.AppendItem`/`SetItem`/`GetItem`). S15/S13 bodies document `RText`/`RNumArray` objects with `::` commands; their TOCs match S26's names. S29 documents MFile as a contents list only.
- **Case sensitivity:** no admitted source states it explicitly.

### Unresolved reconstruction problem

The reconstruction needs one canonical spelling set to be implementable, but the evidence does not establish a single historical dialect. Choosing a canonical profile is a project decision, not a historical finding.

### Recommended choice (supervisor recommendation, not authorized)

Adopt the **Canonical Historical Reconstruction Profile**: per-construct choices justified by their sources — lowercase declaration forms as in S26/S03/S33; dot qualification; `#=` for reference/pointer rebinding (with `=#` preserved as a historical variant); `TText`/`TArray` variable semantics; `uint`/`uint32` naming. Preserve all alternative spellings in a historical variant register; do not mechanically lowercase historical command names; do not introduce a class system. Treat alternate syntax as historical variants, not automatically accepted canonical syntax.

### Decisions requested in Group A

- **A1.** Authorize the Canonical Historical Reconstruction Profile as defined above (OD-R3-01, OD-R3-03).
- **A2.** Authorize the `TText`/`TArray` variable model as canonical, with `RText`/`RNumArray` preserved as historical variants (OD-R3-02).
- **A3.** Authorize `#=` as the canonical rebinding spelling; `=#` as variant only.
- **A4.** Authorize dot qualification as canonical; `::` as variant only.
- **A5.** Authorize case-sensitivity policy (recommended: identifiers and keywords are case-sensitive; lowercase canonical spellings only).
- **A6.** Authorize treatment of alternate historical syntax: variant register only, not canonical acceptance (recommended).

**Owner action required:** approve Group A as recommended, or modify individual decisions A1–A6. R4 stops here and awaits the response.

---

## Group B — Expressions, arithmetic, numeric semantics (pending Group A)

**Covers:** OD-R3-04, OD-R3-07, OD-R3-13, R4-SUP-01. Evidence: S17, S07, S34 (flat left-to-right infix, no precedence — historically established); S39 (assignment shortcuts, `++`/`--`); S34 (unary prefix shortcut, `InvSign`); S01 (Arithmetic Overflow page — to be re-verified in Group B stage); S33 `Unchecked` option. Open policies: flat grouping scope across comparison/logical operators; checked-by-default overflow; bare `uint`/`int` width (recommended: 32-bit, explicit policy); division-by-zero and signed-division behavior.

## Group C — Commands, functions, parameters, references, memory (pending)

**Covers:** OD-R3-06, OD-R3-10, R4-SUP-03. Evidence: S03/S33 parameter directions (Input copy-in, `Out` copy-back, `InOut`), reference parameters (reference copied, target not), S34 `set` pre-assignment value, S39 assignment shortcuts, S18/S38 reference/pointer functions, S37 `Create`, S05 automatic-memory claim. Open policies: observable lifetime guarantees (no dangling references); pointer creation/arithmetic; collector mechanism defers to D1.

## Group D — Control flow and error management (pending)

**Covers:** OD-R3-05, OD-R3-09. Evidence: S08, S35 (`while`/`ewhile` pre-/post-test, Early Return), S06 ErrorResponse search up the invocation chain with hidden base section. Open policies: `switch` admission (recommended: only to the extent an explicit policy establishes syntax/semantics); `translate` deferred unless authorized; error propagation is historically established (S06) — not an owner choice.

## Group E — Text, arrays, indexing, measurement (pending)

**Covers:** OD-R3-11, R4-SUP-05. Evidence: S18/S38 `GetSize`/`GetTargetSize` = bytes; S26 `lastSlashOffset` is unit-neutral (ASCII only); S15 UTF8/UTF16-BE/UTF16-LE internal storage. Open policies: operation-specific units (logical length vs storage size); MText.GetSize/Truncate unit; text indexing unit.

## Group F — Configuration and entry point (pending)

**Covers:** OD-R3-08. Evidence: S27 Configurations (`Info InitCommand`, `Info Name` mandatory, duplicate-`Info` error); S26 `SetInitCmd`. Recommendation: support both entry-point forms with defined coexistence (no invented precedence).

## Group G — Runtime and standard-library baseline (pending)

**Covers:** OD-R3-12. Evidence: S15/S13 bodies + TOCs, S16 MURL TOC, S29 MFile TOC, S22 index only, S10 announcements. Recommendation: baseline = documented functionality + narrowly scoped reconstruction for S26 compatibility + explicitly deferred remainder.
