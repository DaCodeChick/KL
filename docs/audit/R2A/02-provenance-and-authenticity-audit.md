# 02 — Provenance and Authenticity Audit

## 1. Method

For every candidate: manifest fields (title, original/retrieval URL,
capture and retrieval timestamps, status, MIME, hash, size) were
checked against (a) the raw file on disk, (b) the embedded
`__wm.wombat` capture record, (c) the `RETRIEVAL-LOG.jsonl` STORED
row, and (d) the preserved CDX captures. Wayback playback HTML
embeds the capture URL and timestamp; agreement of all four sources
is strong evidence the artifact is the intended capture. Two
candidates failed the embedded-timestamp test (S003, S024 — §3).

Authenticity is assessed per candidate, not from domain alone:
site chrome, masthead, cross-links, CDX digest presence, and
consistency with the preserved CDX indexes were all examined.
Documentation authenticity is **not** evidence of implemented
compiler behaviour (see `04`).

## 2. Per-candidate assessment

Confidence below is the audit's independent assessment of
*authenticity of the artifact as a historical Haxial publication*;
R2's classification is retained unless marked.

| ID | Title (short) | Class (audit) | Conf. | Basis / notes |
|---|---|---|---|---|
| R2-S001 | Configurations (KRE) | PRIMARY — ORIGINAL HAXIAL PUBLICATION | HIGH | CDX digest `JERIJ4…` present; embedded ts = manifest ts; body is a complete Configurations page. |
| R2-S002 | Function Implementations (KRE) | PRIMARY — ORIGINAL HAXIAL PUBLICATION | HIGH | CDX digest `TQSNQO…`; embedded ts matches. |
| R2-S003 | MFile contents | PRIMARY — ORIGINAL HAXIAL PUBLICATION | HIGH* | Contents-only (11 commands). *Authenticity HIGH; recorded capture ts is the requested `…11122`, embedded/CDX ts is `…11111` (F011). |
| R2-S004 | ExampleProgram playback wrap | PRIMARY — ORIGINAL HAXIAL PUBLICATION | HIGH | Wayback HTML wrapping the text file; `id_` counterpart S005 confirms content. Archive-infrastructure variant. |
| R2-S005 | ExampleProgram `id_` raw | PRIMARY — ORIGINAL HAXIAL PUBLICATION | HIGH | `text/plain`; content-equal to R1 S26 after CRLF/leading-trailing-blank normalisation (verified, `03` §1). |
| R2-S006 | Compiler download dir (2008-10-11) | PRIMARY — ORIGINAL HAXIAL PUBLICATION | HIGH | Directory listing, 5 ZIP names; embedded ts matches. Later same-digest captures exist (2008-11-21, 2009-01-11) — "latest distinct" is digest-scoped. |
| R2-S007 | Compiler download dir (2008-06-04) | PRIMARY — ORIGINAL HAXIAL PUBLICATION | HIGH | Directory listing, 3 ZIP names; embedded ts matches. |
| R2-S008 | KRE download dir | PRIMARY — ORIGINAL HAXIAL PUBLICATION | HIGH | Directory listing; embedded ts matches. |
| R2-S009 | KRE download/old | PRIMARY — ORIGINAL HAXIAL PUBLICATION | HIGH | Directory listing, 8 ZIP names; embedded ts matches. |
| R2-S010 | Command Implementations (KRE) | PRIMARY — ORIGINAL HAXIAL PUBLICATION | HIGH | Distinct CDX digest from compiler tree; embedded ts matches. |
| R2-S011 | Expressions (KRE) | PRIMARY — ORIGINAL HAXIAL PUBLICATION | HIGH | Distinct digest; embedded ts matches. |
| R2-S012 | Flow Control (KRE) | PRIMARY — ORIGINAL HAXIAL PUBLICATION | HIGH | Distinct digest; embedded ts matches. |
| R2-S013 | Design Philosophy (KRE) | PRIMARY — ORIGINAL HAXIAL PUBLICATION | HIGH | Distinct digest; embedded ts matches. |
| R2-S014 | Records and Tuples (KRE) | PRIMARY — ORIGINAL HAXIAL PUBLICATION | HIGH | Distinct digest; embedded ts matches. |
| R2-S015 | References (KRE) | PRIMARY — ORIGINAL HAXIAL PUBLICATION | HIGH | Distinct digest; embedded ts matches; no OLD INFO banner (source-derived). |
| R2-S016 | Variables (KRE) | PRIMARY — ORIGINAL HAXIAL PUBLICATION | HIGH | Distinct digest; embedded ts matches. Source itself contains both `=#` and `#=` (F003). |
| R2-S017 | Variable/Attribute Types (early) | PRIMARY — ORIGINAL HAXIAL PUBLICATION | HIGH | Extracted body identical to R1 S24 (verified); raw playback bytes differ. Not a raw-byte duplicate (F006). |
| R2-S018 | General Syntax (early) | PRIMARY — ORIGINAL HAXIAL PUBLICATION | HIGH | 1-line difference from R1 S09 (missing TO DO — F005). |
| R2-S019 | Literal Numbers (early) | PRIMARY — ORIGINAL HAXIAL PUBLICATION | HIGH | 1-line difference from R1 S11 (missing `crtn` name — F005). |
| R2-S020 | Literal/Quoted Text (early) | PRIMARY — ORIGINAL HAXIAL PUBLICATION | HIGH | Distinct digest; lacks Configured Literal Text Sequences section in this capture (verified). No chronology established (F001). |
| R2-S021 | Expressions (early) | PRIMARY — ORIGINAL HAXIAL PUBLICATION | HIGH | Distinct digest; substantive variant (verified). |
| R2-S022 | Compiler docs index (early) | PRIMARY — ORIGINAL HAXIAL PUBLICATION | HIGH | Distinct digest; module/index list differs (verified). |
| R2-S023 | Compiler landing page | PRIMARY — ORIGINAL HAXIAL PUBLICATION | HIGH | Beta, MSWin-only, SDK, `HaxialCompiler.exe "ExampleProgram.kl" CfgFC` — all source-derived. |
| R2-S024 | KRE landing page | PRIMARY — ORIGINAL HAXIAL PUBLICATION | HIGH* | *Authenticity HIGH, but recorded capture ts `20071115181625` is **wrong**: embedded ts / CDX is `20071216052145`, a different digest. Correct the metadata (F011). |
| R2-S025 | Haxial KDX — History (technowiki) | SECONDARY — RETROSPECTIVE | MODERATE | Live third-party page (copyright 2010–2026, Josh Anders), fetched 2026-12-25; contextual only. Derived frontmatter provenance is wrong (F013). |
| R2-S026 | Haxial home (cessation) | PRIMARY — ORIGINAL HAXIAL PUBLICATION | HIGH | Cessation notice; embedded ts matches. |

**Totals (independent):** PRIMARY 25, SECONDARY 1; confidence HIGH 25,
MODERATE 1 — the same totals as R2, but with two capture-timestamp
corrections (S003, S024) and the S025 derived-frontmatter defect
noted. No candidate is UNVERIFIED or REJECTED on authenticity
grounds. No archive error page or failed retrieval was classified as
content.

## 3. Archive metadata and digest verification

- 22 of 24 Wayback HTML candidates have embedded `__wm.wombat`
  timestamp and URL exactly equal to the manifest. Exceptions:
  **R2-S003** (requested `20080605011122`; embedded and sole CDX
  capture `20080605011111`) and **R2-S024** (requested
  `20071115181625`; embedded `20071216052145`, a distinct CDX
  digest). The fetcher follows redirects silently and logs no final
  URL, so the manifest's hand-entered requested timestamp was never
  checked against the body. This is a traceability defect, not
  evidence of inauthenticity: both embedded captures are genuine
  CDX-listed captures of the intended URL.
- CDX `length` is **not** the raw playback byte size (e.g. S001:
  CDX length 9,133 vs raw 43,104). CDX `digest` is an archive
  payload digest; equal digests across `/compiler/` and `/kre/`
  establish identical *archived payloads*, not identical playback
  bytes (CDX lengths for same-digest pairs can differ, e.g. MArray
  5,521 vs 5,635). R2 §03 states this correctly in part; §04's
  "byte-identical" phrasing for same-digest pages should be read as
  digest-identical.
- CDX digest ≠ SHA-256 of the playback response. The audit verified
  this distinction: re-downloading S001's playback URL returned
  35,036 bytes with a different SHA-256 (playback chrome/analytics
  vary between 2026 responses). Raw SHA-256 values therefore attest
  to the specific 2026-12-25 response preserved, not to a
  reproducible re-fetch (F012). CDX digests, by contrast, matched
  the preserved discovery indexes for every candidate checked.

## 4. What provenance does not establish

- Capture date ≠ authorship/revision date. No candidate's capture
  timestamp, alone, orders document revisions (AM-05's warning,
  applied by R2 in `01`/`03` but violated in `06` — F001).
- A genuine historical page may document planned, unfinished, or
  unimplemented behaviour (e.g. Switch, `Info` options, command
  options). Authenticity of documentation is not proof of compiler
  behaviour; no distribution was recovered or executed.
- Hosting on an archived Haxial domain supports authenticity of the
  publication, not the truth of every claim inside the page.

## 5. External verification performed (R2A)

9 sequential requests (ceiling 50): unfiltered CDX for
`HCLibDoc/html/*` and for the exact sample `104233DB.htm` (both
empty — no capture of any status); unfiltered CDX for
`compiler/download/*` and `kre/download/*` (ZIP URLs have only
**404** captures, 2011 — see `05`); unfiltered CDX for
`compiler/docs/configurations.html` (empty) and
`kre/docs/configurations.html` (single 200 capture, digest
matching R2 discovery); exact CDX for `MFile.html` (single capture
`20080605011111`); and one playback re-download of R2-S001
(HTTP 200, bytes differ from preserved response — F012). All other
candidates were assessed solely from preserved evidence; the audit
does **not** claim all 26 were re-downloaded.
