# 05 — Recovery Coverage and Methodology Audit

## 1. Missing documentation verification

| Item | R2 claim | Audit result |
|---|---|---|
| Configurations | Recovered (KRE only, S001) | **Verified**; compiler-path capture absent in preserved CDX and in unfiltered external CDX |
| Function Implementations | Recovered (KRE only, S002) | **Verified**; compiler-path preserved CDX empty |
| MFile | Recovered, contents only (S003) | **Verified** — 11 command signatures, no body; distinct from announced `MFileSys` |
| MArray / MText / MURL | Held in R1; same-digest in both trees | **Verified** from preserved CDX digests |
| Missing standard modules | "21 of 24 absent" | **Qualified** — correct for the R1 S10 inventory only; see §2 |
| HCLibDoc detail pages | 588 targets, no status-200 capture | 588 targets **verified** (R1 S22 anchors; LINK-MAP). Status-200 absence verified; absolute "not retrievable" overstated (see §3) |
| Operator precedence diagram `op-pref-form.gif` | No CDX captures found | Preserved `Operator Precedence_files/*` query returned empty (status-200, digest-collapsed); no unfiltered check preserved. Negative is scope-limited |
| KRE `TestProgram.kl` | No CDX capture found | Not independently rechecked externally; preserved CDX indexes contain no `TestProgram` capture. Scope-limited negative |
| Compiler distributions | Listings only; ZIPs never archived | Listings verified. "Never archived" **incorrect as stated** — unfiltered external CDX shows ZIP URLs captured with status 404 (2011). No status-200 ZIP capture was located (see §3) |
| Historical runtime distributions | KRE landing references `kre-mswin.zip` | No `kre-mswin.zip` capture in preserved CDX; not rechecked externally. Listing-only evidence |

A directory listing is not a distribution; a table of contents is
not module documentation; a CDX record is not a recovered source.
R2's own reports maintain these distinctions except in the
absolute negative phrasings addressed in §3.

## 2. Module accounting (SUP-04)

Reconstructed from primary indexes:

| Inventory | Present (held) | To be added | Third-party | Total distinct names |
|---|---|---|---|---|
| R1 S10 (2008-11-21) | 3: MText, MArray, MURL | 16 (incl. MSocket, MCLI) | 5 | **24** |
| R2-S022 early index (2008-06-04) | 4: + MFile | 18 (incl. MImage, MWindow, MNetwork; no MSocket) | 5 | **27** |
| **Union** | **4: MText, MArray, MURL, MFile** | — | — | **28 distinct names** |

R2 §2's list of 21 absent names is exactly the R1-S10 absent set
(16 + 5), and "21 of 24" is correct **for that inventory**. The
defect is presentational: R2 then lists MFile as "Recovered/held"
without explaining that MFile is outside the R1 24 (it was not
announced in R1 S10; the announced module is `MFileSys`), and it
omits the three early-index-only modules **MImage, MWindow,
MNetwork** from the absent list. Union accounting: **4 held of 28;
24 absent**. No capture of any absent module name appears in the
preserved status-200 CDX indexes. The `M*.html` CDX query used for
modules returned empty despite known M* captures — mid-pattern
wildcards are unreliable in this CDX usage (see §6); the negative
is corroborated by the prefix scans, not by that query (F008).

## 3. Negative archive conclusions (SUP-02)

Preserved CDX queries all used `filter=statuscode:200` and
`collapse=digest`. They therefore establish, at most:

- **No status-200, digest-collapsed capture in the recorded
  query** — verified for HCLibDoc (1 hit: the index itself),
  compiler-path Configurations/FuncImpls (0 hits), ZIP prefix
  query (0 hits), `Operator Precedence_files/*` (0 hits).

They do **not** establish "never archived", "no capture exists",
or "not retrievable", because non-200 captures, `https`, and
unfiltered result sets were not preserved. R2A's unfiltered
external checks (9 requests total, `02` §5) sharpen the picture:

- `HCLibDoc/html/*` unfiltered → `[]`; exact `104233DB.htm` → `[]`.
  Stronger than R2's claim for this prefix (no capture of any
  status in the checked CDX scope).
- `compiler/download/*` and `kre/download/*` unfiltered → ZIP URLs
  **do** have captures, all status **404** (2011). So ZIPs were
  *requested and captured as errors*, not "never archived"; no
  status-200 ZIP capture was found.
- `compiler/docs/configurations.html` unfiltered → `[]`.

Disposition: **PARTIALLY CONFIRMED** (F009). The status-200
negatives are sound; the absolute formulations in `00`, `02`,
`07`, `10` and RECOVERY-STATE must be qualified. "No further
Wayback sweep is expected to yield new primary documentation"
(`10`) is plausible for status-200 documentation pages (the
prefix indexes are complete under their limits) but is stated
without the status-200 / recorded-query qualification.

## 4. Recovery scope compliance (SUP-05)

The R2 prompt authorised Wayback, public search engines,
historical software archives, historical software mirrors,
contemporary discussions, and historical documentation
repositories. Executed scope (from `01`, the log, and the tools):
Wayback CDX + playback (39 fetcher attempts) and general web
search discovery with two fetches (technowiki; Fandom 403).
**No non-Wayback archive, mirror, or discussion source was
systematically investigated** — R2 states this itself (`09` §3,
`07` §5). The Wayback investigation was thorough within its
limits; the overall recovery phase was not complete against its
authorised scope. The decision to stop was justified *for the
Wayback phase* (status-200 indexes exhausted under their
filters), not for recovery as a whole. R2's verdict was
"READY FOR INDEPENDENT SOURCE RECOVERY AUDIT" — not acceptance —
and pending targets were recorded, which mitigates but does not
cure the incompleteness. **CONFIRMED** as a scope deficiency
(F014, MAJOR); the audit recommends a bounded targeted follow-up
after remediation (`07` §4), not a general re-crawl.

## 5. Request and byte accounting (SUP-06)

Reconstructed from `RETRIEVAL-LOG.jsonl` (65 rows) and
`r2_fetch.py`:

- **39 attempts is correct.** Rows: 35 `HTTP_OK` + 4 `HTTP_ERROR`
  = 39 HTTP attempts; 38 unique URLs + 1 retry (503 → 200 for
  R2-S021's Expressions capture). Each successful fetch logs
  twice: once in `http_get` (`HTTP_OK`) and once as a `STORED`
  annotation from `do_fetch` (no second HTTP request). Hence
  65 log rows ≠ 65 requests. R2 `08` §5's "(39 lines …)" is
  **wrong**.
- **Retries: 1, not 0.** `01` §7 ("Retries: 0 required") and `00`
  ("none needed beyond first attempts") contradict the log.
  Failed attempts are **4**, not 3: 503 (Expressions), 403
  (Fandom), 2×404 (HCLibDoc samples). `01` §3 omits the 503.
- **622,185 bytes is stored-artifact bytes only** — the sum of
  the 26 stored bodies, counted once in `RECOVERY-STATE.json`.
  CDX response bodies (9 requests), error bodies, and search-tool
  operations are not counted; total network bytes are therefore
  understated by an unknown amount (discovery files on disk total
  ≈436 KiB). The stored-bytes figure itself is **verified**.
- Ceilings: 39/300 attempts and stored bytes ≪ 1 GiB are within
  limits; sequential execution (concurrency 1) is verified from
  the tool. Compliance with the *ceiling* is established for
  fetcher attempts; compliance for *all* external activity
  (search-tool operations) cannot be reconstructed because they
  were never logged. **PARTIALLY CONFIRMED** (F010, MINOR).

## 6. Recovery tooling audit

- `r2_fetch.py`: sequential; budget guards on requests/artifacts/
  stored bytes; `dest.exists()` prevents overwrite; paths confined
  to `docs/recovery/R2/`; no execution of downloads. Defects:
  (a) redirects followed silently via `urllib` — final URL and
  redirect chain not logged, so requested vs embedded capture
  diverged undetected for S003/S024; (b) CDX and error bodies do
  not count against the byte budget or `downloaded_bytes`;
  (c) `STORED` annotation duplicates the `HTTP_OK` log row, which
  misled `08`'s "39 lines" claim; (d) `modifier` handling only
  works when the caller passes a pre-formed Wayback URL (it did
  for `id_`, but the interface is fragile); (e) HTTP 429/503 and
  network errors retry, other HTTP errors do not — acceptable,
  but the 503 retry is unmentioned in the reports.
- `extract_text.py`: strips scripts/styles, drops everything
  before the first "The Haxial Programming Language" heading,
  flattens tables to space-separated lines. Adequate for the
  variant-ratio method (reproduced exactly), but it is a
  comparison aid only — R2 correctly used raw HTML for claims.
  Pages without that heading would retain toolbar text; all 13
  compared pairs had the heading.
- `build_manifests.py`: classifications are hand-assessed (as
  documented) — provenance depends on the assessor, not on the
  script. Defects: candidate IDs are assigned in retrieval order
  from `STORED` rows (correct); `related_r2_candidates` links by
  shared URL *or* shared R1 source, which over-links (e.g. S003 ↔
  S004/S005 via S26); `CAPTURE-INVENTORY` candidate assignment by
  URL overwrites S004/S006; `URL-INVENTORY` depends on a fragile
  relative path to `docs/reference/LINK-MAP.json`. No tool
  defect fabricated or altered historical content.

## 7. Remaining recovery opportunities (prioritised, for a future
authorized phase — not performed in R2A)

1. **Compiler/KRE distributions (highest value):** the exact
   filenames from the listings — `HaxialCompiler_a15`–`a22-MSWin.zip`,
   `HaxialCompiler-0-23`–`0-27-MSWin.zip`, `kre-mswin.zip` — in
   historical software archives/mirrors (not Wayback: only 404
   captures there). Distributions may bundle HCLibDoc detail
   pages, module documentation, `TestProgram.kl`, and executable
   evidence. Requires licensing/ownership review (cessation 2009)
   and separate authorization; do not execute on acquisition.
2. **HCLibDoc detail pages:** 588 `html/*.htm` targets, no Wayback
   capture of any status in the checked prefix. Only plausible via
   a distribution archive or owner-supplied material.
3. **Module pages:** 24 absent names (union accounting, §2),
   especially MCLI and MFileSys, via distribution-bundled docs.
4. **Non-Wayback contemporary discussions** about KRE/compiler
   status, to test (not assume) tree authority and implementation
   status of While/command options.
5. **Owner-supplied material** (author, successors, mailing-list
   archives) — the only route to authorship chronology for
   variants such as Literal Text.
