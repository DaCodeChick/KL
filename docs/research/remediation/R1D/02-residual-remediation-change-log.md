# 02 — Residual Remediation Change Log (R1D)

Every modified existing document is recorded. Corrections to
R1B remediation records are marked as such: they amend the R1B
records to reflect R1C findings and R1D corrections; they do
not rewrite R1B history (the R1C-F003 provenance note in
`remediation/01` states the original mislabelling explicitly).
No audit document (`docs/audit/R1A/`, `docs/audit/R1C/`) and
no historical corpus file was modified.

## Substantive historical-evidence additions

### `docs/research/15-ambiguity-register.md` — R1C-F005, R1C-F002

- **AM-41 (F005, substantive):** original — S24/S18 byte
  evidence only, S26 listed without content. Corrected —
  S26 lines 250–257 `MText.GetSize` → `MText.Truncate`
  offset usage recorded as module-command evidence distinct
  from intrinsic `GetSize`; S07's silence on the unit
  recorded. Evidence: S26, S07, S24, S18. AM-41 remains
  PARTIALLY RESOLVED; no unit inferred.
- **Header accounting (F002, accounting):** original —
  "Unresolved: 56" (including merged AM-54) and '"Status"
  uses the evidence classes'. Corrected — exclusive table
  2 / 5 / 55 / 1 merged = 63; evidence-class vs disposition
  distinction stated. Evidence: 63 Status rows re-enumerated.
- **AM-54 row (F002, accounting):** original — Status
  "**UNDOCUMENTED** — counted under AM-10". Corrected —
  "**UNDOCUMENTED** (evidence class) — disposition:
  **Merged** into AM-10". Entry retained, traceable.

### `docs/research/14-historical-examples.md` — R1C-F005, R1C-F003

- **§2.6 (F005, substantive):** original — only
  `MText.Truncate urlText, lastSlashOffset;` mentioned.
  Corrected — preceding `MText.GetSize` recording in each
  iteration added, with module-command-only qualification.
  Evidence: S26 lines 250–257.
- **§2.4 (F003, navigation):** original — "`06` §7 for the
  verification caveat". Corrected — "`06` §7 for the
  independently recomputed verification (4149)". Evidence:
  R1B diff for `06` §7; S26/S25 recomputation.

### `docs/research/04-syntax-and-grammar.md` — R1C-F001

- **§3 Switch row (substantive summary):** original —
  "Body **not documented** … S23 gives …". Corrected —
  both sources summarized (S08 heading unwritten;
  Multi-Value/Action examples, `default;`, nested/
  multi-value/stacked; S23 `default:` and range case;
  AM-50 open; see §7). Evidence: S08, S23.

## Accounting, navigation, and wording corrections

### `docs/research/00-research-index.md` — R1C-F004-A

- §3: "See `15` §A accounting note" → "See the accounting
  statement at the head of `15` (preamble, before §A)".

### `docs/research/03-lexical-structure.md` — R1C-F004-B

- §5.4: "265 data rows (266 rows including the header row)"
  → "265 data rows (1 header row + 265 data rows + 17
  separator rows = 283 HTML table rows in total)".
  Evidence: S12 table row parse.

### `docs/research/16-research-coverage-matrix.md` — R1C-F002, R1C-F004-C

- §4: register accounting restated exclusively (2/5/55/1;
  62 distinct; 60 residual openness).
- §1 S25 row: "`TBool` table anomaly" → "`TBool`
  table-vs-prose tension (AM-31)".

### `docs/research/remediation/00-remediation-summary.md` — R1C-F002, R1C-F003 (R1B record correction)

- §3: register-accounting bullet restated exclusively.
- §4: INFORMATIONAL row REMEDIATED (6); totals 24
  REMEDIATED / 0 VERIFIED — NO CHANGE REQUIRED /
  2 AUDIT FINDING CORRECTED.

### `docs/research/remediation/01-finding-disposition-matrix.md` — R1C-F002, R1C-F003 (R1B record correction)

- F017 row: VERIFIED — NO CHANGE REQUIRED → REMEDIATED,
  with provenance note. SUP-02 row: accounting restated
  exclusively (55 unresolved + 1 merged).

### `docs/research/remediation/02-ambiguity-register-reconciliation.md` — R1C-F002 (R1B record correction)

- §2: methodology corrected (Status token + AM-54 merge
  rule). §3: Unresolved 56 → 55, Merged row added.
  §5: residual-openness formula restated (55 + 5).

### `docs/research/remediation/03-cross-document-consistency-report.md` — R1C-F002 (R1B record correction)

- §2: register-accounting recomputation restated
  exclusively.

### `docs/research/remediation/04-research-change-log.md` — R1C-F002 (R1B record correction)

- `15` entry: accounting summary restated exclusively.

### `docs/research/remediation/05-remediation-verdict.md` — R1C-F003 (R1B record correction)

- Basis: "20 REMEDIATED, 1 VERIFIED — NO CHANGE REQUIRED
  (F017)" → "21 REMEDIATED, 0 VERIFIED — NO CHANGE
  REQUIRED (F017 relabelled by R1C-F003/R1D)".
