# Phase R2 — Missing Documentation and HCLibDoc Inventory

## 1. HCLibDoc (Priority F) — no status-200 capture in the recorded queries

- The R1 corpus holds the HCLibDoc index (S22) linking to **588**
  distinct detail-page targets (`html/*.htm`, 8-hex-digit names).
- CDX evidence (preserved discovery records, status-200,
  digest-collapsed queries): the only status-200 HCLibDoc capture in
  the whole `haxial.com/*` index (2,357 captures, 1,176 distinct
  originals) is the index itself (`20090105205426`). No
  `HCLibDoc/html/*` capture of any status was found in the recorded
  unfiltered CDX queries (R2A verification).
- Availability test: two sampled detail fetches
  (`104233DB.htm`, `109F5A00.htm`) both returned HTTP 404 in the
  recorded retrieval attempts.
- **Qualified conclusion**: no status-200 capture of any HCLibDoc
  detail page was found in the recorded CDX queries, and the two
  sampled fetches returned 404. This establishes absence within the
  recorded query scope only; it does not prove the pages were never
  archived under any URL form or that they are unretrievable by
  other means. The 588 targets remain absent. Any future recovery
  would require a different source (e.g. a compiler-distribution
  archive containing the HCLibDoc tree), which is out of R2 scope.

## 2. Module documentation (Priority C) — union inventory

Recomputed by R2B from the R1 S10 captured index, the R2-S022 index
capture, and the module pages held in R1/R2. The union contains **28
module names**:

- **Held (4)**: MArray, MText, MURL (R1; same-digest duplicates in
  both trees) and **MFile** (R2-S003, contents list only).
- **Absent (24)**: `MBinDataMaker, MBinDataReader, MCLI, MChain,
  MDatabase, MEncrypt, MExtFlatten, MFileSys, MFracFloat, MGUI,
  MImageMagick, MIndexedArray, MJPEG, MJournalFile, MMessage,
  MMsgDigest, MPNG, MRegex, MSocket, MTime, MZlib` (21 names absent
  from the R1 S10 captured index) plus **MImage, MWindow, MNetwork**
  (to-be-added entries in the R2-S022 index capture, absent from the
  R1 S10 captured index).

The earlier "21 of 24 module pages absent" statement is correct only
for the R1 S10 captured index (24 names, 21 absent, 3 held). The
union inventory is 28 names, 24 absent. No status-200 CDX capture
was found for any absent name in the recorded queries. No module
documentation beyond MFile's contents list was recovered in R2.

## 3. Compiler distribution archives (Priority E) — listings only

Download directories (R2-S006–S009) list
`HaxialCompiler_a{15–22}_MSWin.zip` (range notation, not a literal filename) and
`HaxialCompiler-0-23`–`0-27-MSWin.zip`. CDX queries found **no
status-200 capture** of any listed `.zip`; unfiltered CDX (R2A
verification) shows only 404 captures (2011) for these URLs. The
recorded queries therefore establish absence of status-200 captures,
not that the ZIPs were never archived under any form. Licence/
ownership status of any such files is unknown (company ceased
operations 2009; see R2-S026). No ZIP was downloaded and none should
be executed without separate authorization. Exact filenames for a
bounded R2C follow-up are listed in the R2B handoff
(`docs/recovery/R2/remediation/R2B/06-r2c-handoff.md`).

## 4. Other absent items

| Item | Evidence |
|---|---|
| `configurations.html` under `/products/compiler/` | No capture of any status in the recorded (unfiltered) CDX query. KRE version recovered (R2-S001). |
| `func-impls.html` under `/products/compiler/` | No status-200 capture in the recorded queries. KRE version recovered (R2-S002). |
| S17 operator-precedence diagram `op-pref-form.gif` | No CDX captures found in the recorded queries. |
| `Operator Precedence_files/*` assets | 0 captures in the recorded queries. |
| KRE `TestProgram.kl` | Referenced by R2-S024; no CDX capture found in the recorded queries. |

## 5. Remaining recoverable surface

Within the Wayback Machine, the R2 CDX sweep (2,357 status-200
captures) covers `haxial.com` for the recorded query shapes: all
substantive documentation pages with status-200 captures have been
inventoried, and only the distinct-digest variants were fetched.
This is a coverage conclusion about the recorded queries, not a
proof that no other captures exist. Further recovery should target
(a) non-Wayback archives, (b) compiler-distribution archives
containing HCLibDoc/module docs, or (c) owner-supplied material —
each requiring separate authorization (see the R2B R2C handoff).
