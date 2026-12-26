# Phase R2 — Duplicate and Variant Analysis

Method: body-text extraction (`../tools/extract_text.py`) from the raw
HTML of each candidate and of the corresponding R1 mirror document;
`difflib` similarity ratio on the extracted line sequences. Results
are summarised here and recorded per candidate in
`../manifests/DUPLICATE-MAP.json`.

## 1. Same-digest pages (not re-fetched)

13 shared basenames have a common CDX digest under
`/products/compiler/` and `/products/kre/` in the preserved
status-200, digest-collapsed indexes (verified directly from
`discovery/cdx-compiler-prefix.json` and `discovery/cdx-kre.json`
by corresponding relative path): 12 documentation pages
(`docs/MArray.html`, `docs/MText.html`, `docs/MURL.html`,
`docs/arith-overflow.html`, `docs/attrib-types.html`,
`docs/errors.html`, `docs/gensyntax.html`,
`docs/literal-numbers.html`, `docs/literal-text.html`,
`docs/oper-prec.html`, `docs/refsubsets.html`,
`docs/translate.html`) plus the docs index (`docs/`, digest
`MACWSGTMOBEUU3NJIGHRMV7UZP53SDCY`). Shared digest establishes
identical archived payload, not identical Wayback playback bytes.
The shared digest is a property of a specific capture in each tree:
for `attrib-types`, `literal-numbers` and `literal-text` it is the
later capture in each tree (digests `ABJTCT…`, `VCXPHJ…`,
`N6BMOG…`), not the R2-S017/R2-S019/R2-S020 candidate captures
(digests `XE325Z…`, `O4NENP…`, `MCHOC5…`); `gensyntax` shares the
early `JX4J6J…` digest. Same basename alone does not imply a shared
digest (e.g. `cmd-impls.html`, `expressions.html`, `variables.html`
have distinct digests in the two trees).

## 2. Exact extracted-body duplicate

| Candidate | R1 source | Evidence |
|---|---|---|
| R2-S017 Variable/Attribute Types (20080605083935) | S24 | Extracted bodies identical (205 lines, ratio 1.000). Raw playback bytes differ, and the CDX digest differs from the R1 capture (digest identifies the archived response body, not the original server response). |

## 3. One-line substantive historical content variants

These are historical content differences, not formatting differences
(R2A-F005). Each is the sole extracted-body difference from its R1
source.

| Candidate | R1 source | Difference |
|---|---|---|
| R2-S018 General Syntax | S09 | This capture lacks the `**** TO DO ****` proposing removal of `{ }` comments present in R1 S09 (ratio 0.995; 99 vs 100 extracted lines). The proposal's status is preserved as proposed, not implemented: this capture does not establish that `{ }` comments were removed, abandoned, or superseded. Classified SUBSTANTIVE HISTORICAL VARIANT (ONE-LINE CONTENT DIFFERENCE). |
| R2-S019 Literal Numbers | S11 | This capture lacks the `crtn` character name in one listing present in R1 S11 (ratio 0.995; 188 vs 188 extracted lines): R1 S11 has `crtn 0x000D Carriage return.` where this capture has only `0x000D Carriage return.` The exact historical spelling `crtn` is preserved. No implemented compiler difference is inferred. Classified SUBSTANTIVE HISTORICAL VARIANT (ONE-LINE CONTENT DIFFERENCE). |
| R2-S005 ExampleProgram.kl.txt (`id_`) | S26 | CRLF line endings and leading/trailing blank lines only; 267 content lines after normalisation, no content difference. Content equality only — not raw-byte identity. |

## 4. Substantive historical variants

| Candidate | R1 source | Substantive difference |
|---|---|---|
| R2-S010 Command Implementations | S03 | Adds "Options for Command Implementations" (second `Command` parameter: Inline, Unchecked, OverloadName, Export, Import, Stub, Predefined). Ratio 0.952. |
| R2-S011 Expressions | S07 | Reference-function catalogue (EqualRef, EqualTarget, IsNullRef, AnyNullRefs, Deref…) stated in Expressions; pointer-oriented forms of R1 S07 absent. Ratio 0.885. |
| R2-S012 Flow Control | S08 | Adds While/EndWhile (pre- and post-test forms) and Early Return; Switch remains `**** MORE INFO TO BE WRITTEN ****`. Ratio 0.716. |
| R2-S013 Design Philosophy | S05 | Audience wording and C/C++ criticism differ; the R1-only "Educational institutions" line is absent in this capture (the KRE capture adds a non-target-audience preamble and extended C/C++ criticism). Ratio 0.779. |
| R2-S014 Records and Tuples | S19 | Much fuller (260 vs 96 extracted lines): boxed/unboxed, definitions vs instances, `Create`, dot access, UnchangingSize/unnullable rules, embedded-type reference restriction. Ratio 0.298. |
| R2-S015 References | S21 | No OLD INFO banner; new reference model + reference-function catalogue (MakeRef, TargetOf, GetTargetSize, EqualNull…). Ratio 0.198. |
| R2-S016 Variables | S25 | Capitalised forms; SetRef/SetPtr shortcut is contradictory in the historical source itself — prose uses `=#`, the following example uses `x #= y;` (recorded as R2A-OBS-01; no canonical form selected). Still no `inc`. Ratio 0.867. |
| R2-S020 Literal/Quoted Text | S12 | This captured representation lacks the Configured Literal Text Sequences section present in the R1 S12 captured representation (+78 lines in R1). Revision order undetermined. Ratio 0.905. |
| R2-S021 Expressions | S07 | See §6 below for the complete description. In brief: pointer-symbol table and pointer-related wording present in R1 S07 are absent here; a reference-function catalogue and a "Defining Your Own Functions" section present here are absent in R1 S07. Ratio 0.868. |
| R2-S022 Documentation index | S10 | See §6 below for the complete description. In brief: module list differs from the R1 S10 captured representation (MFile present; MImage/MWindow/MNetwork to-be-added; MSocket present in R1 S10 and absent here); this index capture also lacks Configurations, Function Implementations, Pointers, Command and Function References, Measurement Units, Criticisms of Other Languages, and Standard Library Reference links present in R1 S10; MURL/MGUI/MCLI/MJPEG/MRegex descriptions differ in wording. No revision order established. |

## 5. Conclusion

The recovered KRE and compiler documentation trees contain
overlapping and substantively divergent historical representations.
Their authorship chronology, development relationship, version
association, and relative authority remain undetermined. The
evidence does not establish separate development histories, separate
executable dialects, a newer or older tree, or a preferred
historical specification. 12 of 26 candidates are substantive
historical content variants (10 multi-difference variants: 7 KRE
variants + R2-S020, R2-S021, R2-S022; plus 2 one-line substantive
content variants, R2-S018 and R2-S019); 1 is an exact extracted-body
duplicate (R2-S017); 1 is a formatting-only variant (R2-S005) and 1
an archive-infrastructure variant (R2-S004). The two trees must be
kept separate in future research — collapsing them would lose the
very differences that make R2 valuable, and no variant is preferred
over another on the evidence available.

## 6. Complete R2-S021 and R2-S022 variant descriptions (R2A-F016)

Descriptions use captured-representation language only: "present in
representation A and absent from representation B". No section is
characterised as historically added or removed, and no authorship
chronology is inferred.

### R2-S021 (Expressions) vs R1 S07

Extracted bodies: R2-S021 250 lines, R1 S07 236 lines, ratio 0.868.

- **Present in both:** the arithmetic, comparison, boolean, bit,
  `If`/`IfNot`, `Null`, `Omit`, `Checked`/`Unchecked`, `IsEmpty`/
  `GetSize`/`GetCount`/`GetMax*`, and extra mathematical function
  tables; the symbol-operator discussion; the "Setting a Variable"
  and "Invert Sign (Negate)" sections (wording differs, see below).
- **Present only in R1 S07:** the pointer-symbol table entries
  `LessPtr <#`, `GreaterPtr >#`, `LessEqualPtr <=#`,
  `GreaterEqualPtr >=#`; pointer-related wording in the `Equal`
  description ("reference or pointer" / "references or pointers");
  the closing sentences "Functions for working with references are
  described in the References section" and "Functions for working
  with pointers are described in the Pointers section".
- **Present only in R2-S021:** the reference-function catalogue in
  the function table — `EqualRef`, `EqualTarget`, `NotEqualRef`,
  `NotEqualTarget`, `IsNullRef`, `NotNullRef`, `AnyNullRefs`,
  `NoNullRefs`, `EqualNull`, `NotEqualNull`, `Deref`, `Deref2` —
  with reference-only wording in the `Equal` description ("reference",
  not "reference or pointer"); the sentence "Some functions can be
  invoked using a symbol instead of their name. Commands are always
  named."; and the "Defining Your Own Functions" section, which
  states it is *undecided* whether writing your own functions to use
  in expressions will be implemented, that commands cannot be used
  within expressions, and that inlining is the easiest (but least
  powerful) option if user functions were supported. This is a
  proposal/status statement, not evidence of an implemented feature.
- **Wording differences in shared material:** R2-S021 uses "Same as"
  where R1 S07 uses "Shortcut for" in the `NotEqual`, `EqualZero`,
  `NotEqualZero` and `NotEmpty` entries; the "Setting a Variable"
  examples use lowercase `set` in R2-S021 and `Set`/`set` (with
  "Set" (or "set")) in R1 S07.

Remaining uncertainty: which captured representation, if either,
matched any shipping compiler, and the authorship order of the two
representations, are undetermined.

### R2-S022 (Documentation index) vs R1 S10

Extracted bodies: R2-S022 47 lines, R1 S10 51 lines, ratio 0.776.

- **Documentation links present in both:** Design Philosophy and
  Advantages, General Syntax, Literal Numbers, Variables, Command
  Implementations, Flow Control, Expressions, Variable/Attribute
  Types, Literal/Quoted Text, Records and Tuples, Operator
  Precedence, References, Reference Subsets, Arithmetic Overflow,
  Error Management, Translate.
- **Links present only in R1 S10:** Function Implementations,
  Command and Function References, Configurations, Pointers,
  Measurement Units, Criticisms of Other Languages, and the
  "View Standard Library Reference" (Table of Content) link.
- **Module documentation present in both (held):** MText, MArray,
  MURL. **Present only in R2-S022 as held:** MFile. **Present only
  in R1 S10 as to-be-added:** MSocket.
- **To-be-added in both:** MIndexedArray, MChain, MGUI, MCLI,
  MMessage, MFileSys, MDatabase, MExtFlatten, MEncrypt, MMsgDigest,
  MTime, MFracFloat, MJournalFile, MBinDataReader, MBinDataMaker.
  **To-be-added only in R2-S022:** MImage, MWindow, MNetwork.
  **Third-party in both:** MZlib, MPNG, MJPEG, MImageMagick, MRegex.
- **Description wording differs** for MURL ("Uniform Resource
  Locator (URL) objects" in R1 S10 vs "URL objects" in R2-S022),
  MGUI, MCLI, MJPEG ("part of MGUI" in R1 S10 vs "part of MGfx" in
  R2-S022) and MRegex ("PCRE or Oniguruma" in R1 S10 vs "PCRE" in
  R2-S022).

No compiler behaviour is inferred from index differences: an index
link's presence or absence in a captured representation does not
establish whether the linked page or feature existed, was
implemented, or was planned.
