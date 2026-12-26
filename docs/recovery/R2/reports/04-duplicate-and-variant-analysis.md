# Phase R2 — Duplicate and Variant Analysis

Method: body-text extraction (`../tools/extract_text.py`) from the raw
HTML of each candidate and of the corresponding R1 mirror document;
`difflib` similarity ratio on the extracted line sequences. Results
are summarised here and recorded per candidate in
`../manifests/DUPLICATE-MAP.json`.

## 1. Same-digest pages (not re-fetched)

13 shared basenames have identical CDX digests under
`/products/compiler/` and `/products/kre/` in the preserved
status-200, digest-collapsed indexes: 12 documentation pages
(MArray, MText, MURL, arith-overflow, errors, gensyntax, oper-prec,
refsubsets, translate, and digest entries for attrib-types,
literal-numbers, literal-text) plus the docs index. Shared digest
establishes identical archived payload, not identical Wayback
playback bytes. These are one archived content, already held in R1
where applicable; fetching them again would have added no new
archived payload.

## 2. Exact extracted-body duplicate

| Candidate | R1 source | Evidence |
|---|---|---|
| R2-S017 Variable/Attribute Types (20080605083935) | S24 | Extracted bodies identical (205 lines, ratio 1.000). Raw playback bytes differ, and the CDX digest differs from the R1 capture (digest identifies the archived response body, not the original server response). |

## 3. Minor historical content variants and formatting-only variants

| Candidate | R1 source | Difference |
|---|---|---|
| R2-S018 General Syntax | S09 | **Content difference**: this capture lacks the `**** TO DO ****` proposing removal of `{ }` comments present in R1 S09 (ratio 0.995). Classified MINOR HISTORICAL CONTENT VARIANT, not formatting. |
| R2-S019 Literal Numbers | S11 | **Content difference**: this capture lacks the `crtn` character name in one listing present in R1 S11 (ratio 0.995). Classified MINOR HISTORICAL CONTENT VARIANT, not formatting. |
| R2-S005 ExampleProgram.kl.txt (`id_`) | S26 | CRLF line endings and leading/trailing blank lines only; 267 content lines after normalisation, no content difference. Content equality only — not raw-byte identity. |

## 4. Substantive historical variants

| Candidate | R1 source | Substantive difference |
|---|---|---|
| R2-S010 Command Implementations | S03 | Adds "Options for Command Implementations" (second `Command` parameter: Inline, Unchecked, OverloadName, Export, Import, Stub, Predefined). Ratio 0.952. |
| R2-S011 Expressions | S07 | Reference-function catalogue (EqualRef, EqualTarget, IsNullRef, AnyNullRefs, Deref…) stated in Expressions; pointer-oriented forms of R1 S07 absent. Ratio 0.885. |
| R2-S012 Flow Control | S08 | Adds While/EndWhile (pre- and post-test forms) and Early Return; Switch remains `**** MORE INFO TO BE WRITTEN ****`. Ratio 0.716. |
| R2-S013 Design Philosophy | S05 | Expanded audience list, C/C++ criticism. Ratio 0.779. |
| R2-S014 Records and Tuples | S19 | Much fuller (260 vs 96 extracted lines): boxed/unboxed, definitions vs instances, `Create`, dot access, UnchangingSize/unnullable rules, embedded-type reference restriction. Ratio 0.298. |
| R2-S015 References | S21 | No OLD INFO banner; new reference model + reference-function catalogue (MakeRef, TargetOf, GetTargetSize, EqualNull…). Ratio 0.198. |
| R2-S016 Variables | S25 | Capitalised forms; SetRef/SetPtr shortcut is contradictory in the historical source itself — prose uses `=#`, the following example uses `x #= y;` (recorded as R2A-OBS-01; no canonical form selected). Still no `inc`. Ratio 0.867. |
| R2-S020 Literal/Quoted Text | S12 | This captured representation lacks the Configured Literal Text Sequences section present in the R1 S12 captured representation (+78 lines in R1). Revision order undetermined. Ratio 0.905. |
| R2-S021 Expressions | S07 | Function-catalogue presentation differs. Ratio 0.868. |
| R2-S022 Documentation index | S10 | Module list differs from the R1 S10 captured representation (MFile present; MImage/MWindow/MNetwork to-be-added); this index capture also lacks Configurations, Function Implementations, and Pointers links present in R1 S10. No revision order established. |

## 5. Conclusion

The KRE tree is not a mirror of the compiler tree: it is a parallel,
independently evolving documentation set. 10 of 26 candidates are
substantive variants (7 KRE variants + R2-S020, R2-S021, R2-S022);
1 is an exact extracted-body duplicate (R2-S017); 2 are minor
historical content variants (R2-S018, R2-S019). The two trees must
be kept separate in future research — collapsing them would lose
the very differences that make R2 valuable, and no variant is
preferred over another on the evidence available.
