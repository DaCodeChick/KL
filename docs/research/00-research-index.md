# 00 — Research Index: Haxial KL, Phase R1

> **Status:** Phase R1 research only. No compiler, lexer, parser, runtime,
> TypeScript scaffold, dependency, or binding architectural decision is made
> by these documents. No final language specification is declared.
> **Authority:** Historical reference corpus only (see §2). No previous
> compiler implementation was inspected. No source outside the designated
> reference directory was used as language evidence.

## 1. Purpose

Reconstruct, from surviving historical documentation alone, what Haxial KL
was documented and demonstrated to be — preserving KL-specific terminology
(*command invocation* vs *command implementation*, *Command Implementation*,
*parameter* directions, *reference subset*, *boxed/unboxed*, *storage
method*, *ErrorResponse*, …) and marking every substantive finding with its
evidence class. This index orients a reader; the topical documents are the
evidence record.

## 2. Reference authority and path discrepancy (resolved)

| Item | Finding |
|---|---|
| Briefed path | `~/Documents/GitHub/KL-old/refs` |
| Path actually present | `~/Documents/GitHub/KL-old/ref` (singular) |
| Evidence class | **DOCUMENTED** (directory listing at research time) — the briefed plural path does not exist; the singular `ref/` contains exactly the historical Haxial HTML documentation and one `.kl` example described in the brief. |
| Handling | The singular `ref/` was treated as the intended designated corpus. **No other source was substituted** — in particular, no other repository's `refs`/`corpus` directory, and nothing under `KL-old/src`, `KL-old/stdlib`, or `KL-old/examples`, was read for language behaviour. Only directory *names* under `KL-old/` were listed to locate `ref/`. |
| Resolution (AM-01) | **RESOLVED by project-owner confirmation, 2026-12-20:** `~/Documents/GitHub/KL-old/ref/` is the correct and authorized historical reference corpus; the original `refs/` path was a typographical error. All existing source-access restrictions remain in effect. This is an owner-authority resolution, not evidence from the corpus itself. |

All 26 files under `KL-old/ref/` (25 HTML, 1 `.kl`) were inventoried and
examined. See `01-source-inventory.md` for per-file provenance (Wayback
capture, original `haxial.com` URL) and completeness.

Source IDs used throughout (stable, alphabetical by file name):

| ID | File | ID | File |
|---|---|---|---|
| S01 | `Arithmetic Overflow.html` | S14 | `Measurement Units.html` |
| S02 | `Command and Function References.html` | S15 | `MText.html` |
| S03 | `Command Implementations.html` | S16 | `MURL.html` |
| S04 | `Criticisms of Other Languages.html` | S17 | `Operator Precedence.html` |
| S05 | `Design Philosophy and Advantages.html` | S18 | `Pointers.html` |
| S06 | `Error Management.html` | S19 | `Records.html` |
| S07 | `Expressions.html` | S20 | `Reference Subsets.html` |
| S08 | `Flow Control.html` | S21 | `References.html` |
| S09 | `General Syntax.html` | S22 | `Table of Content.html` |
| S10 | `Haxial Compiler Documentation.html` | S23 | `Translate.html` |
| S11 | `Literal Numbers.html` | S24 | `Variable_Attribute Types.html` |
| S12 | `Literal_Quoted Text.html` | S25 | `Variables.html` |
| S13 | `MArray.html` | S26 | `examples/ExampleProgram.kl` |

## 3. Evidence classes (used in every topical document)

- **DOCUMENTED** — explicitly established by historical documentation.
- **EXAMPLE-SUPPORTED** — demonstrated by historical example code (S26 or an
  inline example in a doc page), not stated as a general rule.
- **INFERRED** — reasonably derived from available evidence, not explicitly
  established. Never presented as fact.
- **AMBIGUOUS** — multiple interpretations remain possible.
- **UNDOCUMENTED** — insufficient historical evidence exists.
- **CONTRADICTORY** — historical sources disagree, or a page explicitly
  supersedes / marks obsolete its own earlier model.

**Partial evidence (no separate class):** there is no
"PARTIALLY DOCUMENTED" evidence class. Where a source documents part of
a question and leaves the rest open, the sub-claims are labelled
separately at the granular level — DOCUMENTED for the stated part,
UNDOCUMENTED or AMBIGUOUS for the remainder — and the register entry
carries a PARTIALLY RESOLVED *disposition* (an accounting status in
`15`, not an evidence class). See the accounting statement at the head of `15` (preamble, before §A).

Inline `**** TO DO: ****`, `***** TO BE RESOLVED *****`, `**** MORE INFO TO
BE WRITTEN ****`, and `OLD INFO TO UPDATE` markers in the corpus are treated
as primary evidence that the corresponding behaviour was **not settled** at
capture time, and are recorded as such — not silently completed.

## 4. Documents produced

| Doc | Scope |
|---|---|
| `00-research-index.md` | This index; authority, evidence classes, reading guide. |
| `01-source-inventory.md` | Every discovered file: provenance, capture date/URL, size, completeness, language content vs. navigation/boilerplate. |
| `02-language-overview.md` | Philosophy, target audience, central model (everything is a command invocation), portability/performance claims, relationship to other languages. |
| `03-lexical-structure.md` | Names, whitespace, symbol operators, comments, literals (numbers, quoted text, configured text, character names), semicolons, line structure. |
| `04-syntax-and-grammar.md` | Command-invocation form, parameter lists, sections/terminators, type-expression syntax, function-expression syntax; what a grammar can and cannot be reconstructed from. |
| `05-type-system.md` | Primitive types (integer, boolean, floating-point, char), type-expression functions, storage methods, text formats, `TAny`, conversions (mostly undocumented). |
| `06-expressions-and-operators.md` | Prefix functions, infix/ unary shortcuts, left-to-right evaluation, function catalogue, arithmetic/overflow, `Checked`/`Unchecked`, circular operations. |
| `07-declarations-and-scope.md` | `module`/`cmd`/`prm`/`var`/`atr`/`record`/`tuple`/`enum`, naming rules, scope, initialisation, pre-initialisation, silent upgrading, full-path names. |
| `08-commands-and-functions.md` | Command vs function, command implementations, parameters (in/out/in-out, reference parameters), omission, named invocation, command/function references, `Stub`, entry point. |
| `09-control-flow.md` | `if/elif/else/eif`, `goto`/`loc`, `repeat`/`break`/`continue`, conditional gotos, `switch` (largely unwritten), `translate`/`ntranslate`, `ErrorResponse`/`Finally` cross-reference. |
| `10-memory-and-references.md` | Automatic memory management, references vs pointers, reference targets, reference subsets (marked for change), `TAny` checking, records/tuples data representation. |
| `11-error-management.md` | Error objects, `ErrorResponse`/`ContinueError`/`CancelError`, `Finally`, error safety levels, initiating errors, error-type number format, overflow as error. |
| `12-runtime-and-standard-modules.md` | Standard-module catalogue (documented / TOC-only / announced-only), MText, MArray/MNumArray, MURL, MError, MCLI/MFile (example-only), HCLibDoc `KLStdLib` tree (index only), entry point. |
| `13-compiler-behavior.md` | Portable verifiable executable, native conversion, safety checks, deferred evaluation, silent upgrading, compile-time-constant requirements, compiler directives (none found), missing `Configurations`/`Function Implementations` pages. |
| `14-historical-examples.md` | S26 `ExampleProgram.kl` line-by-line analysis; inline examples across the corpus; where examples contradict or extend documentation. |
| `15-ambiguity-register.md` | Consolidated register of ambiguities, contradictions, and gaps (AM-01 …), each with sources and what would resolve it. |
| `16-research-coverage-matrix.md` | Source-by-source coverage: examined? where recorded? completeness and residual gaps. |

## 5. Headline findings (all traceable in topical documents)

1. **KL is command-invocation based.** Excluding comments, *every* source
   line is a command invocation: command name, comma-separated parameters,
   terminating `;`. Definitions (`module`, `cmd`, `var`, `prm`, `record`,
   `tuple`, `enum` …) are themselves commands. **DOCUMENTED** (S09, S03).
2. **Expressions are prefix function calls** (`Add[56, 89]`); infix symbols
   (`56 + 89`) are a shortcut with **no operator precedence — strictly
   left-to-right**, parentheses for grouping. **DOCUMENTED** (S07, S17).
3. **Arithmetic overflow is a checked runtime error by default**, not silent
   truncation; `Checked`/`Unchecked` and a named "circular add" exist, but
   most function-level overflow semantics are undocumented. **DOCUMENTED /
   UNDOCUMENTED** (S01, S07) — see AM-12.
4. **Types are type *expressions*** composed from functions such as
   `Ref`, `RefN`, `Ptr`, `Nullable`, `ReadOnly`, `TArray`, `ConstantSize`,
   `Preallocated`, … rather than a flat type list. **DOCUMENTED** (S24).
5. **References are checked and automatically memory-managed; pointers are
   raw 32/64-bit RAM addresses, always nullable, unchecked, and can crash.**
   The corpus contains two generations of reference model: the newer
   attribute/variable-reference model and an explicitly obsolete
   "object reference / KRE" model (S21, S20). **CONTRADICTORY** — see
   AM-03, AM-04.
6. **Error handling is by unwinding to the nearest `ErrorResponse` section**
   in the invocation chain, not by return codes; `ContinueError` /
   `CancelError` are mandatory terminators. **DOCUMENTED** (S06).
7. **The corpus is incomplete as a specification.** `Function
   Implementations` and `Configurations` pages are linked from the index
   (S10) but absent; `switch` is marked "MORE INFO TO BE WRITTEN" (S08);
   MURL has a contents list only (S16); MText/MArray detail only their first
   few commands (S15, S13); `References` and `Reference Subsets` are
   self-marked as needing update/change (S21, S20). There is **no keyword
   list, no import/include mechanism, no general conversion rules, and no
   record-instance creation command** in the corpus. These are recorded as
   gaps, not filled by inference from other languages.

## 6. How to use these documents

- Start at `01` for provenance, then `02`–`14` topically, `15` for every
  open question, `16` to verify nothing was skipped.
- A finding without an evidence label and source ID is not a finding.
  Where a topical document says "proposed", it is a research recommendation
  for a later phase, not historical fact.
- Do not treat example-only behaviour in S26 (e.g. `MText.AppendUInt32`,
  `kDecimal`, `SetInitCmd`, `MFile.*`) as documented language rules; it is
  **EXAMPLE-SUPPORTED** only, and several example behaviours have no
  corresponding documentation page at all (see `14`, `12`).

## 7. Completion statement (Phase R1)

All 26 reference files were inventoried and examined; findings are recorded
in the topical documents and cross-checked in `16`. Unresolved ambiguities,
contradictions, and gaps are consolidated in `15`. **Phase R1 stops here.**
Specification reconciliation, requirements baselining, architectural
design, and implementation require explicit authorisation and are not
undertaken. No files under the reference directory were modified.
