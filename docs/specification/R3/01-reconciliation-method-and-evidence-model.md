# 01 — Reconciliation Method and Evidence Model

## 1. Method

R3 consolidates the admitted corpus (45 primary documents S01–S45; 2 contextual sources CX-01–CX-02) into a single specification. The method, in order:

1. **Primary sources first.** Substantive claims are verified against admitted historical documents (Markdown mirrors, with raw HTML consulted where table structure, punctuation, warnings, variants, or exact quotation matter). R1 research documents are navigation aids, not authority.
2. **Classify before consolidating.** Every statement is classified (`DOCUMENTED`, `EXAMPLE-SUPPORTED`, `INFERRED`, `AMBIGUOUS`, `CONTRADICTORY`, `UNDOCUMENTED`) and, where applicable, given a feature status.
3. **Reconcile only where evidence suffices.** Complementary evidence is merged; gaps are recorded as `UNDOCUMENTED`, not filled by analogy to C, C++, C#, Rust, or any modern language.
4. **Preserve contradictions.** Incompatible statements are recorded in the contradictions register (`18`) with both readings preserved. No variant is preferred by capture date, modernity, ease of implementation, language resemblance, or documentation-tree membership.
5. **One canonical profile, variants preserved.** The specification defines a single candidate canonical profile (§3) so that an implementation can be targeted, while every non-canonical variant remains documented and traceable.

## 2. Source weighting

- **Topical documentation pages** (S03, S07–S09, S25, and the admitted KRE-tree pages S27–S44) carry rule statements.
- **S26 `ExampleProgram.kl`** is the only complete historical KL program. It is `EXAMPLE-SUPPORTED` evidence: it proves syntax and call shapes existed, but absence of a feature from S26 is not evidence the feature did not exist.
- **Module pages** (S15 MText, S13 MArray/MNumArray, S16 MURL) are partial: detailed bodies for a minority of commands, contents lists for the rest. TOC-only commands are `EXAMPLE-SUPPORTED`/`UNDOCUMENTED` for semantics.
- **S22 (HCLibDoc index)** is an index only: it evidences library *design intent* (class/method names), not semantics or binding rules.
- **S10 module catalogue** evidences *announcements* only. A module listed as "to be added" is not a documented feature.
- **CX-01, CX-02** are secondary context only. They never establish KL language behaviour.
- **Search/retrieval logs** (R2) are provenance evidence, not language evidence.

## 3. The generation model

The admitted corpus contains two documentation generations plus a mixed middle:

| Generation | Evidence | Characteristics |
|---|---|---|
| **Compiler tree** (original 26 sources) | S02, S18 (capitalised), S15, S13 (`::` bodies), S06, S19, S23 | Capitalised keywords (`Module`, `Command`), `::` qualification, `RText`/`RNumArray` object model, `=#` assignment form (S09), `T`-prefixed types (`TUInt32`). |
| **KRE tree** (admitted in R2) | S27–S44 | Lowercase keywords (`module`, `cmd`, `prm`, `var`, `set`), dot qualification, `T`-types (`uint`, `uint32`, `TText`, `TArray[...]`), `#=` assignment form (S39), `Create` for records (S37), `MakeRef`/`TargetOf` (S41). |
| **Mixed** | S18 (both generations on one page), S26 (lowercase, but `Ref TFile`, `MText.AppendUInt32`) | — |

The compiler/KRE tree relationship is **historically undetermined**: no admitted evidence establishes which tree is newer, authoritative, or supersedes the other, and no chronology is invented. Capture timestamps are not a chronology of authorship.

**Canonical profile (R3 proposal, for owner ratification in R4).** The specification's canonical profile is the **lowercase KRE generation** — the generation of the only complete historical program (S26) and the most internally coherent admitted tree (S27–S44). Rationale: (a) S26 is executable evidence; (b) S29/S34/S38/S39/S42 form a mutually consistent set; (c) the lowercase generation's constructs (`while`, `Create`, `MakeRef`) are documented in full on admitted pages, not only in TOCs. The capitalised compiler-tree generation is preserved in full as a documented **variant profile**; its constructs are mapped to canonical equivalents where a mapping is evidence-based, and flagged `CONTRADICTORY`/`AMBIGUOUS` where it is not. This choice is a **reconstruction proposal**, not a historical finding; see owner decision OD-R3-01.

## 4. Treatment of contradictions

A contradiction is recorded when two admitted sources state incompatible behaviour for the same construct. Each contradiction entry records: the construct, both readings with sources, the R3 posture (preserved; canonical reading proposed; owner decision required), and the affected ambiguity entries. R3 never resolves a contradiction by capture date, modernity, ease, or resemblance. The 15 recorded contradictions are in `18`.

## 5. What R3 does not decide

- Whether the canonical profile's readings (e.g. `#=` over `=#`, dot over `::`, `TText`/`TArray` over `RText`/`RNumArray`) are correct historically — these are owner decisions (OD-R3-01…03).
- Operator precedence where evidence conflicts (OD-R3-04).
- `switch` admission (OD-R3-05).
- Garbage-collection semantics, overflow defaults, error propagation, entry-point precedence, library linkage, pointer-model details, measurement units, and standard-library scope (OD-R3-06…12).

## 6. Verification

`docs/specification/R3/tools/verify_r3.py` checks: all 21 documents present; every rule ID unique and referenced in `SPECIFICATION-RULES.json`; all 63 ambiguity entries dispositioned (60 with exactly one R3 disposition; AM-01, AM-30 preserved resolved; AM-54 preserved merged); all 45 primary source IDs valid against the catalogue; grammar productions consistent between `03` and `GRAMMAR-PRODUCTIONS.json`; no implementation files, dependencies, or package manifests under `docs/specification/R3/`.
