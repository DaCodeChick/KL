# R2C — F014 Coverage and Recovery Accounting

## 1. F014 execution matrix

| Category | Services / repositories investigated | Methodology | Relevant results | F014 category meaningfully investigated? |
|---|---|---|---|---|
| Historical software archives | Internet Archive (advancedsearch), WinWorld, Macintosh Garden, Macintosh Repository, Simtel, Tucows, Fossies, preterhuman, technowiki, Softpile, FileForum | Metadata search, site search, page inspection | No compiler/KRE/KL items; KDX-era products only | **Yes** (within searched scope) |
| Historical distribution mirrors | Wayback CDX (targeted `kre-mswin.zip`), web search of exact filenames/stems, GitHub | Exact quoted filename + stem queries | No surviving copy located; `kre-mswin.zip` only 404 capture | **Yes** (within searched scope) |
| Historical documentation mirrors | Web search (HCLibDoc, KLStdLib, module names), IA metadata | Distinctive identifier/path queries | No documentation mirrors found | **Yes** (within searched scope) |
| Contemporary developer discussions | wine-devel archive, Usenet/forum search, technowiki, preterhuman, Fandom wiki, Hotline Wiki | Search + page inspection | 1 recovered contemporary post (R2C-S001, KDX/Wine); Fandom 403-blocked | **Yes** (within searched scope; Fandom gap noted) |
| Collection-level HCLibDoc recovery | Web + IA search for HCLibDoc/KLStdLib collections | Collection-level strategy (no 588 repetitive searches) | No collection located | **Yes** (within searched scope) |
| Distribution-bundled documentation recovery | Dependent on distribution recovery | — | No distribution located, so bundled documentation could not be examined | **Blocked by distribution absence** (not by omission) |

> **R2E retrospective correction (R2D-F001):** the distribution-mirrors row above overstates R2C coverage: only 3 of 13 exact filenames (a15, a22, 0-27) had individually logged exact searches in R2C; the other 10 were covered only by stem/generic queries. R2E individually searched all 10 (R2E-OP-001..010, no relevant result) and corrected `DISTRIBUTION-INVENTORY.json`; the R2C retrieval log is unchanged.

R2C does **not** claim F014 is independently closed. The
outstanding investigation was executed and is ready for
independent closure assessment (R2D). A zero-discovery outcome
does not mean the category was unaddressed; conversely, one
recovered artifact does not by itself establish coverage —
coverage is established by the matrix above.

## 2. External operation totals

From `manifests/RETRIEVAL-LOG.jsonl` (48 records):

| Measure | Count |
|---|---|
| Log records (external operations) | 48 |
| Search operations | 36 |
| Archive-search operations | 4 |
| CDX operations | 1 |
| GET operations | 7 |
| HTTP attempts (estimate only = log records; not metered HTTP transactions) | 48 |
| Retries | 0 |
| Successful retrievals (stored artifacts) | 1 |
| Transferred bytes | **Not measurable** (search/fetch tools do not expose raw byte counts; recorded as null, not zero) |
| Stored bytes | 8,206 |
| Extracted bytes | 0 |

## 3. Budget consumption

| Resource | Limit | Consumed |
|---|---|---|
| External operations (log records) | 300 | 48 records (16% of the operation ceiling by record count only; HTTP-transaction compliance is not verified) |
| Candidate artifacts | 150 | 1 |
| Transferred bytes | 2 GiB | Not measurable (see §2) |
| Max individual artifact | 512 MiB | 8,206 bytes |
| Concurrent requests | 3 | ≤1 (sequential tool use) |
| Retries per request | 2 | 0 |
| Active duration | 3 h | Within limit (single session) |

## 4. Accounting limitations

Search-engine and fetch-tool responses do not expose raw
transferred byte counts or redirect chains; byte fields are
recorded as null unless measured locally (only the curl
download of R2C-S001 was locally measured). Operation counts
are log records, not independently metered network traffic.
No hidden-network tooling was used beyond the provided
search/fetch tools; each invocation was logged.
