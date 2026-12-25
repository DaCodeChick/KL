# Phase R2 — Provenance and Authenticity Assessment

## 1. Primary candidates (R2-S001–S004, S006–S024, S026)

**Basis.** All are Wayback Machine captures of `haxial.com` /
`www.haxial.com` URLs, obtained from CDX-listed, status-200 captures
whose digests are recorded in `../manifests/CAPTURE-INVENTORY.json`.
Original URLs, capture timestamps and retrieval URLs are preserved
per-candidate in `../manifests/SOURCE-MANIFEST.json`.

**Authenticity indicators (consistent across the set):**

- Identical site chrome, navigation and page conventions across the
  `/compiler/` and `/kre/` trees (same header/footer, same "The
  Haxial Programming Language" masthead, same link structure).
- Cross-references resolve within the same capture set (e.g.
  `func-impls.html` links to `expressions.html` and
  `attrib-types.html`; the KRE Expressions page is itself recovered).
- The KRE and compiler trees corroborate each other: 11 pages share
  identical CDX digests across the two trees, showing both trees were
  live, generated from the same source material.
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

## 4. What provenance does *not* establish

- Capture date ≠ authorship date. A later capture may preserve an
  older page (e.g. R2-S020, the early Literal Text capture, lacks a
  section present in the R1 capture). Variants are recorded as
  variants; no chronology is asserted.
- No candidate proves a compiler behaviour — only what the published
  documentation said. Distributions themselves were not recovered
  (see `07`), so no binary behaviour was observed.
