# Phase R2 — Missing Documentation and HCLibDoc Inventory

## 1. HCLibDoc (Priority F) — not recoverable from the Wayback Machine

- The R1 corpus holds the HCLibDoc index (S22) linking to **588**
  distinct detail-page targets (`html/*.htm`, 8-hex-digit names).
- CDX evidence: the **only** status-200 HCLibDoc capture in the whole
  `haxial.com/*` index (2,357 captures, 1,176 distinct originals) is
  the index itself (`20090105205426`). No `HCLibDoc/html/*` capture
  exists.
- Availability test: two sampled detail fetches
  (`104233DB.htm`, `109F5A00.htm`) both returned HTTP 404.
- **Conclusion**: HCLibDoc detail content is not retrievable from the
  Wayback Machine. The 588 targets remain absent. Any future recovery
  would require a different source (e.g. a compiler-distribution
  archive containing the HCLibDoc tree), which is out of R2 scope.

## 2. Module documentation (Priority C) — 21 of 24 module pages absent

Linked in the R1 documentation index but with **no status-200 CDX
capture** under either tree:

`MBinDataMaker, MBinDataReader, MCLI, MChain, MDatabase, MEncrypt,
MExtFlatten, MFileSys, MFracFloat, MGUI, MImageMagick, MIndexedArray,
MJPEG, MJournalFile, MMessage, MMsgDigest, MPNG, MRegex, MSocket,
MTime, MZlib` (21 pages).

Recovered/held: MArray, MText, MURL (R1, same-digest duplicates in
both trees) and **MFile** (R2-S003, contents list only). No module
documentation beyond a contents list was recovered in R2.

## 3. Compiler distribution archives (Priority E) — listings only

Download directories (R2-S006–S009) list
`HaxialCompiler_a15`–`a22-MSWin.zip` and
`HaxialCompiler-0-23`–`0-27-MSWin.zip`. CDX search for
`*HaxialCompiler*` returned zero captures: the ZIPs themselves were
never archived. Licence/ownership status of any such files is
unknown (company ceased operations 2009; see R2-S026). No ZIP was
downloaded and none should be executed without separate authorization.

## 4. Other absent items

| Item | Evidence |
|---|---|
| `configurations.html` / `func-impls.html` under `/products/compiler/` | Exact CDX queries: 0 captures. KRE versions recovered (R2-S001, R2-S002). |
| S17 operator-precedence diagram `op-pref-form.gif` | No CDX captures found. |
| `Operator Precedence_files/*` assets | 0 captures. |
| KRE `TestProgram.kl` | Referenced by R2-S024; no CDX capture found. |

## 5. Remaining recoverable surface

Within the Wayback Machine, the R2 CDX sweep (2,357 status-200
captures) appears exhaustive for `haxial.com`: all substantive
documentation pages with captures have been inventoried, and only
the distinct-digest variants were fetched. Further R2-style recovery
should target (a) non-Wayback archives, (b) compiler-distribution
archives containing HCLibDoc/module docs, or (c) owner-supplied
material — each requiring separate authorization.
