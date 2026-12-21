# 07 — Residual Remediation Recommendations

Documentation corrections only. **No corrections have
been performed by this audit.** Each item states the
required correction, affected documents, primary evidence,
dependent claims to review, recommended verification
method, and whether it is mandatory before formal Phase
R1 acceptance. Residual remediation requires explicit
project-owner authorisation and independent re-verification
after application.

## R1C-F001 — `04` §3 Switch summary row

- **Required correction:** Rewrite the Switch row's Notes
  to record both sources: S08 heading unwritten, but
  Multi-Value Switch and Action Switch sections give
  examples (`default;` no colon, nested, multi-value,
  stacked cases) as proposal/pattern syntax; S23 gives
  `default:` (colon) and `case 300 .. 399;` range form;
  semantics open (AM-50). Cross-reference §7.
- **Affected documents:** `docs/research/04-syntax-and-grammar.md` §3 only.
- **Primary evidence:** S08 Switch / Multi-Value Switch /
  Action Switch; S23 switch example.
- **Dependent claims requiring review:** `04` §7 (already
  correct — use as source text); `09` §5; `15` AM-50.
  Confirm no other §3 row has the same summary-vs-detail
  defect.
- **Recommended verification:** re-read `04` §3 against
  `04` §7 and `09` §5; grep the research corpus for
  "Body **not documented**" and "only switch".
- **Mandatory before Phase R1 acceptance: YES** — residual
  of MAJOR finding R1A-F002.

## R1C-F002 — Exclusive register accounting

- **Required correction:** Adopt the exclusive accounting
  (2 fully resolved / 5 partially resolved / 55 unresolved
  / 1 merged = 63 entries; 62 distinct questions; 60 with
  residual openness) in `15` header and §H.4, `16` §4, and
  the remediation records (`00`, `01`, `02`, `03`, `04`).
  State that AM-54's Status token (UNDOCUMENTED) is an
  evidence class while its disposition is Merged, and
  correct `15`'s header claim that the Status column uses
  only evidence classes.
- **Affected documents:** `docs/research/15-ambiguity-register.md`,
  `docs/research/16-research-coverage-matrix.md`,
  `docs/research/remediation/00`–`04`.
- **Primary evidence:** the 63 Status rows of `15`;
  S19 (AM-10/AM-54).
- **Dependent claims requiring review:** every occurrence
  of "56 unresolved" and "60 distinct"; `remediation/02`
  §3 table and §5 summary; `02`'s claim that the method
  is reproducible from the Status column.
- **Recommended verification:** re-run a Status-token
  enumeration of `15` and confirm the exclusive table
  sums to 63 and the derived totals (62 / 60) still hold.
- **Mandatory before Phase R1 acceptance: YES** — residual
  of R1A-F012 and R1B-SUP-02.

## R1C-F003 — F017 disposition label and `14` §2.4 pointer

- **Required correction:** Relabel R1A-F017 as REMEDIATED
  (recomputation added to `06` §7) in `remediation/01`
  and adjust aggregate counts in `remediation/00` §4 and
  `remediation/05` (R1A: 21 REMEDIATED, 0 no-change).
  Update `14` §2.4 to point to the recomputation in
  `06` §7 instead of "the verification caveat".
- **Affected documents:** `docs/research/remediation/01-finding-disposition-matrix.md`,
  `remediation/00-remediation-summary.md`,
  `remediation/05-remediation-verdict.md`,
  `docs/research/14-historical-examples.md` §2.4.
- **Primary evidence:** S26 `TestSomeArithmetic`; S25
  truncating division; the R1B Git diff for `06` §7.
- **Dependent claims requiring review:** all aggregate
  disposition totals in `remediation/00` and
  `remediation/05`; `remediation/01`'s definition of
  VERIFIED — NO CHANGE REQUIRED (retain the definition;
  remove the misapplied instance).
- **Recommended verification:** diff the corrected
  records against `git diff d2a7323..51a8408 -- docs/research/06-expressions-and-operators.md`
  and confirm every "no change" disposition corresponds
  to an empty diff for its affected documents.
- **Mandatory before Phase R1 acceptance: YES** — closure
  accounting for F017 must match the diff.

## R1C-F005 — NA04 evidence in AM-41

- **Required correction:** Add to AM-41 that S26 uses
  `MText.GetSize`'s result as a `MText.Truncate` offset
  (lines 250–257) and that S07 does not state the unit;
  note the module-command evidence is distinct from the
  intrinsic `GetSize` function. Optionally mirror the
  `GetSize` line in `14` §2.6.
- **Affected documents:** `docs/research/15-ambiguity-register.md`
  (AM-41); optionally `docs/research/14-historical-examples.md` §2.6.
- **Primary evidence:** S26 lines 250–257; S07
  (Size/emptiness); S24; S18 `GetTargetSize`.
- **Dependent claims requiring review:** `06` §5
  (Size/emptiness) — confirm it does not assert a unit
  for `GetSize` on text.
- **Recommended verification:** trace NA04 (R1A `04` §2)
  through AM-41 against S07/S24/S18/S26.
- **Mandatory before Phase R1 acceptance: YES** — NA
  traceability was a required closure-audit input.

## R1C-F004 — Informational imprecisions (owner disposition)

- **Required correction (recommended, not blocking):**
  `00` §3: point to the `15` header accounting statement,
  not §A. `03` §5.4: qualify the count as excluding 17
  separator rows. `16` §1 S25 row: replace "`TBool` table
  anomaly" with "table-vs-prose tension".
- **Affected documents:** `00`, `03`, `16`.
- **Primary evidence:** `15` heading structure; S12 table
  (283 `<tr>`: 266 data/header + 17 separators); S25
  TBool cells/prose.
- **Dependent claims:** none.
- **Recommended verification:** read the three passages
  against their targets.
- **Mandatory before Phase R1 acceptance: NO** — owner
  may disposition as a minor wording cleanup, but it
  should be fixed in the same residual pass for
  consistency.

## If no residual remediation were required

Not applicable: residual remediation **is** required for
R1C-F001, F002, F003, and F005. No other residual
remediation is identified. In particular, no historical
question needs to be resolved, no canonical syntax
selected, and no research conclusion needs to be
reversed.
