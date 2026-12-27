# 16 — Object Model and Removed Features

## 1. The object model problem

The admitted corpus contains two object models that are never reconciled in the sources:

**Compiler-tree object model** (S15, S13 bodies):
- `RText` objects created by `MText::Create`; commands are `MText::Append`, `MText::AppendChar`, … (subset-aware, error-list returning).
- `RNumArray` objects created by `MNumArray::Create outAry, inType`; commands `Append`, `Insert`, `Set`, `Get`, `GetCount` (subset count).
- Qualification by `::`; types `RText`, `RNumArray`, `TUInt32`.

**KRE-tree variable model** (S26, S34, S39):
- `TText` variables manipulated by `MText.Set`, `MText.Append`, `MText.AppendUInt32`, … (no creation command shown).
- `TArray[uint32]` variables with `MArray.AppendItem`, `MArray.SetItem`, `MArray.GetItem`.
- Qualification by `.`; types `TText`, `TArray[T]`, `uint32`.

**R3 posture:** the KRE-tree variable model is canonical (owner decision OD-R3-01/02); the compiler-tree object model is preserved as a documented variant profile (CR-04). No admitted evidence states that one supersedes the other, and no chronology is invented.

## 2. Feature status register

| Feature | Status | Evidence |
|---|---|---|
| `while`/`ewhile` | `DOCUMENTED FEATURE` | S33 |
| `return` (early) | `DOCUMENTED FEATURE` | S33, S28 |
| `Create` (records) | `DOCUMENTED FEATURE` | S37 |
| `MakeRef`/`TargetOf` | `DOCUMENTED FEATURE` | S41 |
| `Configuration`/`Info` | `DOCUMENTED FEATURE` | S27 |
| Command options (`Inline`, `Unchecked`, `OverloadName`, `Export`, `Import`, `Stub`, `Predefined`) | `DOCUMENTED FEATURE` | S32 |
| `switch`/`case`/`default` | `PROPOSED` | S08, S23 |
| `translate`/`aso` | `UNFINISHED` | S23 |
| `enum` | `UNFINISHED` | S06 only |
| `MNumArray::Set` truncation | `UNFINISHED` (provisional) | S13 TO DO |
| `AppendInt` number formats | `UNFINISHED` (TO DO) | S15 |
| 16 "to be added" modules | `PROPOSED` | S10 |
| Third-party modules | `PROPOSED` | S10 |
| KLStdLib classes (S22) | `PROPOSED` (index only) | S22 |
| SIMD/vector commands | `PROPOSED` (claim only) | S05 |

## 3. Removed / obsolete features

**No feature is documented as removed in the admitted corpus.** In particular:

- `OBSOLETE` — no admitted source marks any construct obsolete. The capitalised generation and `::` qualification are *variant* profiles, not obsolete features; the compiler/KRE relationship is undetermined.
- `EXPLICITLY REMOVED` — no admitted source explicitly removes a feature. (S05's "no delete command" is a design property, not a removal.)
- The `=#` assignment form (S09) vs `#=` (S39) is a variant spelling, not a removal — S39 equates them.
- `MText.AppendDecInt` "not working currently" (S26 comment) is a bug note, not a removal.

Any future claim of removal requires new evidence, which R3 does not have.

## 4. Object-model consequences for R4

R4 must decide (OD-R3-02): whether the canonical `TText`/`TArray` model admits creation/destruction commands (S26 shows none), whether subset references survive in the canonical profile, and whether the `RText`/`RNumArray` API surface is retained as a compatibility layer or dropped. R3 records the question; it does not answer it.
