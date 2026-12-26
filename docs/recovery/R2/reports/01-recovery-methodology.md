# Phase R2 — Recovery Methodology

## 1. Starting-state verification (before any recovery)

| Check | Result |
|---|---|
| KL HEAD | `610ad3ac17cd1ef713912ff014d4bc4f484ba3f2` (clean) |
| KL-old HEAD | `6920656aecd3507b6ae2127797e96c2664085f30` (clean; read-only throughout) |
| 26 original files in `KL-old/ref/` vs `docs/research/remediation/R1D/historical-corpus-sha256.txt` | All 26 match |
| Markdown mirror `python3 docs/reference/tools/convert_ref.py --verify` | "Verify OK: 26 sources, 26 up-to-date" (write-free) |

## 2. Discovery sources (authorized, bounded)

1. **Internet Archive Wayback Machine CDX API** — the principal source.
   Prefix queries `haxial.com/products/compiler/*`, `www.haxial.com/products/kre/*`,
   `haxial.com/*` (collapse=digest, statuscode:200), plus targeted exact-URL
   queries. Raw CDX results are preserved in `../discovery/`.
2. **Accepted R1 link map** (`docs/reference/LINK-MAP.json`: 807 links,
   773 distinct destinations) to enumerate absent targets (588 HCLibDoc
   detail pages; 24 module names absent from the union inventory —
   21 absent from the R1 S10 captured index plus MImage, MWindow,
   MNetwork from the R2-S022 index capture).
3. **General web search** (discovery only) for retrospective references
   (Haxial Wiki, technowiki). Secondary results were fetched once, via
   the bounded fetcher, and classified SECONDARY — RETROSPECTIVE.

No other archives, no guessed domains, no social media, no execution of
downloaded software.

## 3. Retrieval controls

All external fetches went through `../tools/r2_fetch.py` (Python
standard library only; sequential — never more than 1 concurrent
request; enforces the phase budgets: ≤300 requests, ≤150 artifacts,
≤1 GiB, ≤2 retries; appends every attempt to
`../manifests/RETRIEVAL-LOG.jsonl` and updates
`../manifests/RECOVERY-STATE.json`). Wayback playback (`/web/<ts>/…`)
was used by default; `id_` (raw) form was used for the
`ExampleProgram.kl.txt` check. CDX queries were recorded as discovery
artifacts, not counted as candidate retrievals; the 39 logged HTTP
attempts (65 retrieval-log rows) include all artifact fetches and
failed attempts (2 HCLibDoc 404s, 1 Fandom 403, 1 transient 503 on
the R2-S021 Expressions fetch, retried once and succeeded). The log does not
record CDX response sizes or the web-search operations, and the byte
total counts stored artifact bytes only.

## 4. Preservation and derivation

Raw files are stored byte-for-byte under `../raw/` with descriptive
names (`R2-<tree>-<slug>-<timestamp>.html`). Derived Markdown was
produced by running the accepted converter unchanged:
`python3 docs/reference/tools/convert_ref.py --source docs/recovery/R2/raw/html --dest docs/recovery/R2/derived/markdown`
(24 sources; `--verify` re-checks clean). Body-text extracts
(`../derived/extracted/`) were produced by `../tools/extract_text.py`
for variant comparison only; all substantive claims were checked
against the raw HTML.

## 5. Key discovery

The Wayback index contains a second documentation tree,
`http://www.haxial.com/products/kre/docs/`, parallel to the
`/products/compiler/docs/` tree held in the R1 corpus. Many KRE pages
share a CDX digest with compiler-tree captures (identical archived
payload, not identical playback bytes) and were **not** re-fetched. Seven KRE pages have distinct digests and are
substantive variants; two pages (Configurations, Function
Implementations) exist **only** under `/kre/`. The compiler-path CDX
queries for those two URLs returned zero captures.

## 6. Classification rules applied

- **PRIMARY — ORIGINAL HAXIAL PUBLICATION**: Wayback capture of
  `haxial.com` / `www.haxial.com` content. Confidence HIGH (CDX digest
  recorded; capture timestamp preserved).
- **SECONDARY — RETROSPECTIVE**: third-party post-hoc pages
  (technowiki). Confidence MODERATE; contextual only.
- Duplicates: EXACT-EXTRACTED-BODY DUPLICATE (extracted body
  identical; raw playback bytes may differ), SUBSTANTIVE HISTORICAL
  VARIANT (ONE-LINE CONTENT DIFFERENCE) (a single-line real content
  difference, e.g. a missing TO DO proposal or character name — not
  formatting), FORMATTING VARIANT
  (extracted body differs only in line endings/blank lines),
  SUBSTANTIVE HISTORICAL VARIANT (material content differences),
  DISTINCT HISTORICAL DOCUMENT, ARCHIVE-INFRASTRUCTURE VARIANT
  (Wayback playback wrapping).
- Capture date alone was never treated as authorship chronology;
  variants are recorded as variants.

## 7. Budget accounting (final)

| Budget | Used |
|---|---|
| External HTTP requests | 39 attempts / 300 (65 retrieval-log rows) |
| Successfully retrieved artifacts | 26 / 150 |
| Stored bytes | 622,185 / 1,073,741,824 (stored artifact bytes only; CDX/error/search bytes excluded) |
| Retries | 1 (R2-S021 Expressions, 503→200, succeeded); failed attempts: 2×404 HCLibDoc, 1×403 Fandom, 1×503 |
| Concurrency | 1 (sequential) |

Recovery stopped well inside all ceilings once CDX evidence showed the
remaining targets had no status-200 captures in the recorded queries;
further attempts would have been unbounded guessing. The non-Wayback
portion of the authorized scope (private/non-Wayback archives,
owner-supplied material) was not executed; it is handed off for
separate authorization (R2B R2C handoff).
