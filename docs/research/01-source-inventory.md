# 01 — Source Inventory

> Corpus: `~/Documents/GitHub/KL-old/ref/` — confirmed by the project
> owner on 2026-12-20 as the correct and authorized corpus; the briefed
> `refs/` path was a typographical error (AM-01, resolved; see `00` §2).
> Read-only; nothing in the corpus was
> modified. HTML files are Wayback Machine captures of
> `http://www.haxial.com/products/compiler/docs/` (and one `HCLibDoc/`
> navigation capture). Capture dates below are the Wayback timestamp embedded
> in each file's "saved from url" comment / toolbar — i.e. the capture used
> for this research, **not** necessarily the last revision of the page.
> Capture-count ranges shown in each file's toolbar were used only to note
> that other captures may exist; they were not consulted (authority is the
> local corpus only).

## 1. Inventory summary

- **Files discovered: 26** — 25 HTML documentation pages + 1 KL example.
- **Directories:** `ref/` and `ref/examples/` only.
- **All 26 examined** (full text read; Table of Content analysed as a
  structured index — see §3, S22). Coverage is verified in `16`.
- **Not in corpus, though linked from S10:** `func-impls.html` (Function
  Implementations), `configurations.html` (Configurations), and all
  module pages listed under "Module documentation to be added" /
  "Third-party libraries" except MText, MArray, MURL (see §4).
- **No other file types** (images, CSS, JS) were present as standalone
  files in `ref/`. Most `*_files/` references are **Wayback playback
  assets** (athena.js, wombat.js, banner CSS, toolbar icons), not
  original Haxial files. The one original companion asset referenced
  is S17's `Operator Precedence_files/op-pref-form.gif`, whose
  `*_files/` directory is **absent** — that image is unrecoverable.

## 2. Per-file inventory

Sizes are file bytes as found. "Language content" distinguishes the page's
own documentation body from Wayback toolbar / navigation boilerplate
(present in every HTML file and excluded from findings).

| ID | File (bytes) | Original URL (path) | Capture used | Content / completeness |
|---|---|---|---|---|
| S01 | `Arithmetic Overflow.html` (17,208) | `docs/arith-overflow.html` | 2009-03-04 | **Complete as written.** Overflow-as-error, contrast with C++ truncation, "circular add". No function-level detail. |
| S02 | `Command and Function References.html` (17,723) | `docs/cmd-refs.html` | 2009-01-05 | **Mostly complete.** Command/Function References, `Stub`, `Invoke`. Examples use a *different* syntax generation (`Module`/`Command`/`EndCommand`/`Parameter`/`Variable`) from S03/S25/S26 — see AM-05. |
| S03 | `Command Implementations.html` (30,462) | `docs/cmd-impls.html` | 2008-06-05 | **Complete as written.** `cmd`/`ecmd`, `module`/`emodule`, `prm`, parameter directions, omission, named invocation. The `@` output-shortcut TO DO is in S25, not here (see AM-27). |
| S04 | `Criticisms of Other Languages.html` (21,483) | `docs/other-langs.html` | 2009-01-05 | Polemical comparison to C/C++/C#. **Not language specification** except insofar as it reveals naming philosophy and the author's claims. Recorded in `02` only as opinion/rationale. |
| S05 | `Design Philosophy and Advantages.html` (29,027) | `docs/philos-and-adv.html` | 2009-01-05 | **Complete as written.** Philosophy, audience, automatic memory management, no-crash claim, portable verifiable executable, speed, mathematics distinction. |
| S06 | `Error Management.html` (34,795) | `docs/errors.html` | 2008-06-05 | **Complete as written.** Error objects (`MError.*`), `ErrorResponse`, `Finally`, safety levels, `MError.Fail`/`FailIf`, error-type number format, one `enum` example. Examples use obsolete `RText`/`RNumArray`/`R` reference spellings in places — AM-06. |
| S07 | `Expressions.html` (38,376) | `docs/expressions.html` | 2009-01-05 | **Complete as written.** Prefix functions, variadic functions, unary/infix shortcuts, full function catalogue, functions-vs-commands. Some catalogue entries lack semantics (e.g. `Power`, `MulDiv`) — AM-13. |
| S08 | `Flow Control.html` (33,444) | `docs/flow-control.html` | 2008-06-05 | **Substantially complete except `switch`.** `if/elif/else`, `goto`/`loc`, `repeat`/`break`/`continue`, conditional gotos. `Switch` heading is literally `**** MORE INFO TO BE WRITTEN ****`; multi-value/action switch are presented as proposals. |
| S09 | `General Syntax.html` (28,627) | `docs/gensyntax.html` | 2009-01-05 | **Complete as written.** Command-invocation model, comments, symbol operators, names, whitespace. Contains a `**** TO DO ****` proposing removal of `{ }` comments in favour of `/* */` — i.e. comment syntax was **unsettled** (AM-02). |
| S10 | `Haxial Compiler Documentation.html` (21,007) | `docs/` (index) | 2008-11-21 | **Index only.** Lists all documentation pages and module pages (present, to-be-added, third-party). Primary evidence for what was *announced but missing*. No language rules of its own. |
| S11 | `Literal Numbers.html` (29,974) | `docs/literal-numbers.html` | 2009-04-01 | **Complete as written.** Decimal/binary/hex, underscores, signs, fractional/scientific, quoted-character numbers, multi-character packing. |
| S12 | `Literal_Quoted Text.html` (65,960) | `docs/literal-text.html` | 2009-02-18 | **Complete as written, longest page.** Double-quoted text, character-by-name/number, concatenation, configured literal text (`~~""`, `~"…"~`, `~---"…"---~`), literal-character and character-name listings. Note: file name uses an underscore (`Literal_Quoted Text.html`) — preserved in IDs. |
| S13 | `MArray.html` (43,027) | `docs/MArray.html` | 2008-06-05 | **Partial.** Contents list (51 command entries; 53 TOC items including Description/Ordinals) but detailed body only for `MNumArray::Create/Append/InsertAtStart/Insert/Set/Get/GetCount`. Rest are TOC-only. Uses `MNumArray` name, whereas TOC/index use `MArray` — AM-07. |
| S14 | `Measurement Units.html` (20,764) | `docs/measurement-units.html` | 2008-10-13 | **Complete as written, but not a language feature.** Binary data units, time, data-speed definitions. No literal suffixes, types, or commands are defined here (grep-verified: no other page uses these units as syntax). |
| S15 | `MText.html` (32,165) | `docs/MText.html` | 2008-06-20 | **Partial.** Contents list (45 command entries; 46 TOC items including Description) but detailed body only for `Create`, `Append`, `AppendChar`, `AppendInt`. Rest TOC-only. Uses `::` qualified names and `RText` types — AM-06, AM-07. |
| S16 | `MURL.html` (21,147) | `docs/MURL.html` | 2008-06-05 | **Contents list only.** 38 command signatures in a TOC (38 TOC items); **no body, description, parameter types, or errors**. Primary evidence is the signature list itself. |
| S17 | `Operator Precedence.html` (19,245) | `docs/oper-prec.html` | 2008-06-05 | **Complete as written.** Left-to-right, no precedence; rationale. Contains an embedded image (`op-pref-form.gif`) whose content is **not recoverable** from the corpus. |
| S18 | `Pointers.html` (43,215) | `docs/pointers.html` | 2009-01-05 | **Complete as written.** Pointer model, `Ptr` types, pointer functions/commands, `Load`/`Store`, endian/alignment wrappers. Uses `Command`/`Parameter`/`Variable` in some examples but lowercase `cmd Test1; prm …; ecmd;` in its final `Load`/`Store` example — mixed generations within one page (AM-05). |
| S19 | `Records.html` (20,700) | `docs/records-tuples.html` | 2008-06-05 | **Substantially complete except instance creation.** `record`/`tuple`, `atr`, `alias`, boxed/unboxed, deferred evaluation. Instance-creation command and dot-access are `***** TO DO *****` (AM-10). |
| S20 | `Reference Subsets.html` (28,886) | `docs/refsubsets.html` | 2008-06-05 | **Self-marked for replacement.** Header: `***** TO DO: REF SUBSETS TO BE CHANGED TO ITERATORS OR A SUBSET/SLICE STORAGE METHOD *****`. Body describes the old KRE subset model in detail, plus unresolved design issues. Treat as **historical, superseded-intent** evidence — AM-04. |
| S21 | `References.html` (16,210) | `docs/references.html` | 2008-06-05 | **Self-marked obsolete.** Header: `OLD INFO TO UPDATE` — "Object references have been removed and replaced with attribute/variable references… (the concept of objects is basically removed)". Body below the banner is the superseded KRE model. Newer model must be taken from S24/S03/S06, not here. |
| S22 | `Table of Content.html` (208,917) | `HCLibDoc/` | 2009-01-05 | **Navigation index only.** Wayback capture of the `HCLibDoc` (standard library reference) table of contents: **588 non-toolbar entries** linking to 588 absent `.htm` detail pages (see §3). Evidence for the *existence and shape* of the KLStdLib class tree, **not** for any member's semantics. |
| S23 | `Translate.html` (16,865) | `docs/translate.html` | 2008-06-05 | **Self-marked unfinished** (`******* TO DO: IMPROVE THIS PAGE *******`). Documents `translate`/`etranslate`/`aso`/`ntranslate`/`ntranslaterev`/`translation` blocks; contains an unresolved syntax alternative for multi-value `aso`. |
| S24 | `Variable_Attribute Types.html` (41,305) | `docs/attrib-types.html` | 2008-06-05 | **Complete as written.** Type-expression functions, storage methods, text formats, `TAny`, `Ptr` summary. The authoritative type-system page; still leaves conversion rules undocumented. |
| S25 | `Variables.html` (36,972) | `docs/variables.html` | 2008-06-05 | **Complete as written.** `var`, `set` shortcuts (`=`, `+=`, `++` …), integer/floating-point tables, silent upgrading, pre-initialisation, naming, booleans. |
| S26 | `examples/ExampleProgram.kl` (7,277) | — (local example, no URL) | — | **Single historical example program** (267 lines). Only `.kl` file in corpus. Demonstrates `MCLI`, `MText`, `MArray`, `MURL`, `MFile`, `SetInitCmd`, number-style constants (`kDecimal`, …) that have **no documentation page** in the corpus. Evidence class: EXAMPLE-SUPPORTED only. |

## 3. S22 — Table of Content: what it actually is

S22 is not a language document. It is the captured navigation tree for
`HCLibDoc` ("View Standard Library Reference", S10). Analysis of its anchors:

- **588 non-toolbar entries**, all linking to absent
  `HCLibDoc/html/<hash>.htm` detail pages (none present in `ref/`).
- **58 top-level entries**: `License`, `KLStdLib Namespace`, **22 classes**
  (`CChain(T)`, `CChainItem(T)`, `CConsole`, `CDoubleChain(T)`, `CError`,
  `CFSListing`, `CGuiAppearance`, `CHierarchy(T)`, `CHierChain(T)`,
  `CHierChainItem(T)`, `CHierNode(T)`, `CList(T)`, `CNumberStyle`,
  `CPrivChain(T)`, `CRaster`, `CSocket`, `CStdConsole`, `CText`,
  `CTextBuilder8`, `CTimer`, `CUrl`, …), **12 structures**, **20
  enumerations**, **2 delegates** (`CSocket.OperationCompletion`,
  `CTimer.Triggered`), plus nested types (e.g. `CRaster.CTextStyle`,
  `CText.TCaseStyle`, `CUrl.TPathItemType`).
- **~456 `… Method` entries, 38 constructors, 36 fields** (counts from
  anchor suffixes; overloads appear as separate entries, e.g. multiple
  `Write Method (inText)`).
- The tree's shape — C-prefixed classes, `(T)` generics, `S`-prefixed
  structures, `T`-prefixed enumerations, `in*`/`out*`/`io*`/`dst*`/`sd*`
  parameter names — is **evidence of a KL standard-library design** (see
  `12`), but no member semantics, signatures beyond parameter names in the
  anchor text, or KL source for these classes exists in the corpus.
  **Do not** treat S22 anchor names as verified KL API: the KL-facing
  module pages (S15, S13, S16) use different names (`MText`, `MArray`,
  `MURL`) from the `C*` classes, and the mapping between them is
  **UNDOCUMENTED** (AM-08).

## 4. Linked but absent (verified against S10's index)

| Linked page | Status in corpus |
|---|---|
| `func-impls.html` — Function Implementations | **Absent.** Function implementations are therefore documented only incidentally (S02's `Function … EndFunction` examples, S07's intrinsic functions). AM-09. |
| `configurations.html` — Configurations | **Absent.** No compiler-configuration, safety-check toggling, or build-option documentation exists in the corpus, despite S05/S18 referring to "safety checks" being disableable. AM-14. |
| Module docs "to be added" (S10): MGUI, MCLI, MSocket, MIndexedArray, MChain, MMessage, MFileSys, MDatabase, MExtFlatten, MEncrypt, MMsgDigest, MTime, MFracFloat, MJournalFile, MBinDataReader, MBinDataMaker (16) | **Absent.** MCLI behaviour appears only in S26 (example-only). `MFile` is **not** in this announced list (the announced module is `MFileSys`); `MFile` appears only in S26. |
| Third-party (S10): MZlib, MPNG, MJPEG, MImageMagick, MRegex | **Absent.** |
| `HCLibDoc` detail pages (588, via S22) | **Absent** — index only. |

## 5. Provenance caveats

1. **Wayback boilerplate is not evidence.** Every HTML file's first ~50
   extracted lines are Wayback toolbar/capture metadata. Findings cite only
   the page body after the `The Haxial Programming Language` heading.
2. **Captures are single snapshots.** Several pages show capture ranges
   spanning 2008–2010 in their toolbars, but only one snapshot per page was
   supplied. Later revisions (if any) are outside the authority of this
   research. Where a page is internally dated "TO DO", that is the state at
   capture.
3. **Two syntax generations coexist** (see AM-05): lowercase short forms
   (`module`/`cmd`/`prm`/`var`/`ecmd`) in S03/S09/S25/S26 vs. capitalised
   long forms (`Module`/`Command`/`Parameter`/`Variable`/`EndCommand`) in
   S02/S18 and `MText`/`MArray` body pages. Both are preserved as-found;
   neither is assumed canonical.
4. **"KRE"** is the name used in S21/S20 for an earlier incarnation of the
   language/system. It is recorded as historical terminology, not
   conflated with KL.
5. All sizes/dates above were taken from the local files themselves
   (`ls`, HTML comments/titles), not from external sources.
