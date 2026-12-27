# R2C — Distribution Discovery and Recovery

## 1. Exact historical compiler distribution filenames

Extracted deterministically from preserved R2 directory-listing
raw HTML (R2-S006 compiler 2008-10-11, R2-S007 compiler
2008-06-04, R2-S008 KRE download, R2-S009 KRE download/old).
All 13 use **underscores** in the a-series
(`HaxialCompiler_a15_MSWin.zip`). The R2B handoff wrote the
a-series with a hyphen (`HaxialCompiler_a15-MSWin.zip`); that
transcription differs from the listings and is recorded as an
R2D observation (not silently repaired). Machine-readable
detail: `manifests/DISTRIBUTION-INVENTORY.json`.

| Filename | Version | Listed size | Listed date | Listing sources |
|---|---|---|---|---|
| HaxialCompiler_a15_MSWin.zip | a15 | 453k | 18-May-2008 | R2-S007, R2-S009 |
| HaxialCompiler_a16_MSWin.zip | a16 | 484k | 28-May-2008 | R2-S007, R2-S009 |
| HaxialCompiler_a17_MSWin.zip | a17 | 490k | 01-Jun-2008 | R2-S007, R2-S009 |
| HaxialCompiler_a18_MSWin.zip | a18 | 515K | 04-Jul-2008 | R2-S009 |
| HaxialCompiler_a19_MSWin.zip | a19 | 534K | 04-Jul-2008 | R2-S009 |
| HaxialCompiler_a20_MSWin.zip | a20 | 577K | 04-Jul-2008 | R2-S009 |
| HaxialCompiler_a21_MSWin.zip | a21 | 623K | 04-Jul-2008 | R2-S009 |
| HaxialCompiler_a22_MSWin.zip | a22 | 688K | 04-Jul-2008 | R2-S009 |
| HaxialCompiler-0-23-MSWin.zip | 0-23 | 839K | 02-Jul-2008 | R2-S006, R2-S008 |
| HaxialCompiler-0-24-MSWin.zip | 0-24 | 831K | 13-Jul-2008 | R2-S006, R2-S008 |
| HaxialCompiler-0-25-MSWin.zip | 0-25 | 1.0M | 21-Jul-2008 | R2-S006, R2-S008 |
| HaxialCompiler-0-26-MSWin.zip | 0-26 | 1.4M | 16-Aug-2008 | R2-S006 |
| HaxialCompiler-0-27-MSWin.zip | 0-27 | 1.4M | 03-Sep-2008 | R2-S006 |

Original download URL form:
`http://www.haxial.com/products/compiler/download/<filename>`.
The listings also state: "You must read Haxial's Software
License Agreement before using any of the following software."
No license text was located.

## 2. KRE and KLCompiler leads

- `kre-mswin.zip` (R2-S024 landing-page href). Targeted Wayback
  CDX query: only capture `20111017011157`, status **404**. No
  successful capture in that query.
- Executable names `KLCompiler.exe`, `KRE.exe`,
  `HaxialCompiler.exe`: exact-name searches found no standalone
  executables or SDK packages. `.kex` is documented (via tertiary
  file-extension pages) as the KRE executable format; no `.kex`
  artifact was located.
- KRE product page (R2-S024) and compiler landing page
  (R2-S023) offer only `download/` and `ExampleProgram.kl.txt`
  links; no SDK or versioned package beyond the ZIP listings.

## 3. Historical software archive investigations

| Service | Method | Result |
|---|---|---|
| Internet Archive | advancedsearch: Haxial, HaxialCompiler, KLCompiler/KDX Runtime, KDX software | 7 Haxial items (4 Tucows 2003 products, Onyx DVD #20, APC1202); HaxialCompiler 0; KDX software 3 (2002 icon packs). No compiler/KRE/KL. |
| WinWorld | site search + general search | No Haxial product. |
| Macintosh Garden | author page fetch | HTTP 403 (access restricted; not circumvented). Search snippet listed only KDX and NetFone. |
| Macintosh Repository | search | "KDX & Haxial Bundle" (2001) — KDX only. |
| Simtel / Tucows | search | No compiler. Tucows items are 2003 Haxial products. |
| Fossies | search / index | Open-source only; no Haxial. |
| preterhuman.net | wiki page inspection | KDX 1.6/1.110 client/server/tracker links only. |
| kdx.technowiki.info | downloads page inspection | KDX 1.6 client/server/tracker zips only. |
| GitHub | repository search + ProfDrLuigi/Haxial-KDX inventory | KDX client/server/tracker binaries and KDX Documentation.pdf only. No KL compiler/KRE/SDK. |
| Softpile / FileForum / Applefritter | external search-engine query only (R2C); direct archive inspection in R2E (see note below) | Haxial catalogue is KDX-era (KDX 1.080 shareware $30, Calculator, TextEdit, etc.). |

> **R2E retrospective correction (R2D-F001/R2D-F005):** in R2C, WinWorld, Macintosh Repository, Simtel/Tucows, Fossies, Softpile/FileForum and Applefritter were investigated only through combined external search-engine queries; no direct archive inspection was recorded for them in the R2C retrieval log. Direct inspection was subsequently performed in R2E: Softpile publisher page inspected (KDX-era utilities only; R2E-OP-011), FileForum search executed directly ("No results found"; R2E-OP-012), Macintosh Repository — home page reachable but no fetchable catalogue search was achieved (R2E-OP-013); external site-specific indexing shows only the KDX & Haxial Bundle (R2E-OP-014). These R2E results are recorded in `docs/recovery/R2E/` and are not attributed to R2C.

Adjacent KDX material was **not downloaded**: a KDX
client/server package is not a KL compiler distribution, and
downloading executables for context would violate the
quarantine-first discipline for a non-target artifact.

## 4. Located and recovered distributions

- **Located: 0. Recovered: 0.** No distribution download was
  located in any searched channel. This is a searched-scope
  result; it does not establish that no copy exists anywhere
  (e.g. unindexed disc-image sets or private holdings were not
  searched).

## 5. Remaining distribution recovery opportunities

1. **Owner-supplied material** — any surviving ZIPs or
   distribution media the project owner holds.
2. **Unindexed large collections** — e.g. multi-DVD sets whose
   contents indexes were not individually searched (Internet
   Archive Onyx DVD #20 was identified but its contents index
   was not searched member-by-member).
3. **Haxial Fandom wiki KL section** — 403-blocked during R2C;
   if access becomes available, inspect for distribution
   references (retrospective; discovery evidence only).
4. Any future named non-Wayback archive identified by the
   project owner (bounded, per the R2B handoff).

No distribution was quarantined, extracted, or executed.
