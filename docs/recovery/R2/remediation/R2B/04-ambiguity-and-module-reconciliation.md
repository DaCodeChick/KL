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

**Corrected result — 11 supported, 49 not supported, 0 resolved:**

Supported: AM-05, AM-09, AM-10, AM-12, AM-14, AM-15, AM-24, AM-33,
AM-46, AM-48, AM-50 (AM-50 and AM-63 confirm negative evidence
only; AM-63 is in the not-supported set).

Not supported (49): AM-02, AM-03, AM-04, AM-06, AM-07, AM-08,
AM-11, AM-13, AM-16, AM-17, AM-18, AM-19, AM-20, AM-21, AM-22,
AM-23, AM-25, AM-26, AM-27, AM-28, AM-29, AM-31, AM-32, AM-34,
AM-35, AM-36, AM-37, AM-38, AM-39, AM-40, AM-41, AM-42, AM-43,
AM-44, AM-45, AM-47, AM-49, AM-51, AM-52, AM-53, AM-55, AM-56,
AM-57, AM-58, AM-59, AM-60, AM-61, AM-62, AM-63.

**Correction.** Report 06 §1–§4 rewritten with the corrected
accounting and per-entry notes; `SOURCE-MANIFEST.json` and
`build_manifests.py` relevant AM lists trimmed to supported
entries only (e.g. R2-S001 → AM-14, AM-15; R2-S010 → AM-12;
R2-S015 → AM-03, AM-33; R2-S016 → AM-63, AM-24). No AM identifier
was assigned, merged, or formally resolved; `docs/research/
15-ambiguity-register.md` is unchanged.

**Disposition: REMEDIATED.**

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
