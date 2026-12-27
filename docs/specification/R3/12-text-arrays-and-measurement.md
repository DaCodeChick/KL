# 12 — Text, Arrays, and Measurement

Evidence: S15 (MText), S13 (MArray/MNumArray), S16 (MURL), S42 (admitted KRE page), S26 (usage). All claims labelled.

## 1. Text

- `LIB-001` — Text objects hold a changing amount of Unicode text; internally UTF8 / UTF16-BE / UTF16-LE; maximum "indefinitely large"; plain text only. **DOCUMENTED** (S15 Description).
- `LIB-002` — Canonical model: `TText` variables manipulated by `MText.*` commands (`MText.Set`, `MText.Append`, `MText.AppendChar`, `MText.AppendUInt32`, `MText.Truncate`, `MText.GetSize`). **EXAMPLE-SUPPORTED** (S26); `MText.Set` rule in S12.
- `LIB-003` — `MText.Set ⟨dst⟩, ⟨src⟩` — second parameter `Ref[ReadOnly[TText]]`, compatible with quoted text. **DOCUMENTED** (S12).
- `LIB-004` — `MText::Create` / `RText` object model (S15 body) is the compiler-tree variant. **CONTRADICTORY** (CR-04).
- `LIB-005` — S15 documents 4 commands in its body (`Create`, `Append`, `AppendChar`, `AppendInt`); 45 further commands are contents-list only. **DOCUMENTED** (S15).
- `LIB-006` — `AppendInt`'s number-format options are explicitly TO DO in S15. **DOCUMENTED** as unfinished — see `LIB-020`.
- `LIB-007` — `GetSize` unit semantics (bytes vs characters): S42 (admitted in R2) states byte-oriented size for `GetTargetSize` and `GetSize`; S26 uses `MText.GetSize` as a character offset for `Truncate` (lines 250–257). **CONTRADICTORY** (CR-08). AM-41 partially clarified (see `17`).

## 2. Arrays

- `LIB-010` — Homogeneous arrays, variable count, 0-based ordinals shifting on insert/remove, maximum "indefinitely large". **DOCUMENTED** (S13 Description).
- `LIB-011` — Canonical model: `var ary, TArray[uint32];` with `MArray.AppendItem`, `MArray.SetItem`, `MArray.GetItem`. **EXAMPLE-SUPPORTED** (S26).
- `LIB-012` — `MNumArray::Create` / `Append` / `Insert` / `Set` / `Get` (S13 body) is the compiler-tree variant; TOC names (`AppendItem`, `GetItem`) match S26, body names do not. **CONTRADICTORY** (CR-04/CR-05 family).
- `LIB-013` — `MNumArray::Set` truncates oversized values (provisional, TO DO). **DOCUMENTED** (S13); status `UNFINISHED`.
- `LIB-014` — `Insert` at ordinal inserts *before* the existing item; `inAtOrdinal > count` → `InvalidOrdinal` error. **DOCUMENTED** (S13).
- `LIB-015` — 51 TOC-only commands (AppendRepeated, SortAscending, SortedUnion, …) are **UNDOCUMENTED** for semantics.

## 3. Number styles

- `LIB-020` — Number-style flag constants: `kDecimal`, `kHexadecimal`, `kBinary`, `kDigitGrouping3`, `kDigitGrouping4`, `kMinWholeDigits8`, `kRadixPrefix`. **EXAMPLE-SUPPORTED** (S26 only). No definitions, numeric values, or `AppendUInt32` options parameter exist in the admitted corpus. **UNDOCUMENTED** (AM-61).
- `LIB-021` — S26's comment admits `MText.AppendDecInt` "is not working currently", so `AppendUInt32` is used instead. **EXAMPLE-SUPPORTED** — a historical bug note; `AppendUInt32` appears nowhere in S15 (only in S22's `CText`).

## 4. Measurement

- `LIB-030` — Measurement units (e.g. `GetSize` bytes vs characters; `MText.AppendByteSize`) are **UNDOCUMENTED** beyond the S42 byte-oriented statement for `GetTargetSize`. AM-43 remains `UNRESOLVED — INSUFFICIENT EVIDENCE`.
- `LIB-031` — `MTime` (time/date) is announced only in S10. **DOCUMENTED** as announcement only.

## 5. URLs

- `LIB-040` — `MURL` is a contents list only (38 signatures, no body). **DOCUMENTED** as signature list (S16).
- `LIB-041` — S26 usage: `var url, TURL;`, `MURL.SetScheme`, `MURL.AppendPathName url, "Foo", kFolder;`, `MURL.GetPathName`, `MURL.SetPathStart urlForFile, kProgramFolder;`. **EXAMPLE-SUPPORTED** (S26).
- `LIB-042` — Path-item constants (`kFolder`, `kFile`, `kGoParent`, `kProgramFolder`) are undocumented anywhere. **UNDOCUMENTED** (AM-60).
- `LIB-043` — No URL grammar, escaping, or scheme list is documented. **UNDOCUMENTED** (AM-60).

## 6. Text/array status summary

| Facility | Status |
|---|---|
| `TText` variable model | `DOCUMENTED FEATURE` (S26 + S12) |
| `RText` object model | variant profile (CR-04) |
| `TArray` variable model | `DOCUMENTED FEATURE` (S26) |
| `RNumArray` object model | variant profile (CR-04) |
| Number-style constants | `EXAMPLE-SUPPORTED` (AM-61) |
| `GetSize` units | `CONTRADICTORY` (CR-08, OD-R3-11) |
| MURL constants | `UNDOCUMENTED` (AM-60) |
