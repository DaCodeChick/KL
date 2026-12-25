# 16 — Research Coverage Matrix

**Verification rule:** every row must be *Examined* and *Recorded*.
"Recorded in" lists the topical document(s) where the source's findings
are carried; `01` is the inventory record for every row. Residual gaps
are cross-referenced to `15`. This matrix was checked against the
directory listing of `KL-old/ref/` (26 files) — no file is missing and
no file was invented.

## 1. Source-by-source coverage

| ID | Source | Examined? | Completeness of source itself | Recorded in | Residual gaps |
|---|---|---|---|---|---|
| S01 | `Arithmetic Overflow.html` | Yes — full text | Complete as written | `06` §7, `11` §7, `02` §3 | Circular-add syntax; per-function overflow (AM-12, AM-13) |
| S02 | `Command and Function References.html` | Yes — full text | Complete as written | `08` §6, `04` §2, `14` §3 | Capitalised generation (AM-05); compatibility rules (AM-35) |
| S03 | `Command Implementations.html` | Yes — full text | Complete as written | `08` §2–§5, `07` §1–§2, `02` §2, `04` §2 | — (the `@` shortcut TO DO is in S25, AM-27) |
| S04 | `Criticisms of Other Languages.html` | Yes — full text | Polemic; not specification | `02` §4 (rationale only) | None carried as language fact |
| S05 | `Design Philosophy and Advantages.html` | Yes — full text | Complete as written | `02` §1–§5, `10` §1, `13` §1–§2 | Safety-check catalogue, GC algorithm (AM-14, AM-52) |
| S06 | `Error Management.html` | Yes — full text | Complete as written | `11` (all), `07` §7, `09` §7 | `MError` constants (AM-56); `Finally` details (AM-58) |
| S07 | `Expressions.html` | Yes — full text | Complete as written | `06` (all), `04` §5, `08` §1 | Laziness/short-circuit, variadic comparisons (AM-39, AM-40) |
| S08 | `Flow Control.html` | Yes — full text | `Switch` heading unwritten; Multi-Value/Action Switch examples present | `09` (all), `08` §4, `04` §3, `04` §7, `14` §3 | `switch` semantics (AM-50); `goto` into sections (AM-49) |
| S09 | `General Syntax.html` | Yes — full text | Complete as written; comment TO DO | `03` §1–§4, `04` §1, `02` §2 | Comment future (AM-02); keyword list (AM-16) |
| S10 | `Haxial Compiler Documentation.html` | Yes — full text | Index only | `01` §4, `02` §6, `12` §1, `13` §6 | Linked-but-absent pages (AM-09, AM-14) |
| S11 | `Literal Numbers.html` | Yes — full text | Complete as written | `03` §5.1–§5.3, `04` §6 | Fractional literal type (AM-21); grave name (AM-22) |
| S12 | `Literal_Quoted Text.html` | Yes — full text | Complete as written | `03` §5.4, `04` §6, `05` §2.4, `12` §2 (`MText.Set`) | Config reset (AM-23); grave name (AM-22) |
| S13 | `MArray.html` | Yes — full text | Partial: 7 detailed, 51 TOC command entries | `12` §3, `10` §8, `05` §4 | TOC-only commands; `MNumArray` vs `MArray` (AM-07) |
| S14 | `Measurement Units.html` | Yes — full text | Complete; no language syntax | `03` §5.6 (definitions recorded), `01` §2 | None — confirmed not a language feature |
| S15 | `MText.html` | Yes — full text | Partial: 4 detailed in S15 body, 45 TOC command entries (46 TOC items including Description) | `12` §2, `10` §8, `14` §2 | TOC-only commands; object vs variable model (AM-06) |
| S16 | `MURL.html` | Yes — full text | TOC only (38 signatures) | `12` §4, `14` §2.7 | URL grammar/errors (AM-60) |
| S17 | `Operator Precedence.html` | Yes — full text | Complete; 1 image lost | `06` §2.4, `02` §3, `09` §1 | Lost image (AM-62) |
| S18 | `Pointers.html` | Yes — full text | Complete as written | `10` §7, `06` §3/§6, `08` §4 | Pointer enforcement (AM-55); mixed-generation examples (AM-05) |
| S19 | `Records.html` | Yes — full text | Instance creation + dot access TO DO | `10` §2, §4, `07` §1, `05` §5 | Creation command, dot rules (AM-10, incl. merged AM-54) |
| S20 | `Reference Subsets.html` | Yes — full text | Self-marked for replacement | `10` §6, `08` §4 | Superseded; replacement undecided (AM-04) |
| S21 | `References.html` | Yes — full text | Self-marked obsolete | `10` §3, §5 | Obsolete model (AM-03) |
| S22 | `Table of Content.html` | Yes — structured index analysis (588 anchors) | Index only; 588 detail pages absent | `01` §3, `12` §5 | `C*` ↔ `M*` mapping (AM-08) |
| S23 | `Translate.html` | Yes — full text | Self-marked unfinished | `09` §5–§6, `04` §3 | `aso` multi-value syntax (AM-51) |
| S24 | `Variable_Attribute Types.html` | Yes — full text | Complete as written | `05` (all), `10` §3, `04` §5 | Conversions (AM-35); `TAny` checks (AM-33) |
| S25 | `Variables.html` | Yes — full text | Complete as written | `07` §2–§6, `05` §2–§3, `06` §3 | Name-length exact value (AM-18); `TBool` table-vs-prose tension (AM-31) |
| S26 | `examples/ExampleProgram.kl` | Yes — full text, line by line | Single example; admitted bug note | `14` (all), `12` §7, `08` §2, `09` §3 | Entry point, number styles (AM-15, AM-61) |

**Totals:** 26 / 26 discovered files examined; 26 / 26 recorded.
No source was left unexamined; no finding is recorded without a source
ID and evidence label in its topical document.

## 2. Topic coverage (brief objectives → documents)

| Brief objective | Document(s) | Coverage |
|---|---|---|
| Language design philosophy | `02` | Complete from S05; opinion (S04) separated |
| Lexical structure and general syntax | `03`, `04` | Complete as documented; no formal grammar exists |
| Keywords and identifiers | `03` §2, `15` AM-16/17 | Identifiers documented; **no keyword list exists** |
| Comments and literal values | `03` §4–§5 | Complete; comment future ambiguous (AM-02) |
| Modules and declarations | `07`, `04` §2 | Documented forms; import/linking undocumented (AM-15) |
| Variables and attributes | `07`, `05`, `10` §2 | Documented; creation of record instances missing (AM-10) |
| Type system and conversions | `05` | Types documented; **conversions undocumented** (AM-35) |
| Expressions and operator precedence | `06` | Documented; precedence deliberately absent |
| Arithmetic and overflow behaviour | `06` §7, `11` §7 | Overflow-as-error documented; most arithmetic semantics undocumented (AM-13) |
| Commands and functions | `08` | Commands documented; user functions undocumented (AM-09) |
| References and reference subsets | `10` §3, §6 | Two generations recorded; subsets superseded (AM-03, AM-04) |
| Pointers and memory semantics | `10` §1, §7 | Pointers documented; GC algorithm undocumented (AM-52) |
| Records and data representation | `10` §2, `05` §5 | Documented except instance creation (AM-10) |
| Control flow | `09` | Complete except `switch` (AM-50) |
| Error management | `11` | Complete as documented |
| Measurement units | `03` §5.6, `01` §2 | Definitions recorded; no language feature |
| Standard modules and runtime facilities | `12` | 3 pages (2 partial, 1 TOC), rest announced/example-only |
| Compiler-specific directives and behaviour | `13` | No directives documented; output model is intent only |
| Historical example programs | `14` | Sole example analysed; inline examples catalogued |

## 3. Consistency checks performed

1. **Counts re-verified:** 26 files (`find` listing); S22 anchor analysis
   (588 non-toolbar entries, 58 top-level) recomputed by script.
2. **Cross-references checked:** every `AM-xx` cited in topical documents
   exists in `15`; every `Sxx` cited exists in `01`/`00`. Existence was
   grep-verified; section-level pointers were re-verified during R1B
   remediation (see `remediation/03`).
3. **Generations flagged, not merged:** S02 capitalised syntax, S18 mixed
   (capitalised and lowercase on one page),
   S13/S15 `::`/`R*` model, S20/S21 KRE model are recorded as
   contradictory generations in `08`, `10`, `12`, `14`, and `15`
   (AM-03/05/06/07) rather than harmonised.
4. **No implementation artefacts:** no lexer/parser/compiler/runtime
   code, no TypeScript scaffold, no dependency or lockfile change, no
   commit. Reference directory untouched (read-only access only;
   text extraction was written to `/tmp`, outside both repositories).
5. **Evidence discipline:** findings derived from other languages were
   not used; S04's polemic was recorded as rationale only; S26
   behaviour is labelled EXAMPLE-SUPPORTED throughout.

## 4. Residual gaps (summary)

- **Missing primary sources:** Function Implementations, Configurations,
  21 absent module pages (16 announced "to be added" + 5 third-party),
  588 HCLibDoc detail pages, one image (AM-62). Present module pages:
  3 (MText, MArray, MURL; MText/MArray partial, MURL contents-only).
- **Self-marked unfinished in the corpus:** `switch` (S08), `translate`
  (S23), record-instance creation / dot access (S19), reference subsets
  (S20), references (S21), `var` `@` shortcut (S25), MText number-format
  options (S15).
- **Never documented:** keyword list, import mechanism, general
  conversions, function-implementation definition, record creation,
  diagnostic model, GC algorithm, executable format.
- Register accounting (exclusive dispositions): 63 entries (AM-01…AM-63); 2 fully resolved (AM-01 by owner confirmation 2026-12-20; AM-30 by primary evidence), 5 partially resolved, 55 unresolved, 1 merged (AM-54 into AM-10) — 62 distinct questions, 60 with residual openness. See the accounting statement at the head of `15` and `remediation/02`.
