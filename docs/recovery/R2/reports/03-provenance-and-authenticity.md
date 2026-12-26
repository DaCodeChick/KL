# Phase R2 — Provenance and Authenticity Assessment

## 1. Primary candidates (R2-S001–S004, S006–S024, S026)

**Basis.** All are Wayback Machine captures of `haxial.com` /
`www.haxial.com` URLs, obtained from CDX-listed, status-200 captures
whose digests are recorded in `../manifests/CAPTURE-INVENTORY.json`.
Original URLs, embedded capture timestamps, requested capture
timestamps (where they differ) and retrieval URLs are preserved
per-candidate in `../manifests/SOURCE-MANIFEST.json`. The fetcher
logs no final response URL, so none is recorded; candidate
association in `CAPTURE-INVENTORY.json` is by original URL **and**
embedded capture timestamp, not by URL alone (R2-S003 embedded
`20080605011111`, requested `20080605011122`; R2-S024 embedded
`20071216052145`, requested `20071115181625`).

**Authenticity indicators (consistent across the set):**

- Identical site chrome, navigation and page conventions across the
  `/compiler/` and `/kre/` trees (same header/footer, same "The
  Haxial Programming Language" masthead, same link structure).
- Cross-references resolve within the same capture set (e.g.
  `func-impls.html` links to `expressions.html` and
  `attrib-types.html`; the KRE Expressions page is itself recovered).
- The KRE and compiler trees corroborate each other: 13 shared
  basenames (12 documentation pages + the docs index) have identical
  CDX digests across the two trees in the preserved status-200,
  digest-collapsed indexes. Shared digest establishes identical
  archived payload, not identical Wayback playback bytes.
- Download-directory listings name distributions (`HaxialCompiler-0-23
  … 0-27-MSWin.zip`, `a15`–`a22`) that the landing pages describe, and
  the compiler landing page gives the invocation
  `HaxialCompiler.exe "ExampleProgram.kl" CfgFC` matching the
  recovered `ExampleProgram.kl.txt` capture.

**Confidence: HIGH** for all 25 primary candidates.

## 2. Secondary candidate (R2-S025)

`kdx.technowiki.info/history.php` is a third-party retrospective
(KDX history, KRE as "KDX 2" rewrite, alpha language releases,
cessation between 1 July and 3 August 2009). It is **not** Haxial
material and is not used as language evidence. Its cessation date is
independently corroborated by the primary capture R2-S026. Confidence
MODERATE.

## 3. Archive-infrastructure caveats

- Playback captures embed Wayback toolbar/metadata; the fetcher
  preserved the responses as received. For `ExampleProgram.kl.txt`,
  the `id_` raw capture (R2-S005) was obtained and verified
  content-identical to R1 S26 after CRLF/blank-line normalisation —
  proving the playback wrap (R2-S004) is infrastructure, not content.
- CDX digests identify the archived response body, not the original
  server response; equal digests across the two trees therefore
  establish identical archived content, which is the claim used here.
- Playback re-fetch is not reproducible byte-for-byte (R2A-F012):
  a preserved raw SHA-256 attests to the stored 2026-12-25 response
  only; CDX digests are the stable cross-check.

## 4. What provenance does *not* establish

- Capture date ≠ authorship date. Capture-date order does not
  establish authorship or revision order: a capture may preserve a
  page in any revision state. R2-S020, for example, lacks a section
  present in the R1 S12 captured representation, but whether that
  section was added or removed (or whether the two captures
  represent parallel branches) is undetermined. Variants are recorded
  as variants; no chronology is asserted. (R2B correction: earlier
  wording in this phase implied an "early capture" / "added later"
  chronology; that inference is withdrawn.)
- No candidate proves a compiler behaviour — only what the published
  documentation said. Distributions themselves were not recovered
  (see `07`), so no binary behaviour was observed.
