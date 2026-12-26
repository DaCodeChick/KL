# Phase R2B.1 — Residual Evidence and Provenance Corrections

## 1. Capture inventory reconciliation (F011 completion)

### Defect

R2B corrected `SOURCE-MANIFEST.json` and the catalogue for
R2-S003 and R2-S024 but did not modify
`manifests/CAPTURE-INVENTORY.json`. `build_manifests.py` assigned
a candidate to a CDX capture by original URL alone
(`cand_by_url`), so every capture of a URL received the same
candidate:

- `ExampleProgram.kl.txt` (20080604082514): assigned to R2-S005,
  overwriting R2-S004.
- `compiler/download/`: both captures assigned to R2-S007,
  overwriting R2-S006.
- `products/kre/`: all four captures assigned to R2-S024, although
  the preserved artifact is only the embedded capture
  `20071216052145`.
- 49 captures were assigned (including 15 for R2-S026); only one
  capture per candidate is the preserved artifact.

### Correction

Candidate association now requires **both** the original
historical URL and the embedded (effective) capture timestamp to
match. `candidate_ids` lists all matches; `candidate_id` retains
the first match for compatibility. Applied by
`tools/fix_capture_inventory.py` (fixture-tested with
`--self-test`) and fixed in `build_manifests.py`.

### Result (verified)

| Candidate | Requested capture timestamp | Embedded / CDX capture timestamp | CDX digest of preserved capture |
|---|---|---|---|
| R2-S003 (MFile) | 20080605011122 | **20080605011111** | `5VW4BWMMIB3B7USJWGLEVG2GJKRQ4ZSO` |
| R2-S024 (KRE landing) | 20071115181625 | **20071216052145** | `EDFGOEJ6QFCUKDXQOKWUGBTPMCJEAY25` |

After correction: 24 assigned captures — exactly one per Wayback
candidate R2-S001…R2-S024, except the ExampleProgram capture
`20080604082514` which is shared by R2-S004 (playback wrap) and
R2-S005 (`id_` raw). R2-S025 (live third-party retrospective) has
no Wayback capture and is correctly unassigned. The requested
timestamps `20080605011122` (as a capture) and `20071115181625`
are not assigned as captures. The fetcher logs no final response
URL, so none was invented; `retrieval_url` remains the requested
Wayback URL, raw filenames and hashes are unchanged.

## 2. Historical variant description corrections (F016)

Descriptions use captured-representation language only
("present in representation A and absent from representation B").
No section is characterised as added or removed, and no authorship
chronology is inferred. Full text is in report `04` §6; manifests
and `build_manifests.py` carry the same descriptions.

### R2-S021 (Expressions) vs R1 S07 — 250 vs 236 extracted lines, ratio 0.868

- **Present in both:** arithmetic, comparison, boolean, bit,
  `If`/`IfNot`, `Null`, `Omit`, `Checked`/`Unchecked`,
  `IsEmpty`/`GetSize`/`GetCount`/`GetMax*`, extra mathematical
  functions, symbol-operator discussion, "Setting a Variable" and
  "Invert Sign (Negate)" (wording differs).
- **Present only in R1 S07:** pointer-symbol table entries
  `LessPtr <#`, `GreaterPtr >#`, `LessEqualPtr <=#`,
  `GreaterEqualPtr >=#`; pointer-related `Equal` wording
  ("reference or pointer"); closing References/Pointers sentences.
- **Present only in R2-S021:** reference-function catalogue
  (`EqualRef`, `EqualTarget`, `NotEqualRef`, `NotEqualTarget`,
  `IsNullRef`, `NotNullRef`, `AnyNullRefs`, `NoNullRefs`,
  `EqualNull`, `NotEqualNull`, `Deref`, `Deref2`); "Some functions
  can be invoked using a symbol instead of their name."; and the
  "Defining Your Own Functions" section, which states it is
  *undecided* whether user functions would be implemented.
- **Wording:** R2-S021 uses "Same as" where R1 S07 uses "Shortcut
  for" (`NotEqual`, `EqualZero`, `NotEqualZero`, `NotEmpty`);
  setting examples use lowercase `set` vs `Set`/`set`.

### R2-S022 (Documentation index) vs R1 S10 — 47 vs 51 extracted lines, ratio 0.776

- **Links present only in R1 S10:** Function Implementations,
  Command and Function References, Configurations, Pointers,
  Measurement Units, Criticisms of Other Languages, Standard
  Library Reference (Table of Content).
- **Modules:** MFile held only in R2-S022; MSocket to-be-added
  only in R1 S10; MImage/MWindow/MNetwork to-be-added only in
  R2-S022. MText, MArray, MURL held in both; 15 to-be-added and
  5 third-party names are common to both.
- **Description wording differs** for MURL, MGUI, MCLI, MJPEG
  ("part of MGUI" vs "part of MGfx") and MRegex ("PCRE or
  Oniguruma" vs "PCRE").

No compiler behaviour is inferred from index differences.

## 3. S018/S019 classification reconciliation (F005 completion)

R2B classified both as "MINOR HISTORICAL CONTENT VARIANT". The
audit identifies the differences as historical content
differences, not formatting differences, and recommends
reclassification as **one-line substantive variants**. Corrected
classification in all manifests, reports and `build_manifests.py`:

`SUBSTANTIVE HISTORICAL VARIANT (ONE-LINE CONTENT DIFFERENCE)`

- **R2-S018:** sole difference is the missing `**** TO DO ****`
  proposing removal of `{ }` comments (99 vs 100 lines). The
  proposal status is preserved: this capture does not establish
  that `{ }` comments were removed, abandoned, or superseded, and
  no implemented compiler behaviour is inferred.
- **R2-S019:** sole difference is the missing `crtn` character
  name (188 vs 188 lines): R1 S11 has `crtn 0x000D Carriage
  return.`, this capture has only `0x000D Carriage return.`
  Exact historical spelling `crtn` preserved; no implemented
  compiler difference inferred.

### Accounting

| Category | Count | Candidates |
|---|---|---|
| Substantive historical content variants (multi-difference) | 10 | R2-S010–S016 (7 KRE) + R2-S020, R2-S021, R2-S022 |
| One-line substantive historical content variants | 2 | R2-S018, R2-S019 |
| **Substantive content variants (total)** | **12** | |
| Exact extracted-body duplicate | 1 | R2-S017 |
| Archive-infrastructure variant | 1 | R2-S004 |
| Formatting-only variant | 1 | R2-S005 |
| Distinct historical documents | 11 | R2-S001–S003, S006–S009, S023–S026 (incl. S025 secondary) |

The count of 10 is retained only as the multi-difference subtotal;
the aggregate substantive content-variant count is 12.

## 4. Shared-digest inventory verification (F015)

Verified independently from the preserved CDX discovery records
(`cdx-compiler-prefix.json`, `cdx-kre.json`), matching relative
paths under `/products/compiler/` and `/products/kre/` and
intersecting CDX digests. The complete set of shared basenames
is **13** (12 documentation pages + docs index):

`docs/`, `docs/MArray.html`, `docs/MText.html`, `docs/MURL.html`,
`docs/arith-overflow.html`, `docs/attrib-types.html`,
`docs/errors.html`, `docs/gensyntax.html`,
`docs/literal-numbers.html`, `docs/literal-text.html`,
`docs/oper-prec.html`, `docs/refsubsets.html`, `docs/translate.html`.

The corrected R2B list was therefore **correct in set**; the
residual defect was only the missing qualification. In
particular:

- `attrib-types` **belongs** — via the later capture digest
  `ABJTCT…` (compiler 2009-07-19 / KRE 2008-11-21), not the
  R2-S017 candidate capture (`XE325Z…`).
- `literal-numbers` **belongs** — via `VCXPHJ…` (compiler
  2009-04-01 / KRE 2008-11-21), not R2-S019 (`O4NENP…`).
- `literal-text` **belongs** — via `N6BMOG…` (compiler
  2009-02-18 / KRE 2008-11-21), not R2-S020 (`MCHOC5…`).
- `gensyntax` **belongs** — via the early `JX4J6J…` digest,
  shared by both trees.

Same basename alone does not imply a shared digest
(`cmd-impls.html`, `expressions.html`, `flow-control.html`,
`variables.html`, `records-tuples.html`, `references.html`,
`philos-and-adv.html` have distinct digests in the two trees).
Shared digest establishes identical archived payload, not
identical playback bytes. The qualification was added to report
`04` §1, `DUPLICATE-MAP.json` and `build_manifests.py`.

## 5. Playback reproducibility qualification (F012)

Four distinct facts, now stated separately in reports `03` and
`08`:

1. **Integrity of preserved downloaded artifacts:** raw SHA-256
   values verify the specific 2026-12-25 playback responses
   stored (26/26 in `RAW-SHA256.txt`).
2. **Reproducibility of future playback responses:** not
   guaranteed — R2A re-downloaded R2-S001 and received different
   bytes and hash.
3. **CDX digest identity:** CDX digests matched the preserved
   discovery indexes and are the stable cross-check; CDX digest
   is an archive payload digest, not a SHA-256 of the playback
   response, and CDX `length` is not the raw playback byte size.
4. **Extracted historical content equivalence:** R2-S017's
   extracted body is identical to R1 S24 (205 lines, ratio 1.000)
   and R2-S005 is content-equal to R1 S26 after CRLF /
   leading-trailing blank-line normalisation — content equality,
   not raw-byte identity, and not an F012 disposition.

## 6. Unsupported historical development claim corrections

Replaced in report `04` §5 and report `09` §2:

> The recovered KRE and compiler documentation trees contain
> overlapping and substantively divergent historical
> representations. Their authorship chronology, development
> relationship, version association, and relative authority
> remain undetermined.

No claim is made of independent development, separate executable
dialects, a newer or older tree, a preferred historical
specification, or a particular implementation history. Chronology
is stated only where primary evidence supports it (none of the
variant pairs establish authorship order).

## 7. Derived metadata and integrity preservation

No derived Markdown file was modified in R2B.1. Verified:

- R2B's front-matter corrections remain intact: R2-S025 carries
  the live third-party `original_url`, empty Wayback fields and
  `retrieval_source`/`provenance_correction` lines; all 24 derived
  files carry the R2-specific provenance note.
- Requested and embedded capture timestamps remain
  distinguishable (derived front matter for R2-S003/R2-S024
  records the embedded capture; `SOURCE-MANIFEST.json` records
  both).
- `DERIVED-SHA256.txt` (54/54) and the R2 mirror `--verify`
  (24 sources) pass unchanged; historical document bodies were
  not touched.
- R2-S025 remains classified SECONDARY — RETROSPECTIVE,
  contextual only.

## 8. Remaining historical uncertainties (preserved)

1. KRE vs compiler documentation divergence (which tree, if
   either, matched the shipping compiler is undetermined).
2. Configurations and Function Implementations recovery scope
   (located only under `/kre/`; whether the compiler tree ever
   had them remains unknown).
3. Historical implementation status of While/EndWhile
   (documented in R2-S012 only).
4. Historical implementation status of Command options
   (documented in R2-S010 only).

These are preserved as open uncertainties in report `06` §5
together with R2A-OBS-01, R2A-OBS-02 and R2A-OBS-03 (see `03`
§4). No uncertainty was formally resolved and no permanent AM
identifier was assigned.
