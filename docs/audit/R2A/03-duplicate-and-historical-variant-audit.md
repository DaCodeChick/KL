# 03 — Duplicate and Historical Variant Audit

## 1. ExampleProgram.kl identity (R1 S26, R2-S004, R2-S005)

Verified from raw bytes:

| Artifact | Bytes | Line endings | Physical lines |
|---|---|---|---|
| R1 S26 `KL-old/ref/examples/ExampleProgram.kl` | 7,277 | LF only | 267 |
| R2-S005 `id_` raw | 7,550 | CRLF (270) | 270 |
| R2-S004 playback wrap | 9,100 | LF | 128 (Wayback HTML) |

After CRLF→LF normalisation the only differences between S26 and
S005 are **one leading blank line and two trailing blank lines**;
internal blank lines are identical (267 non-blank content lines in
both). The claim "identical after CRLF and blank-line normalisation"
is therefore **verified**, provided "blank-line" is understood as
leading/trailing only — stripping *all* blank lines would be a
weaker, lossy test, and the audit did not rely on it. This is
**content equality, not byte identity**. R2-S004 is correctly
classified ARCHIVE-INFRASTRUCTURE VARIANT: its body is the same
program inside Wayback HTML. No execution was performed.

## 2. Duplicate and variant recomputation

All 13 comparisons were recomputed with the R2 `extract_text.py`
extraction plus `difflib` (extracted-line sequences). Ratios
reproduce R2's figures exactly:

| Candidate | R1 source | Extracted lines (R2 vs R1) | Ratio | Audit classification |
|---|---|---|---|---|
| R2-S017 | S24 | 205 vs 205, identical | 1.000 | Extracted-body duplicate; **not** raw-byte duplicate (F006) |
| R2-S018 | S09 | 99 vs 100 | 0.995 | **Substantive 1-line variant** (missing `**** TO DO ****` on `{ }` comment removal) — not formatting only (F005) |
| R2-S019 | S11 | 188 vs 188 | 0.995 | **Substantive 1-line variant** (missing `crtn` name) — not formatting only (F005) |
| R2-S020 | S12 | 443 vs 509 | 0.905 | SUBSTANTIVE HISTORICAL VARIANT (lacks Configured Literal Text Sequences; also lacks `crtn`/`sp`/`orepl`/`repl` rows) |
| R2-S021 | S07 | 250 vs 236 | 0.868 | SUBSTANTIVE HISTORICAL VARIANT (reference catalogue present; pointer-symbol table absent; "Defining Your Own Functions" present) |
| R2-S022 | S10 | 47 vs 51 | 0.776 | SUBSTANTIVE HISTORICAL VARIANT (module list differs; also lacks Configurations/FuncImpls/Pointers links present in R1 index — F016) |
| R2-S010 | S03 | 173 vs 159 | 0.952 | SUBSTANTIVE (adds "Options for Command Implementations") |
| R2-S011 | S07 | 241 vs 236 | 0.885 | SUBSTANTIVE (reference-function catalogue in Expressions; pointer forms absent) |
| R2-S012 | S08 | 428 vs 343 | 0.716 | SUBSTANTIVE (While/EndWhile, Early Return; Switch still unwritten) |
| R2-S013 | S05 | 124 vs 84 | 0.779 | SUBSTANTIVE (audience/claims differ; R2's "expanded audience" gloss is imprecise — the R1-only "Educational institutions" line is absent in KRE) |
| R2-S014 | S19 | 260 vs 96 | 0.298 | SUBSTANTIVE (much fuller; Create, dot access, UnchangingSize, embedded-type restriction) |
| R2-S015 | S21 | 58 vs 23 | 0.198 | SUBSTANTIVE (no OLD INFO banner; new reference model) |
| R2-S016 | S25 | 183 vs 170 | 0.867 | SUBSTANTIVE (capitalised forms; `=#`/`#=` shortcut — source internally contradictory, F003) |

**Substantive variant count: 10** (S010–S016 minus none = 7 KRE +
S020, S021, S022) — verified. **Distinct historical documents**
within R2: 24 URL identities (§01). The manifest's
`duplicate_classification` values are correct for 24 of 26
candidates; S018/S019 need reclassification from FORMATTING VARIANT
to a one-line substantive variant, and S017's "EXACT DUPLICATE"
must always be read as extracted-body equality (R2 defines it so in
`01` §6, but the manifest/DUPLICATE-MAP field alone does not say
that).

**Same-digest pages (not fetched):** preserved CDX shows **13**
shared basenames between the trees (12 documentation pages +
the docs index), including `gensyntax.html` (digest `JX4J6J…`) and
the index (`MACWSG…`). R2's lists in `04` §1 / DUPLICATE-MAP omit
both and state 11. The undercount does not change any substantive
conclusion (no candidate was missed), but the inventory should be
corrected (F015, INFORMATIONAL).

## 3. KRE versus compiler documentation: comparison matrix

CDX digests are from the preserved, digest-collapsed, status-200
indexes. "Shared digest" = identical archived payload under both
trees. No chronology or authority is inferred from capture dates.

| Page | R1 src | R2 candidate(s) | Compiler-tree captures (digests) | KRE-tree captures (digests) | Substantive difference? | AM |
|---|---|---|---|---|---|---|
| Configurations | — (absent) | R2-S001 | **none in preserved CDX** (unfiltered external check: empty) | 1 capture `JERIJ4…` (2008-09-07) | KRE-only located page | AM-14, AM-15 |
| Function Implementations | — (absent) | R2-S002 | **none in preserved CDX** | 1 capture `TQSNQO…` (2008-11-21) | KRE-only located page | AM-09, AM-48 |
| Command Implementations | S03 | R2-S010 (KRE) | 1 digest `QLYYC7…` | 1 digest `N5BCQW…` | Yes — Options section only in KRE | AM-47, AM-12 |
| Expressions | S07 | R2-S021 (early), R2-S011 (KRE) | 2 digests `KYGISG…`, `SUOS5F…` | 1 digest `3JFABC…` | Yes — reference catalogue / pointer forms / section placement | AM-33, AM-38 |
| Flow Control | S08 | R2-S012 (KRE) | 1 digest `26GKBG…` | 1 digest `I57B76…` | Yes — While/EndWhile, Early Return | AM-50, AM-48, AM-63 |
| Design Philosophy | S05 | R2-S013 (KRE) | 2 digests | 1 digest `FS2XGT…` | Yes — audience/claims wording | — |
| Records and Tuples | S19 | R2-S014 (KRE) | 1 digest `2EFSTU…` | 1 digest `FZBEI6…` | Yes — much fuller | AM-10, AM-46, AM-52 |
| References | S21 | R2-S015 (KRE) | 1 digest `75W7LC…` | 1 digest `GMEYQO…` | Yes — no OLD INFO banner; new model | AM-03, AM-06, AM-33 |
| Variables | S25 | R2-S016 (KRE) | 1 digest `JEBSDO…` | 1 digest `HY5OLA…` | Yes — capitalised forms, `=#`/`#=` | AM-63, AM-24, AM-19 |
| Variable/Attribute Types | S24 | R2-S017 | 2 digests (`XE325Z…` early, `ABJTCT…` 2009) | 1 digest `ABJTCT…` (shared) | No (early capture body-identical to R1) | — |
| General Syntax | S09 | R2-S018 | 2 digests (`JX4J6J…` early, shared with KRE; `UMPSZO…`) | 1 digest `JX4J6J…` (shared) | One-line (TO DO) | AM-02 (omitted by R2) |
| Literal Numbers | S11 | R2-S019 | 2 digests (`O4NENP…` early, `VCXPHJ…` 2009) | 1 digest `VCXPHJ…` (shared) | One-line (`crtn`) | — |
| Literal/Quoted Text | S12 | R2-S020 (early) | 2 digests (`MCHOC5…` early, `N6BMOG…` 2009) | 1 digest `N6BMOG…` (shared) | Yes — Configured section in later capture only | AM-23 |
| Docs index | S10 | R2-S022 (early) | 4 digests | 4 digests (1 shared `MACWSG…`) | Yes — module list and page links differ | — |
| MArray / MText / MURL | S13/S15/S16 | — (not fetched) | shared digests | shared digests | No distinct content located | — |
| arith-overflow, errors, oper-prec, refsubsets, translate | S01/S06/S17/S20/S23 | — (not fetched) | shared digests | shared digests | No distinct content located | — |
| MFile | — (absent) | R2-S003 | 1 capture `5VW4BW…` (2008-06-05) | none located | Compiler-only located page (contents only) | — |
| cmd-refs, measurement-units, other-langs, pointers | S02/S14/S04/S18 | — | compiler only in preserved CDX | none located | — | — |

**Assessment:** the evidence supports **parallel documentation
variants**, not two proven executable dialects. The 7 KRE variants
are correctly classified as substantive, but nothing in the
recovered evidence establishes which tree (if either) matched the
shipping compiler, a version order, or that KRE-only features
(While, command options, Configurations, Function
Implementations) were implemented. The seven substantive KRE
variants are correctly classified as *variants*; any stronger
claim (newer, authoritative, implemented) is unsupported.

## 4. Historical chronology assessment

Verified: the 2008-06-05 literal-text capture lacks the Configured
Literal Text Sequences section present in the 2009-02-18 R1
capture (and in the 2008-11-21 KRE capture, same digest as R1).
Neither page body contains a revision, authorship, or version
date. A capture date establishes only when the representation was
archived. Therefore:

- "The Configured Literal Text Sequences section was added later"
  (`06` AM-23) and "earlier capture lacks …" / "R1 S10's later
  index" (`build_manifests.py`) are **unsupported chronology**
  claims (F001). The supported statement is: *a shorter captured
  representation (2008-06-05) and a fuller captured representation
  (2009-02-18) exist.*
- Similarly, "supersedes" for the KRE References model
  (`05` §4, `06` AM-06) asserts an order the evidence does not
  establish; the supported statement is that the KRE capture
  presents a different model without the OLD INFO banner.
- R2's own `01` §6 and `03` §4 correctly state that capture date
  alone is never treated as authorship chronology — `06` contradicts
  that discipline. All "earlier/later/newer/added/removed/
  supersedes" uses were searched; the material instances are the
  three above (plus `09`'s "an early capture can lack later
  material", which repeats the same inference).

## 5. Derived representation fidelity

`convert_ref.py --verify` passes for both mirrors (26 and 24
sources). Key passages were spot-checked against raw HTML:
`MORE INFO TO BE WRITTEN` and `default;` preserved in R2-S012;
`Create`/`UnchangingSize` preserved in R2-S014; `=#` (prose) and
`#=` (example) both preserved in R2-S016; EqualTarget/Deref tables
preserved in R2-S011. Complex tables are preserved as embedded
HTML with warnings recorded, not flattened. No identifier-boundary
concatenation or lost punctuation was found in the sampled
passages. Defects found are in **derived frontmatter provenance
only**: R2-S025's `original_url`/capture are extracted from a body
link (wrong — F013) and R2-S024's frontmatter correctly records
the embedded `20071216052145` while the manifest records the
requested timestamp (F011). The audit did not regenerate or repair
any derived representation.
