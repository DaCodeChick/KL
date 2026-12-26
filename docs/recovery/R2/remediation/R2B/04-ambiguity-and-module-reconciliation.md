# Phase R2B — Ambiguity and Module Reconciliation (F007, F008)

## 1. F007 — Ambiguity-impact reconstruction (MAJOR)

**Defects in R2 report 06.** (a) It claimed 19 entries touched;
(b) it omitted six open questions entirely (AM-02, AM-04, AM-07,
AM-08, AM-11, AM-13); (c) it used "44 remaining (of 63)" arithmetic
against the wrong denominator — the register has 63 AM identifiers
but only **60 open questions** (55 unresolved + 5 partially
resolved; AM-01 and AM-30 fully resolved, AM-54 merged into
AM-10); (d) several claims were overstated (AM-03, AM-06, AM-23,
AM-38, AM-47, AM-52) or misattributed (AM-19, AM-24 in part).

**Method.** Every one of the 60 open questions was checked against
the recovered raw candidates. "Supported" requires a recovered
primary source bearing directly on the question.

**R2B.1 correction notice.** The R2B binary result above
(11 supported / 49 not supported) is superseded. It included
AM-05 for the wrong reason (records/embedding — that is AM-10)
and AM-46 as "as AM-10"; it omitted AM-03, AM-11, AM-17, AM-50
and AM-63 from the affected set; it mislabelled AM-40 as
operator precedence; and it did not produce the required
one-row-per-question matrix.

**Corrected result (R2B.1, report `06` §2–§4) — exclusive primary
impact classifications, 0 resolved:**

- PARTIALLY CLARIFYING (12): AM-02, AM-03, AM-05, AM-09, AM-10,
  AM-12, AM-14, AM-15, AM-17, AM-24, AM-33, AM-48.
- CORROBORATING (3): AM-11, AM-50, AM-63.
- CONTEXTUAL ONLY (5): AM-06, AM-38, AM-46, AM-47, AM-61.
- NO NEW EVIDENCE (40); POTENTIALLY RESOLVING 0; CONTRADICTORY 0;
  NOT INVESTIGATED 0. Total 60.

AM-05 is partially clarifying on syntax-generation evidence
(capitalised forms), not on definitions/embedding. AM-46 is
CONTEXTUAL ONLY: the `Create[TPerson]` example is not a
non-null-constant initialisation, and the unnullable-attribute
rule is a different question. AM-40 is variadic comparisons, not
operator precedence. AM-02 (R2-S018) is PARTIALLY CLARIFYING on
presence/absence of the `{ }` TO DO across captured
representations, without establishing legality or removal.

**Correction.** Report 06 replaced by the complete 60-row primary
matrix (one row per distinct question with residual openness);
`SOURCE-MANIFEST.json` / `build_manifests.py` relevant AM lists
corrected (AM-46 removed from R2-S014, AM-23 removed from
R2-S020, AM-17 added for R2-S002/R2-S016, AM-11 added for
R2-S013). No AM identifier was assigned, merged, or formally
resolved; `docs/research/15-ambiguity-register.md` is unchanged.

**Disposition: REMEDIATED (completed in R2B.1).**

## 2. F008 — Module inventory reconciliation (MINOR)

**Recomputed union inventory (28 module names):**

- **Held (4):** MArray, MText, MURL (R1; same-digest duplicates in
  both trees), MFile (R2-S003, contents list only).
- **Absent (24):** 21 names absent from the R1 S10 captured index
  (`MBinDataMaker, MBinDataReader, MCLI, MChain, MDatabase,
  MEncrypt, MExtFlatten, MFileSys, MFracFloat, MGUI, MImageMagick,
  MIndexedArray, MJPEG, MJournalFile, MMessage, MMsgDigest, MPNG,
  MRegex, MSocket, MTime, MZlib`) plus **MImage, MWindow, MNetwork**
  (to-be-added in the R2-S022 index capture; absent from R1 S10).

The statement "21 of 24 module pages absent" is correct only for
the R1 S10 captured index (24 names). The union is 28 names, 24
absent. Report 07 §2 now presents the union inventory; reports 00,
01, 09, 10 and `RECOVERY-STATE.json` use the qualified figures.

**Disposition: REMEDIATED.**
