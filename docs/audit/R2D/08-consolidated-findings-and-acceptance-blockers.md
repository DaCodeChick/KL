# 08 — Consolidated Findings and Acceptance Blockers

## 1. New R2D findings

| Finding | Severity | Affected file / artifact | Evidence | Defect | Consequence | Required correction | Acceptance implication |
|---|---|---|---|---|---|---|---|
| R2D-F001 | **MAJOR** | `docs/recovery/R2C/manifests/DISTRIBUTION-INVENTORY.json`; `docs/recovery/R2C/manifests/RETRIEVAL-LOG.jsonl`; R2C reports `01`, `09`, `11` | Only 3 of 13 exact filenames have individually logged exact queries (each logged twice); 10 appear only via stems/generic queries. Inventory asserts "exact quoted filename" for all 13. | Per-file search coverage is overclaimed; F014's distribution-mirror category is incompletely evidenced. | Negative conclusion for 10 distributions is not traceable to individual searches. | Individually search and log the 10 remaining exact filenames with per-file results; correct inventory search-channel claims to match the log (`05` §6). | **Mandatory blocker** for F014 closure / formal R2 acceptance. |
| R2D-F002 | MINOR | `docs/recovery/R2C/raw/other/R2C-S001-*.html`; `derived/text/R2C-S001-*.txt` | Licensing class recorded as `PUBLIC DOWNLOAD PERMITTED; REDISTRIBUTION UNESTABLISHED`; full archive HTML committed; mail-archive FAQ has no redistribution terms (R2D external check). | Public redistribution of complete archive-generated HTML is committed while redistribution is unestablished. | Licensing/retention inconsistency; no evidence of infringement. | Owner disposition: public metadata/hash/summary, complete artifact local-only until redistribution is established. Do not delete or rewrite history without owner authorization. | Owner decision required before/during admission gate; not a corpus-integrity blocker. |
| R2D-F003 | MINOR | `docs/recovery/R2/reports/06-ambiguity-impact-assessment.md` (AM-31 row) | S017/S24 contain zero `TBool` occurrences; the `TBool` statements are in S25 and R2-S016. | AM-31 evidence cell cites the wrong candidate and conflates S24 with S25. | Traceability defect in the F007 remediation; classification and totals are unaffected. | Cite R2-S016; state S017/S24 contain no `TBool` material; retain NO NEW EVIDENCE. | Remediable in the targeted follow-up; not a blocker if corrected with the F001 work. |
| R2D-F004 | MINOR | R2C reports `11` §3, `05` §3; `manifests/TARGET-INVENTORY.json` (T06/T07) | "only via distribution-bundled or owner-supplied material" asserted without exhaustive evidence. | Exclusivity claim exceeds searched scope. | Misstates remaining recovery avenues. | Reword as "currently the most promising identified remaining recovery avenues". | Non-blocking wording correction. |
| R2D-F005 | MINOR | R2C `RETRIEVAL-LOG.jsonl`; reports `09` §2–§3, `11` §2; `RECOVERY-STATE.json` | 48 records with all transferred-byte fields null; 36 SEARCH records have no HTTP status; 25 successive pairs <2 s apart. | 48 log records presented as 48 HTTP attempts and "16% of the HTTP ceiling" — an estimate, not verified compliance. | Budget compliance is unproven in both directions; no violation is evidenced. | Report operation records and HTTP-attempt estimates separately; state transferred bytes as unknown (already null in the log). | Non-blocking accounting clarification. |
| R2D-F006 | INFORMATIONAL | `docs/recovery/R2/tools/build_manifests.py` | Isolated regeneration loses S018 `AM-02` relevance, S003/S024 correction notes, S017 CDX-digest note. | Hand-applied manifest enrichments are not encoded in `ASSESS`. | Regeneration would silently drop provenance enrichments (capture associations and classifications regenerate correctly). | Encode the enrichments in `ASSESS` at the next remediation opportunity. | None. |
| R2D-F007 | INFORMATIONAL | R2 reports 05/07; `SOURCE-MANIFEST.json`; `DUPLICATE-MAP.json`; `build_manifests.py` | Hyphen shorthand `a15..a17-MSWin.zip` / `a15`–`a22-MSWin.zip` persists alongside explicit underscore filenames. | Ambiguous range notation for the a-series separator. | Risk of re-transcription error; no coverage loss occurred (R2C extracted correctly). | Use explicit underscore forms or unambiguous range notation. | None. |
| R2D-F008 | INFORMATIONAL | `docs/recovery/R2C/manifests/SOURCE-MANIFEST.json`; R2C report `02` | Poster is firsthand-asserted for KDX design claims, secondhand for user reports; universal `SECONDARY — CONTEMPORARY` label flattens this. | Classification is not claim-relative. | KDX context may be over- or under-weighted. | Record claim-relative evidentiary scope (see `06` §2). | None; admission recommendation unaffected. |

**R2D finding totals: CRITICAL 0, MAJOR 1, MINOR 4,
INFORMATIONAL 3 (8 findings).**

## 2. Closure totals (summary)

- Original R2A: 14 CLOSED, 2 PARTIALLY CLOSED (F007, F014), 0
  OPEN, 0 BLOCKED. Severity 0/4/9/3 verified.
- R2B.1 supervisor findings: 8/8 CLOSED.
- R2C supervisor observations: SUP-01 PARTIALLY CONFIRMED,
  SUP-02 CONFIRMED, SUP-03 PARTIALLY CONFIRMED, SUP-04
  CONFIRMED, SUP-05 CONFIRMED.

## 3. Mandatory acceptance blockers

1. **F014 / R2D-F001** — complete the narrow exact-filename
   investigation (`05` §6) and correct the distribution
   inventory. Formal R2 acceptance must not precede this.

## 4. Admission-specific conditions

- R2-S015: admit as a variant, not as proven supersession.
- R2-S016: cite both `=#` and `#=`; no canonical form.
- R2-S003/S024: conditions satisfied; assess S024 as the
  December capture.
- R2C-S001: SECONDARY CONTEXT ONLY, claim-relative; owner
  retention disposition (R2D-F002) before/with admission.

## 5. Owner decisions

1. R2C-S001 public retention policy (and whether any Git-history
   remediation is desired — R2D does not recommend history
   rewriting on current evidence).
2. Whether to pursue 403-blocked sources (Fandom KL section,
   Macintosh Garden) through legitimate channels.
3. Whether to seek owner-supplied distribution material.
4. Permanent source-identifier allocation scheme and the formal
   admission gate itself (see `07` §3).

## 6. Non-blocking observations

R2D-F003 (AM-31 citation), R2D-F004 (exclusivity wording),
R2D-F005 (accounting presentation), R2D-F006–F008 (reproducibility
and classification clarifications); R2D-OBS-01…03 (`04` §6);
the R2C search-result non-reproducibility inherent to
search-engine investigation.

## 7. Historical evidence limitations (not defects)

- 60 historical ambiguities remain open; R2/R2C resolved none.
  This is expected and does not block R2 acceptance.
- No historical compiler/KRE distribution was recovered; no
  implemented behaviour can be established from documentation.
- KRE vs compiler tree authority, authorship chronology, and
  implementation status of While/EndWhile and Command options
  remain undetermined.
- HCLibDoc (588 detail pages) and 24 module pages remain absent;
  absence within searched scope is not proof of permanent loss.
- Wayback playback bytes are non-deterministic; pre-R1B corpus
  integrity is not independently established.

## 8. Narrow remediation recommendations (if authorized)

One targeted follow-up, not a new recovery phase: (1) the ten
exact-filename searches in `05` §6; (2) the AM-31 citation fix
(R2D-F003); (3) the exclusivity wording fix (R2D-F004);
(4) accounting presentation fix (R2D-F005); (5) optional
`build_manifests.py` enrichment encoding (R2D-F006). Then a
short independent re-verification of those five items only.
