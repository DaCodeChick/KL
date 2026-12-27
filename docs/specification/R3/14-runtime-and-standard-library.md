# 14 — Runtime and Standard Library

Evidence: S10 (module catalogue), S15 (MText), S13 (MArray), S16 (MURL), S06 (MError), S22 (HCLibDoc index), S26 (MCLI, MFile), S05 (runtime claims). All claims labelled.

## 1. Module catalogue as announced (S10)

- `LIB-100` — Present in corpus: MText, MArray, MURL. **DOCUMENTED** (S10).
- `LIB-101` — "Module documentation to be added" (S10, announcements only): MGUI, MCLI, MSocket, MIndexedArray, MChain, MMessage, MFileSys, MDatabase, MExtFlatten, MEncrypt, MMsgDigest, MTime, MFracFloat, MJournalFile, MBinDataReader, MBinDataMaker. **DOCUMENTED** as announcements; no API, type, or command evidence exists for any of these. Status: `PROPOSED`.
- `LIB-102` — Third-party to be supported: MZlib, MPNG, MJPEG, MImageMagick, MRegex. **DOCUMENTED** as announcements only. Status: `PROPOSED`.
- `LIB-103` — A module listed as "to be added" is announced, not documented. **DOCUMENTED** (S10).

## 2. MText (S15)

- `LIB-110` — Purpose, Unicode, encodings, plain text only. **DOCUMENTED** (S15 Description).
- `LIB-111` — Body-documented commands: `MText::Create`, `MText::Append`, `MText::AppendChar`, `MText::AppendInt` (S15 body); `MText.Set` documented in S12. **DOCUMENTED**.
- `LIB-112` — 45 further contents-list commands (AppendRepeated, AppendLineBreak, Insert*, Replace, Remove, Clear, GetSize, IsEmpty, Find, …) are signature-list only. **DOCUMENTED** as signature list; semantics **UNDOCUMENTED**.
- `LIB-113` — `AppendInt` number-format options: explicitly TO DO. **UNFINISHED**.

## 3. MArray / MNumArray (S13)

- `LIB-120` — Purpose, homogeneity, ordinals. **DOCUMENTED** (S13 Description).
- `LIB-121` — Body-documented commands: `MNumArray::Create`, `Append`, `InsertAtStart`, `Insert`, `Set`, `Get`, `GetCount`. **DOCUMENTED** (S13). (`Get`'s prose repeats `Set`'s description verbatim — a copy error in the source, recorded as such.)
- `LIB-122` — 51 contents-list commands are signature-list only. **DOCUMENTED** as signature list; semantics **UNDOCUMENTED**.
- `LIB-123` — Canonical model is the S26 variable-based `TArray` (`MArray.AppendItem`/`SetItem`/`GetItem`) — see `LIB-011`. The S13 body model is the variant profile (CR-04).

## 4. MURL (S16)

- `LIB-130` — Contents list only: 38 command signatures, no body. **DOCUMENTED** as signature list (S16).
- `LIB-131` — S26 corroborates usage (`SetScheme`, `AppendPathName`, `GetPathName`, `SetPathStart`, `GetScheme`, `GetHostName`, `GetPathCount`). **EXAMPLE-SUPPORTED** (S26).
- `LIB-132` — URL grammar, escaping, scheme list, error model: **UNDOCUMENTED** (AM-60).

## 5. MError (S06)

- `LIB-140` — Documented in `11` §2. No standalone page. Constants referenced, never defined. **UNDOCUMENTED** (AM-56).

## 6. MCLI and MFile — example only (S26)

- `LIB-150` — `MCLI.Output "Hello world!";` / `MCLI.Output msg;`. **EXAMPLE-SUPPORTED** (S26; also S03/S08 examples).
- `LIB-151` — `MFile.Open`, `MFile.Load`, `MFile.Close`, `MFile.Create`, `MFile.SetData`; access constants `kReadAccess`, `kModifyAccess`, `kOpenExisting` undocumented. **EXAMPLE-SUPPORTED** only (S26).

## 7. HCLibDoc / KLStdLib (S22)

- `LIB-160` — S22 is the standard-library reference index: 588 entries (22 C-prefixed classes, 12 structures, 20 enumerations, 2 delegates, ~456 methods, 38 constructors, 36 fields). **DOCUMENTED** as index.
- `LIB-161` — Class names mirror the module pages (`CText` ≈ MText, `CList(T)` ≈ MArray, `CUrl` ≈ MURL, `CConsole` ≈ MCLI); method names mirror the TOCs. Correspondence is **INFERRED**, never stated.
- `LIB-162` — The `(T)` generic notation, `S`-structures, `T`-enumerations, and `in/out/io/dst/sd` parameter naming evidence library *design* only. No semantics, KL source, or binding rule exists. **UNDOCUMENTED** (AM-63).
- `LIB-163` — `CError`/`CError.TErrorID` and `CText` number-format methods corroborate that S26's number-style constants existed in *some* form; their definitions are absent. **INFERRED**.

## 8. Runtime facilities

- `LIB-170` — Portable verifiable executable → native conversion; CPU-model optimisation; standalone native compilation. **DOCUMENTED** as design intent (S05). No runtime API, threading, I/O, or scheduling documentation exists. **UNDOCUMENTED** as mechanism.
- `LIB-171` — "Safety checks" that can be disabled (S05, S18) have no documented catalogue or configuration mechanism. **UNDOCUMENTED** (AM-14).

## 9. Standard-library status summary

| Facility | Status |
|---|---|
| MText (5 documented commands) | `DOCUMENTED FEATURE` |
| MText (45 TOC commands) | `UNDOCUMENTED` (signatures only) |
| MArray (7 documented commands) | `DOCUMENTED FEATURE` |
| MArray (51 TOC commands) | `UNDOCUMENTED` (signatures only) |
| MURL (38 signatures) | `UNDOCUMENTED` (signatures only) |
| MError | `DOCUMENTED FEATURE` (S06) |
| MCLI, MFile | `EXAMPLE-SUPPORTED` |
| 16 "to be added" modules | `PROPOSED` (announcements) |
| KLStdLib (S22) | `UNDOCUMENTED` (index only) |
