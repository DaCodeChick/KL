# 05 — R2C Recovery Coverage and F014 Audit

## 1. Actual recovery scope

R2C recovered 1 candidate (R2C-S001, contemporary secondary),
0 compiler/KRE/KLCompiler distributions, 0 documentation pages,
0 HCLibDoc detail pages (0/588), 0 module documentation pages
(0/24 absent), and 0 example programs. These counts were
independently recomputed from the R2C manifests and retrieval log
and agree with R2C's reports. The recovery was confined to
`docs/recovery/R2C/`; no pre-existing file was modified
(`git diff --name-only 999cdad..3d53a4a` is R2C-only).

## 2. Exact historical distribution targets — PASS (inventory)

All 13 exact filenames were independently extracted from the raw
listings R2-S006–S009 (see `04` §5): a15–a22 with underscores,
0-23–0-27 with hyphens, plus `kre-mswin.zip` (from the R2-S024
landing page). `DISTRIBUTION-INVENTORY.json` matches the listings
in filename, version, size, date, and listing sources. The
inventory is correct; its per-file *search-channel* claims are
not (see §3).

## 3. Search coverage reconstruction — material gap

The retrieval log contains 48 records: 36 SEARCH, 4
ARCHIVE_SEARCH, 1 CDX, 7 GET; 44 unique requested queries
(4 duplicates: three exact-filename queries logged twice in
"Batch 1-2", and the R2C-S001 URL logged for both a fetch and the
download). Findings:

- **Exact filenames individually queried: 3 of 13** —
  `HaxialCompiler_a15_MSWin.zip`, `HaxialCompiler_a22_MSWin.zip`,
  `HaxialCompiler-0-27-MSWin.zip` (each logged twice, with
  identical notes and timestamps 33 ms apart in the first batch).
  The other 10 (a16–a21, 0-23–0-26) appear nowhere as individual
  queries.
- **Stem searches:** `"HaxialCompiler_a" MSWin` and
  `"HaxialCompiler-0-2" MSWin.zip`, plus generic
  `"HaxialCompiler" zip download`. A stem search *may* surface
  individual files if indexed, but the log records no per-file
  results, so per-file investigation cannot be verified.
- **Internet Archive:** 4 ARCHIVE_SEARCH operations (Haxial,
  HaxialCompiler, KLCompiler/KDX Runtime, KDX software) with
  recorded `numFound` values, summarised in
  `discovery/archive-metadata/ia-search-summary.md` — the only
  category with fully traceable per-query results.
- **Directly inspected (GET):** technowiki downloads, preterhuman
  wiki, Fandom wiki (403), mail-archive (×2), Macintosh Garden
  author page (403), ProfDrLuigi/Haxial-KDX on GitHub.
- **Search-engine site queries only (no direct inspection):**
  WinWorld, GitHub, Simtel/Tucows/Fossies, Softpile/FileForum,
  Macintosh Repository, Usenet. Reports `01` §3 and `09` §1 present
  several of these as if individually searched; the log shows
  only combined search-engine queries for them.
- **Results actually inspected:** the seven GET pages and the four
  IA result sets. Search-result pages themselves were not archived,
  so search outcomes cannot be independently reproduced.
- **Access failures:** Fandom wiki and Macintosh Garden author
  page returned 403 and were not circumvented — correctly recorded.

`DISTRIBUTION-INVENTORY.json` asserts for every one of the 13
files "exact quoted filename (web search)" plus WinWorld/GitHub/
catalog channels. That is unsupported for 10 files. This is
R2D-F001 (MAJOR).

## 4. Six-category F014 assessment

| Category | Original required scope | Actual recorded operations | Results | Access limits | Sufficiency |
|---|---|---|---|---|---|
| Historical software archives | Non-Wayback archives/mirrors | 4 IA searches; search queries for WinWorld, Macintosh Garden/Repository, Simtel, Tucows, Fossies, preterhuman, technowiki, Softpile, FileForum | No compiler/KRE/KL items; KDX-era only | Macintosh Garden 403; disc-image contents not member-searched | **Partially sufficient** — IA fully traceable; other archives via combined site queries only |
| Historical distribution mirrors | Exact filenames/stems, CDX | 3 exact + 2 stems + generic; 1 CDX (`kre-mswin.zip`: only 2011-10-17 404) | No copy located | — | **Insufficient for 10/13 filenames** — narrow re-search required (§6) |
| Historical documentation mirrors | HCLibDoc/module mirrors | 3 HCLibDoc queries, 3 module-name queries, IA searches | No mirrors found | — | **Sufficient** as a bounded collection-level investigation (588 repetitive searches not required) |
| Contemporary developer discussions | Mailing lists, Usenet, forums | 6 discussion searches; 2 GETs (mail-archive, technowiki/preterhuman via GET) | 1 candidate (R2C-S001) | Fandom 403 | **Sufficient** within searched scope; Usenet not directly searched (recorded as a lead, not a gap of acceptance significance) |
| Collection-level HCLibDoc recovery | Collection-level, not 588 searches | As above | 0/588 | — | **Sufficient** (strategy correct; no collection located) |
| Distribution-bundled documentation | Via located distribution | Dependent on distribution recovery | Could not be examined | No distribution located | **Legitimately blocked** by distribution absence — not an omission |

## 5. Recovery operation accounting — SUP-05 CONFIRMED

Recomputed from `RETRIEVAL-LOG.jsonl`: 48 records; 36 SEARCH,
4 ARCHIVE_SEARCH, 1 CDX, 7 GET; 0 retries; stored bytes 8,206;
extracted bytes 0; **all 48 `transferred_response_body_bytes`
values are null** (including the locally downloaded R2C-S001,
whose stored size was measured but whose transferred-body field
was left null). Every reported operation has a log entry, and
operation-type counts are internally consistent. But:

- Log records are not HTTP transactions. SEARCH records have no
  HTTP status and no byte counts; 25 successive record pairs are
  <2 s apart (many ~30 ms), indicating batch logging of search
  tool calls, not 48 sequential HTTP requests.
- "HTTP attempts (estimate = log records): 48" and "16% of the
  HTTP ceiling" (R2C `09` §2–§3, `11` §2) are therefore
  **estimates, not verified compliance**. Actual underlying
  provider HTTP transactions are unknown in both directions.
- The log span is 548 s (23:05:32–23:14:40 UTC); "within limit
  (single session)" is plausible but the active-duration and
  concurrency claims are not independently supported by execution
  records.
- The byte ceiling (2 GiB) is unverifiable; R2C correctly records
  transferred bytes as null/unknown rather than zero in the log
  and `RECOVERY-STATE.json`, but the "16%" framing overstates
  what was measured. This is R2D-F005 (MINOR): an accounting
  overstatement, not evidence of a budget violation.

## 6. F014 independent closure determination: PARTIALLY CLOSED

Meaningful execution occurred — this is not the original F014
defect repeated — and four of six categories are sufficiently
investigated. The distribution-mirror category is not: ten exact
filenames were not individually searched or logged, and the
inventory claims otherwise. **F014 cannot be closed without
additional targeted recovery**, but the outstanding work is narrow
and bounded:

1. Individually search and log each of the 10 remaining exact
   filenames (`HaxialCompiler_a16`–`a21_MSWin.zip`,
   `HaxialCompiler-0-23`–`0-26-MSWin.zip`) by exact quoted name,
   recording per-file results (one log record per filename, with
   distinct queries).
2. Directly inspect, or explicitly record as search-query-only,
   Macintosh Repository and Softpile/FileForum catalogs.
3. Correct `DISTRIBUTION-INVENTORY.json` search-channel claims to
   match the (supplemented) log.

Distribution-bundled documentation remains legitimately blocked
until a distribution is located or owner-supplied; that dependency
does not block F014 closure once (1)–(3) are done. No broad sweep,
no new archive categories, and no compiler download are required.

## 7. Supervisor observations

- **R2C-SUP-01 (coverage breadth vs operation count):
  PARTIALLY CONFIRMED.** The concern is legitimate for exact
  filenames and direct archive inspection (see §3), but not a
  blanket insufficiency: stem searches, the IA HaxialCompiler
  query (`numFound=0`), and seven directly inspected pages did
  investigate the space in combined form. Related finding:
  R2D-F001 (MAJOR).
- **R2C-SUP-04 (overstated negative conclusions):
  CONFIRMED.** `11` §3 states missing HCLibDoc/module recovery
  is possible "via distribution-bundled or owner-supplied
  material **only**"; `05` §3 states collection-level recovery
  "remains possible **only** via a compiler distribution or
  owner-supplied material"; `TARGET-INVENTORY.json` records
  remaining leads for T06/T07 as "only (T01/T02)". The searched
  scope does not prove no other avenue exists (e.g. unindexed
  disc-image collections, owner-named archives, legitimate
  access to the 403-blocked Fandom KL section). By contrast,
  `11` §1's statement that bundled documentation "could not be
  examined **only because** no distribution was located" is
  causally accurate. Related finding: R2D-F004 (MINOR).
- **R2C-SUP-05 (network budget/accounting): CONFIRMED.**
  See §5. Related finding: R2D-F005 (MINOR).
