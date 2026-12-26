# 08 — Audit Verdict

## Final independent audit verdict

# CONDITIONAL PASS — RECOVERY REMEDIATION REQUIRED

Recovered evidence is substantially useful and authentic, but
specific historical, provenance-metadata, accounting, and
methodological defects require remediation before formal R2
acceptance. The additional targeted recovery recommended in
`07` §4 should follow remediation (the verdict is not the
"additional targeted recovery" form, because mandatory
remediation takes precedence).

## Supporting justification

**Historical integrity — PASS.** Original corpus (26/26 hashes),
original mirror (`--verify` OK, 26), R2 raw set (26/26 hashes and
sizes), and R2 derived set (54/54) all verify. The R2 commit is
exactly 112 additions, no modifications or deletions. KL-old was
untouched; no software was executed; no candidate was merged into
the authoritative corpus; no ambiguity was resolved.

**Provenance — substantially sound, two metadata defects.**
25 primary + 1 secondary, HIGH×25 / MODERATE×1, independently
reached. All but two candidates have embedded capture timestamps
matching the manifest; R2-S003 and R2-S024 record requested
timestamps instead of the embedded captures (F011). CDX digests
are the stable cross-check; raw playback hashes are
response-specific (F012).

**Historical variants — correctly classified in substance, with
wording defects.** The 10 substantive variants and all 13
variant ratios reproduce exactly. S018/S019 are one-line content
variants mislabelled "formatting"; S017 is an extracted-body
duplicate, not a raw-byte duplicate. The KRE tree is a parallel
set of substantive variants — not proven distinct executable
dialects, and no tree is proven newer or authoritative.

**Historical claims — mostly verified, with material exceptions.**
Configurations, Function Implementations, command options,
reference functions, While/Early Return, Records, landing pages,
and download listings are verified against raw HTML. Exceptions:
`Info SetInitCmd` (actually `Info InitCommand`, F002); the
`=#`/`#=` contradiction unreported (F003); unqualified implicit
return (F004); and chronology claims (F001). Only 11 of the 19
claimed AM impacts are genuinely supported as stated (F007).

**Recovery coverage — Wayback phase thorough; overall phase
incomplete.** Status-200 negatives for HCLibDoc, module pages,
and ZIPs are sound within their recorded queries, but absolute
phrasings ("never archived", "not retrievable") are unsupported
(F009). Non-Wayback authorised sources were not systematically
investigated (F014). The HCLibDoc 588 count and the module union
accounting (28 names, 4 held, 24 absent) are now established.

**Request accounting — reconcilable, misreported in places.**
39 HTTP attempts and 622,185 stored bytes are verified; the log
has 65 rows, 1 retry, and 4 failures — not "39 lines, 0 retries,
3 failures" (F010).

## Totals

| Measure | Value |
|---|---|
| Provenance classification (independent) | PRIMARY 25, SECONDARY — RETROSPECTIVE 1 |
| Provenance confidence (independent) | HIGH 25, MODERATE 1 |
| Finding severity | CRITICAL 0, MAJOR 4, MINOR 9, INFORMATIONAL 3 |
| Supervisor dispositions | SUP-01 CONFIRMED; SUP-02 PARTIALLY CONFIRMED; SUP-03 CONFIRMED; SUP-04 PARTIALLY CONFIRMED; SUP-05 CONFIRMED; SUP-06 PARTIALLY CONFIRMED |
| Admission recommendations | Primary 18, Conditional 2, Retention/duplicate 5, Secondary context only 1, Defer 0, Reject 0 |
| External verification (R2A) | 9 requests, sequential, all recorded in `02` §5 |
| Distinct historical documents | 24 URL identities (26 raw representations; 10 substantive variants) |

## Remaining acceptance blockers

F001 (chronology), F007 (AM assessment), F009 (negative
conclusions), F014 (recovery scope), plus F002, F011, F013
(metadata/report corrections). No blocker concerns raw artifact
authenticity or integrity.

## Verification limitations

Pre-R1B integrity is not independently established. Wayback
playback bytes are non-deterministic, so re-fetch hash equality
cannot be expected. Non-200 CDX state was not preserved by R2;
R2A checked only selected unfiltered prefixes externally. R2's
general web-search operations were never logged and cannot be
reconstructed. No distribution was obtained or executed, so no
claim in this audit concerns implemented compiler behaviour.

## Recommendation for the next authorized phase

1. Authorise **R2 remediation** limited to §2 of `07` (report and
   metadata corrections only; no artifact changes, no new
   recovery).
2. After remediation passes re-verification, authorise a
   **bounded targeted recovery** per `07` §4 (distributions and
   owner-supplied material first), with explicit licensing review.
3. Only then proceed to formal R2 acceptance / corpus admission
   review and Phase R3 specification reconciliation.

Formal R2 acceptance and corpus admission remain exclusively
project-owner decisions.
