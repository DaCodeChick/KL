# R2E — Targeted Recovery Results (R2D-F001 / R2A-F014)

## 1. Spelling verification

All 13 filenames were re-extracted from the preserved R2 raw
directory listings (`R2-S006`–`S009`): a-series use underscores
(`HaxialCompiler_a{15–22}_MSWin.zip`), 0-series use hyphens
(`HaxialCompiler-0-23`–`0-27-MSWin.zip`). The ten filenames below
match the listings exactly; no spelling was inferred from prior
report shorthand.

## 2. Ten individual exact-filename searches

Method for each: one separate web search (Exa provider) with the
exact filename in double quotes, 5 results requested. The provider
returned 5 results per query and supplied no total-result count
(`result_count` recorded as null, not zero). No result snippet for
any of the ten mentioned the exact queried filename. Full
structured evidence: `manifests/SEARCH-EVIDENCE.json`; operations
`manifests/RETRIEVAL-LOG.jsonl` (R2E-OP-001…010).

| # | Operation | Filename | Observable result | Outcome |
|---|---|---|---|---|
| 1 | R2E-OP-001 | `HaxialCompiler_a16_MSWin.zip` | 5 generic results (file-extension page, Haxial-KDX repo, technowiki downloads, Softpile publisher, compiler-sources page); none mentions the filename | NO RELEVANT RESULT WITHIN SEARCHED SCOPE |
| 2 | R2E-OP-002 | `HaxialCompiler_a17_MSWin.zip` | Same generic set (incl. HWAoI releases); none mentions the filename | NO RELEVANT RESULT WITHIN SEARCHED SCOPE |
| 3 | R2E-OP-003 | `HaxialCompiler_a18_MSWin.zip` | Generic set + unrelated RCA 1802 A18 assembler; none mentions the filename | NO RELEVANT RESULT WITHIN SEARCHED SCOPE |
| 4 | R2E-OP-004 | `HaxialCompiler_a19_MSWin.zip` | Generic set incl. Haxial Fandom wiki home; none mentions the filename | NO RELEVANT RESULT WITHIN SEARCHED SCOPE |
| 5 | R2E-OP-005 | `HaxialCompiler_a20_MSWin.zip` | Generic set (Fandom, technowiki, Softpile, KDX repo); none mentions the filename | NO RELEVANT RESULT WITHIN SEARCHED SCOPE |
| 6 | R2E-OP-006 | `HaxialCompiler_a21_MSWin.zip` | Generic set; none mentions the filename | NO RELEVANT RESULT WITHIN SEARCHED SCOPE |
| 7 | R2E-OP-007 | `HaxialCompiler-0-23-MSWin.zip` | KDX repo + unrelated Haxe/HAC Ada/tinyccompiler results; none mentions the filename | NO RELEVANT RESULT WITHIN SEARCHED SCOPE |
| 8 | R2E-OP-008 | `HaxialCompiler-0-24-MSWin.zip` | Same pattern; none mentions the filename | NO RELEVANT RESULT WITHIN SEARCHED SCOPE |
| 9 | R2E-OP-009 | `HaxialCompiler-0-25-MSWin.zip` | Same pattern; none mentions the filename | NO RELEVANT RESULT WITHIN SEARCHED SCOPE |
| 10 | R2E-OP-010 | `HaxialCompiler-0-26-MSWin.zip` | Unrelated Haxe/Taihe results; none mentions the filename | NO RELEVANT RESULT WITHIN SEARCHED SCOPE |

No follow-up inspection was justified: no result offered a
download, mirror, or filename-bearing page. Negative results are
not proof of permanent loss.

## 3. Archive services

R2C recorded only combined external search-engine queries for
these services (no direct inspection in its retrieval log).

| Service | R2E method | Observable result | Assessment |
|---|---|---|---|
| Softpile | Direct fetch of publisher page `softpile.com/publisher/haxial-software-pty-ltd` (R2E-OP-011) | KDX-era utilities only (Tracker Server, Disk Catalog, AppearanceEdit, Calculator, Sound List Edit, Organizer, remote control); no HaxialCompiler/KL/KRE | Directly inspected; no compiler distribution |
| FileForum | Direct fetch of `fileforum.com/search?query=HaxialCompiler` (R2E-OP-012) | Page rendered; explicit "No results found" | Directly inspected; no result |
| Macintosh Repository | Home page fetched (reachable); guessed search URLs (`/search?search=Haxial` → HTTP 404; `/software_search.php?search=Haxial` → home-page fallback) (R2E-OP-013); external site-specific search `site:macintoshrepository.org Haxial` (R2E-OP-014) | No fetchable catalogue search was achieved; external indexing shows a single Haxial entry: "KDX & Haxial Bundle (MacOS 9 and Mac OSX PPC)", 2001, KDX client/server | **Direct catalogue search not achieved** — technically unsupported by the fetch method; external-indexing evidence only, KDX-era. Not described as comprehensively searched. |

## 4. Combined thirteen-filename coverage

`manifests/DISTRIBUTION-COVERAGE.json`: a15, a22 and 0-27 have
individually logged exact searches in R2C (not re-searched in R2E;
no new lead); a16–a21 and 0-23–0-26 were individually searched in
R2E. All 13: NO RELEVANT RESULT WITHIN SEARCHED SCOPE. No
distribution was located, downloaded, or recovered. The original
R2C retrieval log is unchanged; R2C and R2E records remain
distinguishable in the corrected `DISTRIBUTION-INVENTORY.json`.

## 5. Limitations and remaining leads

- Search providers conceal underlying HTTP transactions, redirects,
  transferred bytes and duration; all such fields are null in the
  R2E log. Tool invocations (16 total) are not HTTP transactions.
- Macintosh Repository direct search limitation (above).
- Remaining credible leads, unchanged from R2C: owner-supplied
  material; unindexed disc-image collections; 403-blocked Fandom
  KL section and Macintosh Garden (legitimate access only).
  No new lead was produced by the R2E searches.
