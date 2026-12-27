# 04 — Historical Claim and Ambiguity Closure Audit

## 1. Historical regression verification — PASS (Verified)

- **Configuration syntax:** `Info InitCommand` documented in raw
  R2-S001 (heading and examples); `SetInitCmd` remains a distinct
  top-level command in R1 S26 / R2-S005. No indiscriminate
  replacement (see `01` §9).
- **Assignment shortcut contradiction:** raw R2-S016 prose uses
  `"=#"`; the immediately following example uses `x #= y;`. Both
  forms preserved in reports 04/05/06 and DUPLICATE-MAP; neither
  is canonical (R2A-OBS-01).
- **Function return semantics:** Command-only implicit return
  (R2-S012); Function Implementations require `Return` at least
  once with a compiler error otherwise (R2-S002); no invented
  default return semantics.
- **Chronology:** see `03` §8. No capture-order authorship claims.
- **Implementation status:** Switch variants, While/EndWhile,
  Command options, reference functionality, record/tuple creation,
  and Function Implementation proposals remain qualified as
  documented/proposed/unfinished; no implemented behaviour is
  inferred from documentation alone. The R2-S021 "Defining Your
  Own Functions" section is itself marked *undecided* in the
  historical source.

## 2. R2 ambiguity-impact audit — totals verified; one evidence cell defective

**Register counts (independently parsed):** 63 entries
(AM-01…AM-63); fully resolved 2 (AM-01, AM-30); partially resolved
5 (AM-19, AM-24, AM-31, AM-36, AM-41); exclusively unresolved 55;
merged 1 (AM-54 into AM-10); 62 distinct questions; 60 with
residual openness. No accepted disposition was changed by R2/R2B/
R2B.1/R2C (register file unchanged since R1 baseline).

**Matrix:** report `06` §2 contains exactly 60 unique primary rows
= the 60 open questions (register minus AM-01, AM-30, AM-54).
Disposition tokens in every row match the register. Independently
recomputed exclusive totals:

| Classification | Recomputed |
|---|---:|
| POTENTIALLY RESOLVING | 0 |
| PARTIALLY CLARIFYING | 12 |
| CORROBORATING | 3 |
| CONTRADICTORY | 0 |
| CONTEXTUAL ONLY | 5 |
| NO NEW EVIDENCE | 40 |
| NOT INVESTIGATED | 0 |
| **Total** | **60** |

Spot verification of targeted rows (AM-02, AM-03, AM-05, AM-06,
AM-09, AM-10, AM-12, AM-14, AM-15, AM-17, AM-24, AM-33, AM-46,
AM-48, AM-63, AM-40) confirms accurate questions, dispositions,
candidate evidence, and residual-uncertainty statements. AM-24 and
AM-50 question cells are paraphrased/residual-focused rather than
verbatim, but remain recognisably the accepted questions — not a
defect.

**Defect (R2D-F003, MINOR):** the AM-31 row cites R2-S017 as
"an exact extracted-body duplicate of S24 (205 lines, ratio 1.000),
reproducing the same `TBool` table/prose statements". Independently
verified: neither R2-S017 nor R1 S24 (Variable/Attribute Types)
contains any `TBool` occurrence; the `TBool` size-1 table and
"not precisely defined" prose are in R1 S25 (Variables) and are
reproduced verbatim in R2-S016. The cited candidate therefore
cannot support the row's evidence statement, and the relevant
candidate (R2-S016) is not cited. The primary classification
NO NEW EVIDENCE remains appropriate on a residual-question reading
(the reproduction resolves no effective-size question), and the
12/3/5/40 totals do not change if only the citation is corrected.
Related imprecision, not a separate defect: AM-36's evidence cell
says "None" although R2-S016 reproduces the silent-upgrading
passage; the residual (non-upgrade checking width) is nonetheless
unaddressed, so its classification also stands. Whether a
distinct-digest reproduction of an already-known statement should
be CORROBORATING rather than NO NEW EVIDENCE is recorded as
R2D-OBS-01; the matrix applies the residual-question reading
consistently enough that no total change is forced.

## 3. R2C ambiguity-impact audit — PASS (Verified)

`reports/08` and `derived/inventories/ambiguity-matrix.json` both
account for exactly 60 distinct open questions (register minus
AM-01, AM-30, AM-54, separately accounted in both). All 60 rows
are NO NEW EVIDENCE in both representations; ID sets are identical;
JSON questions match the register verbatim. R2C-S001 (2001 KDX/Wine)
contains no KL, KRE, compiler, or language-semantics evidence
(verified against raw and derived text: zero `KL`/`KRE`/compiler
references), predates the KL documentation by seven years, and
therefore has no legitimate relationship to any accepted ambiguity
— not even contextual relevance to a language question. The
all-NO-NEW-EVIDENCE result is independently sustained. No ambiguity
was formally resolved.

## 4. R2C-OBS-01 — AM-31 source relationship: CONFIRMED DEFECT

Disposition: **CONFIRMED DEFECT** (evidence citation only).

- Accepted AM-31 concerns S25: `TBool` size 1 (min 0, max 1) in the
  table vs prose "size is not precisely defined" (`TBool8` precise).
- R2-S017 is an extracted-body duplicate of S24, which contains no
  `TBool` statements at all.
- The R2 report `06` AM-31 row therefore cites the wrong original
  source relationship (S24/S017 instead of S25/S016) and conflates
  two distinct historical documents (Variable/Attribute Types vs
  Variables).
- The primary impact classification (NO NEW EVIDENCE) remains
  appropriate; the defect is traceability of the evidence cell,
  recorded as R2D-F003. Required correction: cite R2-S016 and
  state explicitly that S017/S24 contain no `TBool` material.

## 5. R2C-OBS-02 — Historical distribution filename spelling: CONFIRMED

Disposition: **CONFIRMED** (transcription defect in the R2B
handoff; no material recovery-coverage loss).

- All 13 filenames were extracted independently from the raw
  directory-listing artifacts (R2-S006–S009): a-series use
  underscores (`HaxialCompiler_a15_MSWin.zip` … `a22`), 0-series use
  hyphens (`HaxialCompiler-0-23-MSWin.zip` … `0-27`).
- The R2B handoff `06` §2 wrote the a-series with a hyphen
  (`HaxialCompiler_a15-MSWin.zip`) — a transcription error.
- R2C searched the correct underscore form (its log uses
  `HaxialCompiler_a15_MSWin.zip`, `a22`, and stems), so the
  transcription did not reduce R2C's actual coverage for the
  filenames it did search. Residual hyphen *shorthand*
  (`a15..a17-MSWin.zip`, `a15`–`a22-MSWin.zip`) persists in
  `build_manifests.py`, `SOURCE-MANIFEST.json`, `DUPLICATE-MAP.json`,
  and reports 05/07; it is ambiguous range notation, not an
  explicit wrong filename, and is recorded as R2D-F007
  (INFORMATIONAL) rather than a material defect.

## 6. Historical uncertainty preservation — PASS

Preserved in R2 report `06` §5 and R2B.1 `02` §8:

1. KRE vs compiler documentation divergence (authority/chronology
   undetermined).
2. Configurations and Function Implementations located only under
   `/kre/`; compiler-tree existence unknown.
3. While/EndWhile implementation status (R2-S012 only).
4. Command options implementation status (R2-S010 only).
5. R2A-OBS-01 (`=#` vs `#=` contradiction).
6. R2A-OBS-02 (feature-to-representation assignment by capture
   order prohibited).
7. R2A-OBS-03 (KRE landing capture used is 2007-12-16, not the
   requested 2007-11-15).

R2C-OBS-01 and R2C-OBS-02 are dispositioned above. New R2D
observations: **R2D-OBS-01** — corroboration vs NO NEW EVIDENCE
boundary for distinct-digest reproductions of known statements
(AM-31/AM-36/AM-41 pattern); **R2D-OBS-02** — `build_manifests.py`
regeneration drift for hand-applied manifest enrichments (see
`01` §7); **R2D-OBS-03** — R2C search-tool underlying HTTP
transactions and per-file stem-search results are unrecordable
from the log (see `05`). No permanent AM identifiers were
allocated and no uncertainty was formally resolved.
