# 06 — Supervisor Dispositions and Consolidated Findings

## 1. Supervisor finding dispositions

| Finding | Disposition | Evidence (independent) | Mapped finding |
|---|---|---|---|
| R2-SUP-01 Unsupported historical chronology (Literal Text "added later") | **CONFIRMED** | Shorter 2008-06-05 capture vs fuller 2009-02-18 capture verified; neither body contains revision/authorship dates; `06` contradicts R2's own `01`/`03` discipline | R2A-F001 |
| R2-SUP-02 Overstated negative archive conclusions | **PARTIALLY CONFIRMED** | Status-200 absence verified from preserved CDX; unfiltered external CDX refutes literal "never archived" for ZIP URLs (404 captures) and strengthens HCLibDoc absence. Absolute phrasings unsupported | R2A-F009 |
| R2-SUP-03 Contradictory assignment shortcut (`=#` vs `#=`) | **CONFIRMED** (with refinement) | Raw KRE Variables prose says `"=#"`, example immediately below uses `x #= y;`. Both forms occur in authentic source; R2 reports each picked one without noting the contradiction. Not a conversion defect | R2A-F003 |
| R2-SUP-04 Module accounting ("21 of 24" vs four held) | **PARTIALLY CONFIRMED** | 21/24 is correct for R1 S10; MFile is extra-inventory; early-index-only MImage/MWindow/MNetwork omitted. Union: 4 held of 28, 24 absent | R2A-F008 |
| R2-SUP-05 Recovery scope and premature exhaustion | **CONFIRMED** | Only Wayback + web-search discovery executed; non-Wayback archives/mirrors/discussions not systematically investigated (R2 admits it). Wayback phase justified; overall phase incomplete | R2A-F014 |
| R2-SUP-06 External request budget accounting | **PARTIALLY CONFIRMED** | 39 attempts and 622,185 stored bytes verified; "39 lines", "0 retries", "3 failures" and byte-scope statements are wrong; search operations unlogged | R2A-F010 |

## 2. Independent findings

Severity counts: **CRITICAL 0, MAJOR 4, MINOR 9, INFORMATIONAL 3**
(16 findings). No CRITICAL finding: raw artifacts, hashes, and
authenticity are sound. Findings are ordered by severity, then
by audit document.

### R2A-F001 — MAJOR — Unsupported historical chronology (SUP-01)

- **Affected:** `reports/06-ambiguity-impact-assessment.md` AM-23;
  `tools/build_manifests.py` notes for R2-S020, R2-S022;
  `reports/05` §4 / `06` AM-06 ("supersedes"); `reports/09` §2.
- **Existing claim:** Configured Literal Text Sequences "was added
  later"; early/later index language; KRE References "supersedes"
  the OLD INFO model.
- **Verified evidence:** Captured contents differ by date; no
  revision/authorship/version information exists in either page.
  Capture date ≠ authorship date (accepted R1 principle).
- **Consequence:** AM-23 is left with a false chronology and its
  actual question (reset to default) is not addressed; variant
  order is implied where only captured-representation order is
  known.
- **Remediation:** Replace all chronology language with
  captured-representation language ("present in the 2009-02-18
  capture, absent in the 2008-06-05 capture"); withdraw the
  AM-23 impact claim; qualify "supersedes" as "presents a
  different model without the OLD INFO banner".
- **Admission / acceptance:** No candidate is blocked by this
  finding alone, but formal R2 acceptance should not occur while
  `06` asserts it.

### R2A-F002 — MINOR — `Info SetInitCmd` misnamed

- **Affected:** `reports/05` §1; `reports/06` AM-15.
- **Verified evidence:** Raw R2-S001 documents `Info InitCommand`
  (multiple examples). `SetInitCmd` is the separate R1 S26
  top-level command.
- **Consequence:** Wrong configuration syntax would propagate
  into reconciliation; AM-15 impact is overstated as
  "corroborated" for the wrong name.
- **Remediation:** Correct both reports to `Info InitCommand`;
  note the distinct S26 `SetInitCmd` command separately.
- **Admission:** None (candidate content is authentic).

### R2A-F003 — MINOR — `=#` / `#=` contradiction unreported (SUP-03)

- **Affected:** `reports/02` §B (`#=`), `reports/04` §4 (`=#`),
  `reports/05` §6 (`=#`), `reports/06` AM-24 (`#=`), manifests
  (`=#`).
- **Verified evidence:** Raw R2-S016 prose: `"=#"`; example:
  `x #= y;` (SetRef/SetPtr equivalence). Derived Markdown
  preserves both. No conversion defect; the historical source
  itself is contradictory.
- **Consequence:** Any single-form citation risks canonising one
  reading; AM-24 impact is incomplete.
- **Remediation:** Record both occurrences with locations; mark
  the operator form as a historical contradiction. **Do not
  choose canonical syntax.**
- **Admission:** None (authenticity unaffected).

### R2A-F004 — MINOR — Implicit return overgeneralised

- **Affected:** `reports/05` §5.
- **Verified evidence:** Raw R2-S012 states end-of-implementation
  implicit return only for Command Implementations; R2-S002
  requires `Return` in Function Implementations (compiler error
  otherwise).
- **Remediation:** Qualify implicit return to Command
  Implementations; state the Function requirement alongside.
- **Admission:** None.

### R2A-F005 — MINOR — "FORMATTING VARIANT" misclassifications

- **Affected:** R2-S018, R2-S019 (manifest, `02`, `04`).
- **Verified evidence:** S018's sole difference is the missing
  `**** TO DO ****` proposing `{ }` comment removal (AM-02);
  S019's sole difference is the missing `crtn` character name.
  Both are content, not formatting.
- **Remediation:** Reclassify as one-line substantive variants;
  add AM-02 to S018's relevance. Distinct-document accounting is
  unaffected (they remain alternative captures of S09/S11).
- **Admission:** Retention (not distinct documents) — see `07`.

### R2A-F006 — INFORMATIONAL — "EXACT DUPLICATE" terminology

- **Affected:** R2-S017 classification in manifests and `02`.
- **Verified evidence:** Extracted bodies identical (205 lines,
  ratio 1.000); raw playback bytes differ. R2 defines the term
  as extracted-body equality in `01` §6, but the manifest field
  alone does not carry that definition.
- **Remediation:** Rename the manifest value (e.g.
  `EXACT-EXTRACTED-BODY DUPLICATE`) or add the definition to
  every consumer of the manifest.
- **Admission:** Retention as a duplicate representation.

### R2A-F007 — MAJOR — Ambiguity-impact assessment misalignments and coverage gaps

- **Affected:** `reports/06` §1–§2 (see `04` §2 for the full
  table).
- **Verified evidence:** 11 of 19 mappings are genuinely
  partially clarifying/confirming; AM-05, AM-06, AM-19, AM-46,
  AM-52 are misaligned or misdescribed; AM-38, AM-46, AM-47 are
  weak; AM-23 is unsupported (F001). §2 uses entry arithmetic
  (44 of 63) instead of question arithmetic (41 of 60), omits
  AM-02, AM-04, AM-07, AM-08, AM-11, AM-13, and mislabels AM-40
  as "operator precedence".
- **Consequence:** The "19 entries touched" headline overstates
  verified impact; reconciliation planning based on it would
  mis-prioritise. No entry was formally resolved — that part is
  correct.
- **Remediation:** Reissue `06` mapping-by-mapping with the
  audit's verdicts; cover all 60 open questions explicitly
  (affected / no new evidence / negative finding); correct the
  AM-40 label and the 44/41 arithmetic.
- **Acceptance:** Blocker for formal R2 acceptance, not for
  candidate retention.

### R2A-F008 — MINOR — Module accounting conflation (SUP-04)

- **Affected:** `reports/07` §2; `09` §2; RECOVERY-STATE pending
  targets.
- **Verified evidence:** §1–§2 of `05`. Union: 28 names, 4 held,
  24 absent; MFile is outside the R1 24; MImage/MWindow/MNetwork
  omitted. The `M*.html` CDX query is unreliable (empty despite
  known captures); the negative rests on prefix scans.
- **Remediation:** State both inventories separately and the
  union; record that the module negative is based on prefix
  scans, not the `M*` query.
- **Admission:** None.

### R2A-F009 — MAJOR — Overstated negative archive conclusions (SUP-02)

- **Affected:** `reports/00`, `02` ("Not candidates"), `07` §1/§3,
  `10` §4; RECOVERY-STATE pending targets.
- **Verified evidence:** §3 of `05`. Preserved queries are
  status-200/digest-collapsed only. External unfiltered CDX:
  ZIP URLs have 404 captures; HCLibDoc `html/*` has none in the
  checked scope.
- **Consequence:** "Never archived", "not retrievable", and
  "no further sweep expected" overstate what was searched and
  could wrongly close recovery avenues (e.g. non-200 captures,
  other indexes).
- **Remediation:** Restate every negative as
  "no status-200 capture in the recorded CDX queries
  (haxial.com indexes, digest-collapsed)" plus the specific
  unfiltered checks performed; separate "not located" from
  "does not exist".
- **Acceptance:** Blocker (methodological claim in the verdict
  basis).

### R2A-F010 — MINOR — Request/byte accounting misstatements (SUP-06)

- **Affected:** `reports/08` §5 ("39 lines"), `reports/01` §7
  ("Retries: 0", "3 failed attempts"), `reports/00` summary.
- **Verified evidence:** §5 of `05`. 39 attempts and 622,185
  stored bytes are correct; 65 log rows, 1 retry (503→200),
  4 failures; byte total excludes CDX/error bodies and search
  operations.
- **Remediation:** Correct the line/retry/failure counts; define
  the byte figure as stored-artifact bytes only.
- **Admission:** None.

### R2A-F011 — MINOR — Capture-timestamp traceability (requested ≠ embedded)

- **Affected:** R2-S003, R2-S024 (manifest, catalogue, derived
  frontmatter for S024 is correct); `CAPTURE-INVENTORY.json`.
- **Verified evidence:** `02` §3. Fetcher logs no final URL;
  manifest timestamps are hand-entered requested values.
- **Remediation:** Record embedded capture timestamp (and
  requested URL) for every candidate; fix S003 (`20080605011111`)
  and S024 (`20071216052145`) in the manifest/catalogue; fix
  CAPTURE-INVENTORY candidate assignment (by capture, not URL).
- **Admission:** S003 and S024 are CONDITIONAL pending this
  metadata correction (authenticity itself is HIGH).

### R2A-F012 — INFORMATIONAL — Playback re-fetch non-reproducibility

- **Affected:** `reports/08` §5 reproducibility framing.
- **Verified evidence:** S001 re-download returned different
  bytes/hash; CDX digest is the stable identifier. Raw SHA-256
  values attest to the preserved 2026-12-25 responses.
- **Remediation:** State explicitly that raw hashes are
  response-specific and that CDX digests (not re-fetch hashes)
  are the cross-check; preserve raw files as received (already
  done).
- **Admission:** None.

### R2A-F013 — MINOR — Derived frontmatter provenance defects

- **Affected:** `derived/markdown/R2-secondary-technowiki-history.md`
  (frontmatter extracted from a body link: `original_url`
  `www.haxial.com/products/kre/`, capture `20071216052145` —
  both wrong); the generic note "Authoritative source is the
  original HTML in KL-old/ref/" on all R2 derived files.
- **Verified evidence:** Raw S025 has no Wayback record; its
  derived provenance was mis-extracted by the converter's
  fallback. `--verify` passes because it checks hashes only.
- **Remediation:** Correct the S025 frontmatter in remediation
  (do not regenerate the whole mirror blindly); make the
  provenance note R2-specific. Raw artifact unaffected.
- **Admission:** S025 remains secondary-context only.

### R2A-F014 — MAJOR — Authorised recovery scope not executed (SUP-05)

- **Affected:** Whole phase; `reports/07` §5, `09` §3, `10` §4.
- **Verified evidence:** §4 of `05`. Wayback was thoroughly
  worked; non-Wayback archives, mirrors, and contemporary
  discussions were not systematically investigated.
- **Consequence:** Recovery completeness is unproven; the most
  valuable remaining material (distributions bundling HCLibDoc
  and module docs) is precisely in the uninvestigated scope.
- **Remediation:** Bounded targeted recovery plan (`07` §4),
  executed only after F001/F007/F009 remediations and under
  separate authorization. Do not characterise recovery as
  exhausted.
- **Acceptance:** Blocker for *closing* the historical source
  recovery phase; not a defect in the artifacts themselves.

### R2A-F015 — INFORMATIONAL — Same-digest count undercount

- **Affected:** `reports/04` §1, DUPLICATE-MAP list, `reports/03` §1.
- **Verified evidence:** 13 shared basenames (12 pages + index)
  in preserved CDX; R2 lists 11, omitting `gensyntax.html` and
  the index.
- **Remediation:** Correct the count/list. No candidate impact.

### R2A-F016 — MINOR — Variant descriptions incomplete

- **Affected:** R2-S021 and R2-S022 characterisations in `04`.
- **Verified evidence:** S021 also lacks the pointer-symbol
  table and adds a "Defining Your Own Functions" section;
  S022's early index also lacks Configurations /
  Function Implementations / Pointers links present in R1 S10.
- **Remediation:** Complete the variant descriptions (no
  reclassification needed — both are substantive).
- **Admission:** None.

## 3. Severity totals and acceptance blockers

| Severity | Count |
|---|---|
| CRITICAL | 0 |
| MAJOR | 4 (F001, F007, F009, F014) |
| MINOR | 9 (F002, F003, F004, F005, F008, F010, F011, F013, F016) |
| INFORMATIONAL | 3 (F006, F012, F015) |

**Acceptance blockers** (formal R2 acceptance / closing the
recovery phase): F001, F007, F009, F014, plus the MINOR
corrections F002, F011, F013 (all cheap, metadata/report-level).
No candidate is rejected; admission decisions are in `07`.
