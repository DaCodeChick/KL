# 12 — Runtime and Standard Modules

**Sources:** S10 (module catalogue), S15 (MText), S13 (MArray),
S16 (MURL), S06 (MError), S22 (HCLibDoc index), S26 (MCLI, MFile,
number-style constants), S05 (runtime claims). All claims labelled.
**Principle:** a module listed in S10 as "to be added" is *announced*,
not documented. Only MText, MArray, MURL have pages; only the first
few commands of MText/MArray are detailed. MURL is a contents list
only. Everything else is example-only or absent.

## 1. Module catalogue as announced (S10)

**Present in corpus:** MText, MArray, MURL.

**"Module documentation to be added"** (S10 descriptions quoted
paraphrased — these are the only evidence for these modules):

| Module | Announced purpose (S10) |
|---|---|
| MGUI | GUI creation/display/management, local or remote GUI server; "no other way of displaying graphics or images" |
| MCLI | Text-based Command Line Interface |
| MSocket | Data transfer, networking, messaging, TCP/IP, ethernet; file data via URLs |
| MIndexedArray | Array of items with attributes indexed for fast searching; advanced associative array |
| MChain | Link records into traversable flat/hierarchical chains (list/tree); link types individually enabled |
| MMessage | Inter-process messaging, local and remote |
| MFileSys | File system, files, folders, volumes, disks |
| MDatabase | Database engines incl. SQL, sqlite, ODBC |
| MExtFlatten | Extensible Flattening Format (XFF) |
| MEncrypt | Encryption algorithms (AES) |
| MMsgDigest | Message digest / hashing / checksum (SHA, CRC, FNV) |
| MTime | Current time/date, elapsed time |
| MFracFloat | Unlimited-precision fractional floating-point, any radix; advanced maths, asymmetric cryptography |
| MJournalFile | Efficient message storage to a journal/log file |
| MBinDataReader | Read binary data files/streams, big/little endian |
| MBinDataMaker | Make binary data files, big/little endian |

**Third-party to be supported:** MZlib (zlib), MPNG (LibPNG),
MJPEG (IJG JPEG, or generic MImageDecoder), MImageMagick, MRegex
(PCRE or Oniguruma).

**DOCUMENTED as announcements only** (S10). No API, type, or command
evidence exists for any of these in the corpus. S22's class tree
partially corroborates *some* facilities (see §5) but in a different
naming system.

## 2. MText (S15) — partial documentation

- Purpose: text objects holding a changing amount of Unicode text;
  build text by appending pieces. Internally UTF8 / UTF16-BE /
  UTF16-LE; maximum "indefinitely large". Plain text only (no rich
  text). **DOCUMENTED** (S15 Description).
- **Documented commands:** the S15 body details 4 commands; a fifth,
  `MText.Set`, is documented in **S12** (not in S15's body): it sets a
  text variable's contents from a source text variable (2 parameters,
  both text-variable references; second parameter type
  `Ref[ReadOnly[TText]]`, compatible with quoted text). S15's body:
  `MText::Create outTxt`
  (creates empty object; replaces existing reference; on failure the
  variable is unchanged; non-subset reference); `MText::Append
  inDstTxt, inSrcTxt` (subset-aware; error list); `MText::AppendChar
  inTxt, inChar` (character by Unicode number); `MText::AppendInt
  inTxt, inIntVal, inNumFmt` (format options or number-format object;
  `**** TO DO: Document the number format options. Document number
  format objects.`). **DOCUMENTED** (S15).
- **Contents list only (45 command entries; 46 TOC items including
  Description):** `Set` (also documented in S12, above), `Append`,
  `AppendRepeated`, `AppendChar`, `AppendRepeatedChar`,
  `AppendLineBreak`, `AppendTab`, `AppendSpace`, `AppendInt`,
  `AppendDecInt`, `AppendFloat`, `AppendTime`, `AppendByteSize`,
  `Insert*`, `Replace`, `Remove`, `Clear`, `ClearAndReuse`,
  `Truncate`, `GetSize`, `IsEmpty`, `IsNotEmpty`, `Preallocate`,
  `FreeUnusedMemory`, `Move`, `Equal`, `Compare`, `BeginsWith`,
  `EndsWith`, `Find`, `FindChar`, `Contains`, `ToInteger`, `ToFloat`,
  `StoreChar`, `LoadChar`, `CountChars`, `CountBytes`, `ChangeCase`,
  `RemoveLeadTrailWhiteSpace`, `RemoveTruncatedChar`, `FixLineBreaks`.
  Signatures (parameter names only) are in S15's TOC. **EXAMPLE-
  SUPPORTED / TOC-supported** — semantics are **UNDOCUMENTED** for all
  but the five documented above (4 in S15, `Set` in S12).
- Naming: `MText::` (`::`) qualification and `RText` types in the body
  are the old model; S26 calls `MText.Set msg, "…"` on a `TText`
  variable with `.` qualification. **CONTRADICTORY generations** (AM-06,
  AM-07). The `::` form is **not** corroborated by S26.

## 3. MArray / MNumArray (S13) — partial documentation

- Purpose: homogeneous array objects (all items one type); variable
  count; 0-based ordinals shifting on insert/remove; maximum
  "indefinitely large". **DOCUMENTED** (S13 Description, Ordinals).
- **Detailed body (7 commands):** `MNumArray::Create outAry, inType`
  (basic numeric type only); `MNumArray::Append inAry, inValue`;
  `MNumArray::InsertAtStart`; `MNumArray::Insert inAry, inAtOrdinal,
  inValue` (insert *at* ordinal, before existing item; `inAtOrdinal >
  count` → `InvalidOrdinal` error); `MNumArray::Set` (value bigger
  than item type is **truncated** — TO DO suggests compile-time error
  instead); `MNumArray::Get` (its prose repeats the `Set` description
  verbatim — a copy error in the source, recorded as such); `GetCount`
  (subset count if subset). **DOCUMENTED** (S13).
- **Contents list only (51 command entries; 53 TOC items including Description/Ordinals):** `Set`, `Append`,
  `AppendRepeated`, `AppendItem`, `AppendItemRepeated`, `Insert*`,
  `Replace`, `Remove*`, `Truncate*`, `Preallocate`, `FreeUnusedMemory`,
  `SetItem*`, `GetItem*`, `FindItem*`, `Contains`, `Move*`, `Swap*`,
  `IntraCopy`, `InterCopy`, `SortAscending`, `SortDescending`,
  `SortedUnion`/`Intersection`/`Difference`/`SymmetricDifference`.
  TOC names (`AppendItem`, `GetItem`, `SetItem`) match S26's usage;
  body names (`Append`, `Set`, `Get`) do not — **AMBIGUOUS** whether
  these are overloads, revisions, or two APIs merged (AM-07).
- S26 uses `var ary, TArray[uint32];` + `MArray.AppendItem ary, 200;`
  etc. — a **variable-based** array model, not an `RNumArray` object
  created by `MNumArray::Create`. **EXAMPLE-SUPPORTED** (S26) and
  inconsistent with S13's body model (AM-06).

## 4. MURL (S16) — contents list only

- 38 command signatures in a TOC, **no body at all**: `Set`, `SetScheme`/
  `GetScheme`, `SetHostName`/`GetHostName`, `SetHostAddress`/
  `GetHostAddress`, `SetPortNumber`/`GetPortNumber` (+ `AsInt` forms),
  `SetNIC`/`GetNIC`, `SetUserName`/`GetUserName`,
  `SetPassword`/`GetPassword`, `SetSectionName`/`GetSectionName`,
  `SetFileType`/`GetFileType`, `SetPathStart`/`GetPathStart`,
  `SetPathName`/`GetPathName`/`GetPathTarget`, `AppendPathName`,
  `InsertPathName`, `RemovePathName`, `GetPathCount`, `AddOrReplaceQuery`,
  `RemoveQuery`, `GetQuery`, `GetQueryByOrdinal`, `GetQueryCount`,
  `AppendURL`, `ToText`, `FromText`. Parameter names only.
  **DOCUMENTED as signature list** (S16).
- S26 corroborates usage: `var url, TURL;`, `MURL.SetScheme url, "http";`,
  `MURL.AppendPathName url, "Foo", kFolder;`, `MURL.GetPathName inURL,
  itemOrd, itemName, pathItemType;` with `MURL.TPathItemType.kGoParent`
  / `kFolder` and `MURL.SetPathStart urlForFile, kProgramFolder;`
  (`kProgramFolder`, `kFile`, `kGoParent`, `kFolder` constants are
  **undocumented anywhere**). `PrintURL` also uses `MURL.GetScheme`,
  `MURL.GetHostName`, `MURL.GetPathCount`. **EXAMPLE-SUPPORTED** (S26).
- No URL grammar, escaping, scheme list, or error model is documented.
  **UNDOCUMENTED** (AM-60).

## 5. HCLibDoc / KLStdLib (S22) — index only

- S22 is the captured table of contents for the standard library
  reference: **588 entries** — 22 C-prefixed classes (`CText`, `CList(T)`,
  `CChain(T)`, `CDoubleChain(T)`, `CHierarchy(T)`, `CSocket`, `CUrl`,
  `CRaster`, `CTimer`, `CConsole`, `CStdConsole`, `CError`,
  `CNumberStyle`, `CTextBuilder8`, …), 12 structures, 20 enumerations,
  2 delegates, ~456 methods, 38 constructors, 36 fields. Full list in
  `01` §3.
- The class names mirror the module pages (`CText` ≈ MText, `CList(T)`
  ≈ MArray, `CUrl` ≈ MURL, `CConsole`/`CStdConsole` ≈ MCLI) and the
  method names mirror the TOCs (`CText.AppendUInt32`, `CList.GetItem`,
  `CUrl.AppendPathName`) — **INFERRED** correspondence, never stated.
  The `(T)` generic notation, `S`-structures, `T`-enumerations, and
  `in/out/io/dst/sd` parameter naming are **evidence of library design
  only**; no semantics, KL source, or binding rule exists in the corpus.
  **UNDOCUMENTED** (AM-08).
- `CError`/`CError.TErrorID` and `CText` number-format methods
  (`AppendUInt32(inVal, inOptions)`, `AppendDecInt`) corroborate that
  S26's `kDecimal`/`kHexadecimal`/`kDigitGrouping*` style constants
  existed in *some* form — but their definitions are absent.
  See AM-61.

## 6. MError (S06 only)

Documented in `11` §2. No standalone MError page exists in S10's index;
its commands are evidenced only by S06. `MError.kError.*` /
`MError.kOption.*` / `MError.kModule.*` constants are referenced, never
defined. **UNDOCUMENTED** (AM-56).

## 7. MCLI and MFile — example only (S26)

- `MCLI.Output "Hello world!";` / `MCLI.Output msg;` — the only MCLI
  evidence. **EXAMPLE-SUPPORTED** (S26, also S03/S08 examples use
  `MCLI.Output`).
- `MFile.Open openedFile, urlForFile, kReadAccess | kModifyAccess;`,
  `MFile.Load openedFile, 0, 100, msg;`, `MFile.Close openedFile;`,
  `MFile.Create newFile, newFileURL, kReadAccess | kModifyAccess |
  kOpenExisting;`, `MFile.SetData newFile, msg;` — all inside S26,
  including a commented-out block. Access constants (`kReadAccess`,
  `kModifyAccess`, `kOpenExisting`) are undocumented. **EXAMPLE-
  SUPPORTED only** (S26). No MFile/MFileSys page exists.
- `SetInitCmd MyProgram.Initialize;` (S26, after `emodule`) selects
  the entry command. **EXAMPLE-SUPPORTED only** — see `13`, AM-15.

## 8. Runtime facilities (claims only)

- Portable verifiable executable → native conversion on the user's
  machine, CPU-model optimisation; standalone native compilation also
  supported (S05). No runtime API, threading, I/O, or scheduling
  documentation exists. **DOCUMENTED as design intent; UNDOCUMENTED
  as mechanism** (see `13`).
- "Safety checks" that can be disabled (S05, S18) have no documented
  catalogue or configuration mechanism (Configurations page absent).
  **UNDOCUMENTED** (AM-14).
- Automatic memory management with no delete command (S05) — see `10` §1.

## 9. Standard-module summary table

| Module | Corpus evidence | Recorded in |
|---|---|---|
| MText | Page, 4 commands detailed in S15 + `Set` documented in S12, 45 TOC command entries | `12` §2 |
| MArray / MNumArray | Page, 7 commands detailed, 51 TOC command entries | `12` §3 |
| MURL | TOC only (38 signatures) | `12` §4 |
| MError | S06 command list | `11` §2 |
| MCLI | S26 + inline examples only | `12` §7 |
| MFile | S26 only | `12` §7 |
| MGUI, MCLI, MSocket, MIndexedArray, MChain, MMessage, MFileSys, MDatabase, MExtFlatten, MEncrypt, MMsgDigest, MTime, MFracFloat, MJournalFile, MBinDataReader, MBinDataMaker (16 to-be-added), MZlib, MPNG, MJPEG, MImageMagick, MRegex (5 third-party) | S10 announcement only | `12` §1 |
| KLStdLib (`C*` classes) | S22 index only (588 entries) | `12` §5 |
