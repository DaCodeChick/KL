# Phase R2B.1 — Change Log and Remediation Verdict

## 1. Modified existing files

| File | Supervisor finding(s) | Nature of correction |
|---|---|---|
| `docs/recovery/R2/manifests/CAPTURE-INVENTORY.json` | SUP-02 (F011) | Candidate association by original URL **and** embedded capture timestamp (24 assigned captures; `candidate_ids` added; only `candidate_id`/`candidate_ids` and the header note changed — all 2,357 capture fields and ordering otherwise identical) |
| `docs/recovery/R2/manifests/DUPLICATE-MAP.json` | SUP-03, SUP-01 (F005/F015/F016) | S018/S019 one-line substantive classification; S021/S022 complete notes; S013 audience wording; same-digest note with specific-capture qualification |
| `docs/recovery/R2/manifests/SOURCE-MANIFEST.json` | SUP-02, SUP-03, SUP-04 (F005/F011/F016) | S018/S019 classification and `crtn` spelling; S021/S022 complete notes; S013 note; AM lists (AM-46, AM-23 removed; AM-17, AM-11 added) |
| `docs/recovery/R2/tools/build_manifests.py` | SUP-02, SUP-03, SUP-04 | By-capture association with `candidate_ids`; S018/S019, S021, S022, S013 assessments; AM lists; same-digest note; qualified pending targets. Full regeneration was **not** run (it would rewrite `generated_utc`/`last_updated_utc` and other manifest fields); the JSON corrections above match what the fixed script would emit for the changed fields |
| `docs/recovery/R2/reports/00-recovery-index.md` | SUP-01, SUP-06 | Error breakdown 1×503 (not 1×500), retry R2-S021; substantive-variant accounting (12); ambiguity totals (12/3/5/40) |
| `docs/recovery/R2/reports/01-recovery-methodology.md` | SUP-01 | 503/R2-S021 retry; digest-identical (not byte-identical) wording; one-line substantive classification definition |
| `docs/recovery/R2/reports/02-candidate-catalogue.md` | SUP-03 | S018/S019 one-line substantive; S021/S022 complete variant descriptions |
| `docs/recovery/R2/reports/03-provenance-and-authenticity.md` | SUP-02, SUP-01 (F012) | Requested vs embedded timestamps; by-capture association; playback-reproducibility qualification |
| `docs/recovery/R2/reports/04-duplicate-and-variant-analysis.md` | SUP-03, SUP-01 (F005/F015/F016) | Shared-digest verification with specific-capture qualification; S018/S019 one-line substantive; S013 wording; complete S021/S022 descriptions (§6); conclusion replaced (12 substantive content variants; no independent-development claim) |
| `docs/recovery/R2/reports/05-language-compiler-runtime-evidence.md` | SUP-04 | AM-47 contextual only; AM-46/AM-52 removed as Records evidence; AM-63 corroborating negative |
| `docs/recovery/R2/reports/06-ambiguity-impact-assessment.md` | SUP-04, SUP-05, SUP-06, SUP-07 | Replaced by complete 60-row primary matrix with exclusive impact classifications; AM-05/AM-46/AM-40/AM-02 corrected; separate AM-01/AM-30/AM-54 accounting; OBS-01/02/03 and four uncertainties preserved |
| `docs/recovery/R2/reports/08-integrity-and-reproducibility.md` | SUP-01 (F010/F012) | 503/R2-S021 retry; 35 HTTP_OK = 9 CDX + 26 artifact fetches; fetcher-log vs complete network accounting; playback-reproducibility section |
| `docs/recovery/R2/reports/09-risks-limitations-contamination.md` | SUP-01, related | Tree-authority wording (no independent-development claim); 1×503 correction |
| `docs/recovery/R2/reports/10-final-verdict.md` | SUP-08, SUP-06 | Ambiguity totals; authorized sequence R2B.1 → R2C → R2D → formal acceptance → R3…; F014 deferred until R2C executed and assessed |
| `docs/recovery/R2/remediation/R2B/00-remediation-index.md` | SUP-01 | Deliverable table: F016 is not an R2C handoff item |
| `docs/recovery/R2/remediation/R2B/01-finding-disposition-matrix.md` | SUP-01 | All 16 identities/titles/severities corrected; F006/F012/F015/F016 re-attributed; disposition totals 15 REMEDIATED / 1 DEFERRED / 0 / 0 / 0 |
| `docs/recovery/R2/remediation/R2B/03-duplicate-variant-and-accounting-corrections.md` | SUP-01 | §2 re-labelled F015, §2a added for F006, §3 re-labelled F010; S018/S019 terminology; 12 substantive content variants; 503/R2-S021 retry correction |
| `docs/recovery/R2/remediation/R2B/04-ambiguity-and-module-reconciliation.md` | SUP-04, SUP-05, SUP-06 | Binary 11/49 result superseded by 60-row matrix totals (12/3/5/40) |
| `docs/recovery/R2/remediation/R2B/05-provenance-and-derived-metadata-corrections.md` | SUP-01, SUP-02 | F012 re-labelled playback re-fetch non-reproducibility; F011 CAPTURE-INVENTORY completion note |
| `docs/recovery/R2/remediation/R2B/06-r2c-handoff.md` | SUP-01 | §3 re-labelled F016 (variant descriptions, completed in R2B.1), not informational handoff items |
| `docs/recovery/R2/remediation/R2B/07-remediation-verdict.md` | SUP-01, SUP-08 | Disposition counts corrected (15/1); ambiguity/duplicate/accounting totals corrected; next-step sequence corrected (R2C before formal acceptance) |

No other existing files were modified. In particular, no derived
Markdown file, no raw artifact, no discovery record, no retrieval
log, no R2A audit document, no R1 record and no integrity manifest
was modified. Superseded R2B claims are identified in place with
correction notices, and the original committed R2B state remains
in Git history (`028133e`).

## 2. New files

| File | Purpose |
|---|---|
| `docs/recovery/R2/remediation/R2B.1/00-residual-remediation-summary.md` | Phase summary, starting state, integrity, deliverables |
| `docs/recovery/R2/remediation/R2B.1/01-finding-identity-and-disposition-reconciliation.md` | All 16 finding identities, corrected dispositions, SUP-01…SUP-08 dispositions |
| `docs/recovery/R2/remediation/R2B.1/02-residual-evidence-and-provenance-corrections.md` | Capture inventory, variant descriptions, S018/S019, shared digests, playback, development claims, uncertainties |
| `docs/recovery/R2/remediation/R2B.1/03-ambiguity-reconciliation-and-verification.md` | AM identity verification, targeted assessments, matrix verification |
| `docs/recovery/R2/remediation/R2B.1/04-change-log-and-remediation-verdict.md` | This change log and verdict |
| `docs/recovery/R2/remediation/R2B.1/tools/fix_capture_inventory.py` | Deterministic by-capture association correction; `--self-test` fixture test |
| `docs/recovery/R2/remediation/R2B.1/tools/verify_r2b1.py` | Deterministic offline verification (27 checks) |

## 3. Initial and final integrity results

Initial (before any modification) and final (after all
corrections) results are identical in outcome:

| Check | Initial | Final |
|---|---|---|
| Original 26 historical sources | 26/26 OK | 26/26 OK |
| Original Markdown mirror `--verify` | Verify OK: 26 | Verify OK: 26 |
| R2 raw `RAW-SHA256.txt` | 26/26 OK | 26/26 OK |
| R2 derived `DERIVED-SHA256.txt` | 54/54 OK | 54/54 OK |
| R2 Markdown mirror `--verify` | Verify OK: 24 | Verify OK: 24 |
| 46 immutable inputs | 46/46 OK | 46/46 OK |
| R2A audit vs committed baseline | Unchanged | Unchanged |
| Discovery records / retrieval log | Unchanged (immutable inputs) | Unchanged |

Final verification: `python3
docs/recovery/R2/remediation/R2B.1/tools/verify_r2b1.py` — all 27
checks PASS (exit 0). `git diff --check` clean. No hash was
changed for an unchanged file; no derived artifact was modified.

## 4. Regression verification of previously corrected findings

Targeted checks (not a repeat of R2B):

- **Configuration syntax:** `Info InitCommand` preserved as the
  documented form (report `05` §1, report `06` AM-15); `SetInitCmd`
  preserved only as the distinct top-level S26 command. No
  indiscriminate replacement.
- **Assignment shortcut contradiction:** `=#` preserved in
  historical prose and `#=` in the historical example
  (reports `04`, `05`; R2A-OBS-01); neither form selected as
  canonical.
- **Function return semantics:** implicit return qualified to
  Command Implementations only; Function Implementations require
  `Return` at least once, compiler error otherwise (reports
  `05` §5, `06` AM-48); no default return value introduced.
- **Module accounting:** R1 inventory 24 names / 3 held / 21
  absent; combined union 28 names / 4 held / 24 absent
  (report `07` §2); MFile is contents-only, module pages are not
  described as complete specifications.
- **Recovery accounting:** 65 retrieval-log rows, 39 HTTP
  attempts (35 HTTP_OK + 4 errors), 35 successful HTTP
  responses, 4 HTTP errors, 38 unique requested URLs, 1 retry
  (503→200, R2-S021), 622,185 stored candidate bytes — preserved
  with the limitation that these are fetcher-log figures, not
  complete external network accounting (CDX/error/search bytes
  excluded).
- **Negative recovery conclusions:** all negatives stated as
  "no status-200 capture in the recorded queries" (or the
  specific unfiltered checks performed); archived 404 responses
  distinguished from status-200 absence; "no located copy within
  the investigated scope" distinguished from "historical material
  permanently lost". No absolute conclusion was reintroduced.

## 5. Corrected finding disposition totals

See `01` §3: **REMEDIATED 15, DEFERRED WITH JUSTIFICATION 1
(F014), PARTIALLY REMEDIATED 0, VERIFIED — NO CHANGE REQUIRED 0,
BLOCKED 0.** Original audit severity totals: CRITICAL 0, MAJOR 4,
MINOR 9, INFORMATIONAL 3.

## 6. Remaining acceptance blockers and R2C obligations

Remaining blockers for formal R2 acceptance (unchanged in
substance from R2A/R2B, now with local defects closed):

1. **F014 — additional recovery not executed.** The non-Wayback
   scope (historical software archives/mirrors, contemporary
   discussions, owner-supplied material) remains uninvestigated.
   This is deferred to R2C by design; a written handoff is not
   execution.
2. **Independent closure verification (R2D)** of this remediation
   and of any R2C recovery has not occurred. This phase's
   verification is self-verification only.
3. **Formal R2 acceptance / corpus admission** is a project-owner
   decision that must follow R2C and R2D. No candidate was
   admitted in this phase.

R2C obligations (bounded, separate authorization required):
exact distribution filenames from R2-S006–S009 listings;
HCLibDoc (588) and 24 absent module names via
distribution-bundled or owner-supplied material only;
contemporary discussion archives as context; licensing/ownership
review before acquiring any distribution; no execution of
recovered software; all search operations logged.

## 7. Final remediation verdict

# PASS — RESIDUAL REMEDIATION COMPLETE; READY FOR R2C

All locally remediable residual defects have been corrected:
finding identities and severities reconciled for all 16 R2A
findings; capture associations corrected by capture; historical
variant descriptions completed; S018/S019 reclassified as
one-line substantive content variants (12 substantive content
variants in total); the shared-digest inventory independently
verified (13, with specific-capture qualification); playback
reproducibility qualified; the complete 60-row ambiguity-impact
matrix produced with exclusive classifications (12 PARTIALLY
CLARIFYING, 3 CORROBORATING, 5 CONTEXTUAL ONLY, 40 NO NEW
EVIDENCE, 0 resolved); observations and uncertainties preserved;
unsupported development-history claims removed; phase ordering
corrected. The remaining F014 additional recovery obligation is
explicitly deferred to R2C, and independent closure verification
(R2D) remains pending. A PASS here means the local corrective
work is complete — not that formal R2 acceptance has occurred.

## 8. Recommended next authorized phase

**Phase R2C — bounded additional historical recovery**, under
separate project-owner authorization (offline until authorized,
licensing review first, no execution). Do not begin R2D, formal
R2 acceptance, corpus admission, permanent source-identifier
allocation, specification reconciliation, ambiguity resolution,
or compiler work from this phase.

## 9. Verification limitations

- This is remediation self-verification, not independent closure
  verification (R2D pending).
- A matching hash proves integrity of the stored representation,
  not correct historical interpretation; a matching count proves
  neither entry-level correctness nor completeness of the
  underlying search.
- CDX-based conclusions are limited to the preserved
  status-200, digest-collapsed queries (plus R2A's recorded
  unfiltered checks); non-200 state was not preserved by R2.
- Web-search operations during R2 were never logged and cannot
  be reconstructed; retrieval figures are fetcher-log figures.
- No distribution was obtained or executed; no claim in this
  remediation concerns implemented compiler behaviour.
- The previous Zig implementation was not consulted, no
  historical software was executed, and no network access was
  used.
