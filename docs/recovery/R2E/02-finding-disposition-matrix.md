# R2E — Finding Disposition Matrix

Dispositions are R2E remediation self-assessments. Independent
closure is determined by R2F. **Totals: REMEDIATED 7, DEFERRED —
OWNER RETENTION DECISION REQUIRED 1** (of 8).

## R2D-F001 (MAJOR) — Distribution search coverage overclaimed → **REMEDIATED**

Defect: only 3 of 13 exact filenames had individually logged exact
searches in R2C; `DISTRIBUTION-INVENTORY.json` claimed exact
searches for all 13. Connects to **R2A-F014** (authorised recovery
scope not executed) — F014's distribution-mirror category is now
fully investigated across R2C+R2E.

Action: ten individual exact quoted-filename searches (R2E-OP-001…
010, all NO RELEVANT RESULT WITHIN SEARCHED SCOPE); direct
inspection of Softpile and FileForum; qualified Macintosh
Repository assessment; `DISTRIBUTION-INVENTORY.json` rewritten to
distinguish R2C vs R2E channels per file; retrospective
corrections in R2C reports 01, 09. Original R2C retrieval log
unchanged. No distribution located — investigation complete, which
is what F014 closure requires.

Files: `docs/recovery/R2E/manifests/*`, `01-targeted-recovery-results.md`,
`docs/recovery/R2C/manifests/DISTRIBUTION-INVENTORY.json`,
`docs/recovery/R2C/reports/01`, `09`.

## R2D-F002 (MINOR) — R2C-S001 retention → **DEFERRED — OWNER RETENTION DECISION REQUIRED**

No action taken by design: raw HTML and derived text preserved
unchanged in place; no deletion, relocation, duplication, or
history rewrite; licensing classification unchanged
(`PUBLIC DOWNLOAD PERMITTED; REDISTRIBUTION UNESTABLISHED`).
Admission condition preserved: R2C-S001 remains SECONDARY CONTEXT
ONLY pending owner disposition. Not a corpus-integrity blocker.

## R2D-F003 (MINOR) — AM-31 evidence citation → **REMEDIATED**

Defect: AM-31 row cited R2-S017/S24 for `TBool` statements that
exist only in S25 and R2-S016. Connects to **R2A-F007**
(ambiguity-impact assessment) — this was F007's residual defect.

Action: verified against raw artifacts (S25 `Variables.html` and
R2-S016 `kre-variables` contain `TBool`; S24/S017 contain zero
occurrences); corrected the AM-31 row in R2 report `06` to cite
R2-S016 and state S24 has no `TBool` statements. Question,
PARTIALLY RESOLVED disposition, and NO NEW EVIDENCE classification
preserved; totals unchanged (12/3/5/40, recomputed).

Files: `docs/recovery/R2/reports/06-ambiguity-impact-assessment.md`.

## R2D-F004 (MINOR) — Unsupported recovery exclusivity → **REMEDIATED**

Action: replaced "only via distribution-bundled or owner-supplied
material" with "distribution-bundled and owner-supplied material
are currently the most promising identified remaining recovery
avenues" in R2C report 05 §3, R2C report 11 §3, and
`TARGET-INVENTORY.json` T06/T07. Audit documents quoting the
original defect were not modified.

## R2D-F005 (MINOR) — Network accounting presentation → **REMEDIATED**

Action: R2C report 09 §2–§3 and report 11 §2 now present 48 as log
records and the "16%" figure explicitly as an operation-count
estimate, not verified HTTP compliance; `RECOVERY-STATE.json`
gained an `http_attempts_note` stating the same. Original R2C
retrieval log unchanged; transferred bytes remain null/unknown.
The same discipline was applied to all R2E records. No budget
violation is asserted or inferred.

## R2D-F006 (INFORMATIONAL) — Manifest generator reproducibility → **REMEDIATED**

Action: encoded in `build_manifests.py` the S018 (gensyntax)
`AM-02` relevance, the S003/S024 capture-correction notes
(deterministic, keyed by the embedded-capture mapping), the S017
CDX-digest sentence, plus two additional hand-edits found during
testing (S016/S020 note wording). Isolated-fixture regeneration
now reproduces `SOURCE-MANIFEST.json` with **zero candidate-field
differences** (only `generated_utc` differs). DUPLICATE-MAP notes
for S003/S017/S024 completed to match. See `03` §2.

## R2D-F007 (INFORMATIONAL) — Ambiguous filename notation → **REMEDIATED**

Action: a-series range notation corrected to
`HaxialCompiler_a{15–22}_MSWin.zip` / `HaxialCompiler_a{15–17}_MSWin.zip`
(explicitly marked range notation) in R2 reports 05 and 07,
`SOURCE-MANIFEST.json`, `DUPLICATE-MAP.json`, and
`build_manifests.py`. 0-series hyphen spelling preserved.
Verified against the preserved directory listings.

## R2D-F008 (INFORMATIONAL) — Claim-relative classification → **REMEDIATED**

Action: `claim_relative_evidence_scope` added to R2C
`SOURCE-MANIFEST.json` (firsthand-asserted KDX design claims;
secondhand user reports; no KL/KRE/compiler evidence; claimed
affiliation distinguished from authenticated authorship) and a
matching note in R2C report 02. Admission recommendation
(SECONDARY CONTEXT ONLY), MODERATE confidence, and licensing
classification unchanged.

## Remaining requirements

- R2D-F002: owner retention decision (public metadata/hash/summary
  vs complete artifact) before/with the admission gate.
- All eight: independent R2F verification.
