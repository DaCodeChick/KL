# 03 — Provenance, Duplicate and Variant Closure Audit

## 1. Corrected capture associations — PASS (Verified)

`SOURCE-MANIFEST.json` records `capture_timestamp` as the embedded
capture for every candidate, with `requested_capture_timestamp` and
`embedded_capture_timestamp` additionally recorded where they differ.
`CAPTURE-INVENTORY.json` (2,357 distinct-digest captures from the
three main CDX indexes) assigns `candidate_ids` only when original
URL **and** embedded timestamp both match: 24 assigned captures —
one per Wayback candidate R2-S001…R2-S024, except the shared
ExampleProgram capture `20080604082514` (R2-S004 playback wrap and
R2-S005 `id_` raw). R2-S025 (live third-party retrospective) is
correctly unassigned. No final response URL was invented: the
fetcher logs none, and none is recorded. No digest was assigned
without CDX support.

## 2. R2-S003 and R2-S024 — PASS (Verified)

| Candidate | Requested | Embedded (raw Wayback chrome + CDX) | CDX digest |
|---|---|---|---|
| R2-S003 (MFile) | `20080605011122` | `20080605011111` | `5VW4BWMMIB3B7USJWGLEVG2GJKRQ4ZSO` |
| R2-S024 (KRE landing) | `20071115181625` | `20071216052145` | `EDFGOEJ6QFCUKDXQOKWUGBTPMCJEAY25` |

Both embedded timestamps occur in the raw files' `__wm.wombat(...)`
playback header and throughout the Wayback toolbar; both appear as
assigned captures in `CAPTURE-INVENTORY.json`; raw filenames retain
the legacy requested timestamps, as documented. Derived front matter
records the embedded capture. Previous conditional admission
requirements for S003/S024 (R2A-F011) are satisfied.

## 3. Shared capture and non-Wayback treatment — PASS

R2-S004 and R2-S005 are two representations of the same CDX capture
(`20080604082514`, digest `7YFUNKIG…`): S004 is the Wayback playback
wrap (archive-infrastructure variant), S005 the `id_` raw text.
R2-S025 is correctly treated as a non-Wayback secondary candidate:
no Wayback capture, live third-party URL, MODERATE confidence,
contextual only.

## 4. Duplicate classification — PASS (Verified)

Distinctions verified independently:

- **Exact raw-byte identity:** none among R2 candidates.
- **Exact extracted-body identity:** R2-S017 only — extracted body
  identical to R1 S24 (205 lines, ratio 1.000, reproduced with
  `extract_text.py` + `difflib`); raw playback bytes differ and the
  CDX digest (`XE325Z…`) differs from the R1 capture's. Correctly
  classified `EXACT-EXTRACTED-BODY DUPLICATE`, not raw-byte duplicate.
- **Archive-infrastructure difference:** R2-S004 (playback wrap of
  the ExampleProgram text).
- **Formatting difference:** R2-S005 vs R1 S26 — content-equal after
  CRLF normalisation and leading/trailing blank-line stripping
  (267 content lines, 0 content differences; reproduced). This is
  content equality, not raw-byte identity (raw sizes differ:
  S26 7,277 bytes in the R1 listing vs S005 7,550 bytes).
- **Substantive historical content differences:** 12 (see §5).
- **CDX digest identity:** 13 shared basenames (§6) — a property of
  specific captures, not of basenames in general.

## 5. Twelve substantive historical content variants — PASS

| Candidate | R1 source | Independent verification |
|---|---|---|
| R2-S010 | S03 | "Options for Command Implementations" section present in raw S010 (Inline, Unchecked, OverloadName, Export, Import, Stub, Predefined); absent in S03. |
| R2-S011 | S07 | Reference-function catalogue in Expressions itself; pointer-oriented forms absent. |
| R2-S012 | S08 | While/EndWhile (pre-/post-test) and Early Return present; Switch still `**** MORE INFO TO BE WRITTEN ****`. |
| R2-S013 | S05 | Audience wording and C/C++ criticism differ; R1-only "Educational institutions" line absent. |
| R2-S014 | S19 | Much fuller (Create, dot access, unnullable/UnchangingSize rules, embedded-type reference restriction). |
| R2-S015 | S21 | No OLD INFO banner; new reference model + catalogue. |
| R2-S016 | S25 | Capitalised forms; `=#`/`#=` contradiction internal to the source. |
| R2-S018 | S09 | One-line: lacks exactly the `**** TO DO ****` proposing removal of `{ }` comments (99 vs 100 lines). |
| R2-S019 | S11 | One-line: lacks `crtn` character name for 0x000D (188/188 lines). |
| R2-S020 | S12 | Lacks the Configured Literal Text Sequences section present in R1 S12 (443 vs 509 extracted lines); revision order undetermined. |
| R2-S021 | S07 | Pointer-symbol table (`LessPtr <#` etc.) and pointer-related `Equal` wording present only in S07; reference catalogue and "Defining Your Own Functions" (undecided) present only in S021; "Same as" vs "Shortcut for"; lowercase `set`. (250 vs 236, ratio 0.868.) |
| R2-S022 | S10 | Links present only in S10: Function Implementations, Command and Function References, Configurations, Pointers, Measurement Units, Criticisms of Other Languages, Standard Library Reference; MFile held only in S022; MSocket to-be-added only in S10; MImage/MWindow/MNetwork to-be-added only in S022; MURL/MGUI/MCLI/MJPEG/MRegex wording differs. (47 vs 51, ratio 0.776.) |

All material historical differences identified by R2A are
represented. No variant is preferred, canonicalised, or assigned
an authorship order.

## 6. Thirteen shared CDX digest relationships — PASS (Verified)

Recomputed from preserved `cdx-compiler-prefix.json` and
`cdx-kre.json` only, matching relative paths under
`/products/compiler/` and `/products/kre/` and intersecting
digests: `docs/`, `docs/MArray.html`, `docs/MText.html`,
`docs/MURL.html`, `docs/arith-overflow.html`, `docs/attrib-types.html`,
`docs/errors.html`, `docs/gensyntax.html`, `docs/literal-numbers.html`,
`docs/literal-text.html`, `docs/oper-prec.html`, `docs/refsubsets.html`,
`docs/translate.html` — 13 (12 pages + docs index). Specific-capture
qualification verified: for `attrib-types`, `literal-numbers`, and
`literal-text` the shared digest belongs to a later capture in each
tree (`ABJT…`, `VCX…`, `N6B…`), not to the R2-S017/S019/S020
candidate captures; `gensyntax` shares the early `JX4J…` digest.
Same-basename documents without a shared digest
(`cmd-impls`, `expressions`, `flow-control`, `philos-and-adv`,
`records-tuples`, `references`, `variables`) correctly show that
basename equality does not imply content identity.

## 7. Playback reproducibility — PASS (Verified)

Reports `03` §3 and `08` §6 now state the four facts separately:
(1) stored SHA-256 values verify the specific 2026-12-25 playback
responses; (2) future playback responses are not guaranteed
byte-identical (R2A re-downloaded R2-S001 and received different
bytes/hash — preserved audit evidence, sufficient; no new download
performed); (3) CDX digests are the stable cross-check and are
archive payload digests, not playback-response SHA-256 values;
(4) extracted-body equality (S017) and normalised content equality
(S005) are content claims, not byte identity. A matching archive
digest is correctly not presented as a guarantee of identical
current playback bytes.

## 8. Historical chronology restrictions — PASS

No report treats capture order as authorship/publication order,
or KRE/compiler divergence as proof of independent development,
separate executable dialects, a newer/older authoritative
specification, or a particular implemented compiler version.
Report `04` §5 and `09` §2 state authorship chronology, development
relationship, version association, and relative authority as
undetermined. R2A-OBS-02 (feature-to-representation assignment by
capture order) is preserved as an open observation.

## 9. Remaining provenance uncertainty

Provenance confidence is HIGH for all 25 primary candidates and
MODERATE for R2-S025 — independently sustained: primary candidates
are status-200 CDX-listed captures with consistent site chrome and
cross-references; S025 is a live third-party retrospective whose
cessation date is corroborated by primary R2-S026. Residual limits
are inherent: hash integrity ≠ historical authenticity; CDX
digests identify archived response bodies, not original server
responses; capture timestamps are not authorship dates.
