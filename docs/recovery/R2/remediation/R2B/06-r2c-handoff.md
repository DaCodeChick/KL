# Phase R2B — R2C Handoff (F009, F014, F016)

R2B is offline and does not perform recovery. This handoff bounds
the remaining work for a separately authorized Phase R2C.

## 1. F009 — Negative recovery conclusions (MAJOR)

R2's absolute phrasings ("never archived", "no capture exists",
"not retrievable", "CDX search returned zero captures") were
unsupported: the recorded queries were status-200,
digest-collapsed, and limited in URL shape. R2B qualified every
negative conclusion to the recorded query scope (reports 00, 02,
07, 09, 10; `RECOVERY-STATE.json`).

Independent R2A unfiltered CDX checks (outside R2B's offline
scope) established: HCLibDoc `html/*` has no capture of any status
in the checked scope; all listed ZIP URLs have only 404 captures
(2011); `compiler/docs/configurations.html` has no capture;
`kre/docs/configurations.html` has a single 200 capture (digest
matching the preserved discovery record). These qualify — but do
not expand — the recorded-query conclusions. Absolute statements
remain prohibited in R2C reporting.

**Disposition: REMEDIATED** (qualification); follow-up recovery
deferred to R2C.

## 2. F014 — Non-Wayback scope (MAJOR): deferred with justification

R2's authorized scope included non-Wayback archives and
owner-supplied material, but only Wayback CDX queries and two
web-search fetches were executed. R2B cannot execute this scope
(offline mandate; network access excluded). **DEFERRED WITH
JUSTIFICATION** — the bounded target list below is complete and
ready for authorization.

### Bounded R2C target list

**A. Exact distribution filenames (from preserved directory
listings R2-S006–S009; no guessing):**

- `HaxialCompiler_a15-MSWin.zip` … `HaxialCompiler_a22-MSWin.zip`
  (a15–a22, 8 files)
- `HaxialCompiler-0-23-MSWin.zip` … `HaxialCompiler-0-27-MSWin.zip`
  (0-23–0-27, 5 files)
- `kre-mswin.zip` (referenced in R2-S008/R2-S009 listings)

**B. HCLibDoc / module documentation:** the 588 HCLibDoc detail
targets and the 24 absent module names (`04` §2) — only via
distribution-bundled or owner-supplied material, or a named
non-Wayback archive identified by the project owner. No open-ended
crawling.

**C. Owner-supplied material:** any KL-old-era files the owner
provides, inventoried and hashed on receipt; read-only handling;
no execution.

### Constraints (mandatory for R2C)

- Project-owner authorization required before any network access.
- Licensing/ownership review **before** acquiring any distribution
  ZIP (company ceased operations 2009; no licence evidence held).
- **No execution** of any recovered software, under any
  circumstances; inventory and hash only.
- Budgets must be set explicitly by the owner before R2C begins
  (requests, bytes, artifacts, concurrency, retries).
- Every negative result reported with its query scope; no
  absolute "never archived" claims.
- All R2C work products in KL only; KL-old strictly read-only.

## 3. F016 — Informational findings

The remaining informational items (scope boundaries, search-logging
gap, playback byte non-determinism) are recorded here and in
`03` §3: R2's web-search operations were not logged; Wayback
playback bytes are non-deterministic (R2A re-download of R2-S001
differed in bytes/hash), so raw-artifact hashes attest to the
preserved responses, not to a reproducible re-download. R2C must
log all search operations and preserve discovery responses
verbatim.

**Disposition: REMEDIATED** (documented; constraints carried into
R2C).
