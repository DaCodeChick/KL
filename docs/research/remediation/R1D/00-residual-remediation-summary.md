# 00 — R1D Residual Remediation Summary

## 1. Phase purpose

Targeted residual remediation of the five findings from the
Phase R1C Independent Research Closure Audit (CONDITIONAL PASS
— RESIDUAL REMEDIATION REQUIRED), following R1B remediation.
This phase corrects only the authorized residual findings and
their dependent accounting/pointer statements. It does not
re-open historical research, resolve ambiguities, or begin
specification, architecture, or implementation work.

## 2. Starting state

- **Starting Git revision (KL):** `d7b7a2e5d72a55b19f6188a4d1ba4da279fde479`
  ("Add Phase R1C closure audit"), matching the authorized R1C
  baseline.
- **Working-tree status at commencement:** clean
  (`git status --short` empty). No pre-existing owner changes
  were present or interfered with.
- **R1C audit present:** all nine documents in `docs/audit/R1C/`
  confirmed before work began.
- **Historical corpus (KL-old):** HEAD
  `6920656aecd3507b6ae2127797e96c2664085f30`, working tree
  clean. A deterministic SHA-256 manifest of all 26 `ref/`
  files was generated before remediation
  (`historical-corpus-sha256.txt` in this directory) and
  recomputed after remediation; the two manifests match
  exactly. This establishes an integrity baseline for R1D and
  later phases only — no pre-R1B baseline exists, and none is
  claimed (per the R1C audit's disclosure).

## 3. Authorized scope

R1C-F001, F002, F003, F005 (mandatory MINOR) and all three
informational corrections in R1C-F004, plus dependent
accounting statements in the R1B remediation records and the
new R1D deliverables. R1A and R1C audit directories and the
historical corpus were not modified.

## 4. Findings addressed

| Finding | Severity | Final disposition |
|---|---|---|
| R1C-F001 | MINOR | REMEDIATED |
| R1C-F002 | MINOR | REMEDIATED |
| R1C-F003 | MINOR | REMEDIATED |
| R1C-F005 | MINOR | REMEDIATED |
| R1C-F004 | INFORMATIONAL | REMEDIATED (all three corrections) |

## 5. Summary of corrections

- **F001:** `04` §3 Switch row rewritten to summarize both
  sources (S08 heading unwritten; Multi-Value/Action Switch
  examples with `default;`, nested/multi-value/stacked;
  S23 `default:` and `case 300 .. 399;` range form; AM-50
  open; cross-reference to §7). Remaining §3 rows reviewed —
  no other summary-vs-detail omission found.
- **F002:** Exclusive register accounting adopted everywhere:
  2 fully resolved / 5 partially resolved / 55 unresolved /
  1 merged = 63 entries; 62 distinct questions; 60 with
  residual openness. Evidence-class vs disposition
  distinction stated in `15`; AM-54 retained with evidence
  class UNDOCUMENTED and disposition Merged.
- **F003:** R1A-F017 relabelled REMEDIATED in the R1B
  disposition records; totals corrected to R1A 21 REMEDIATED
  / 0 VERIFIED — NO CHANGE REQUIRED and aggregate 24 / 0 / 2.
  `14` §2.4 now points to the `06` §7 recomputation.
- **F005:** AM-41 now records S26's `MText.GetSize` →
  `MText.Truncate` offset usage (lines 250–257) as
  module-command evidence distinct from intrinsic `GetSize`,
  and S07's silence on the unit; `14` §2.6 mirrors the
  `GetSize` line. AM-41 remains partially resolved.
- **F004:** `00` §3 pointer corrected to the `15` header
  accounting statement; `03` §5.4 now states 265 data rows +
  1 header + 17 separator rows = 283 total; `16` S25 row
  "table anomaly" → "table-vs-prose tension".

## 6. Final disposition totals

- **R1D findings:** 5 REMEDIATED, 0 PARTIALLY REMEDIATED,
  0 DEFERRED WITH JUSTIFICATION, 0 BLOCKED.
- **Corrected R1B accounting (as amended by R1D):** R1A
  findings 21 REMEDIATED / 0 VERIFIED — NO CHANGE REQUIRED;
  all 26 R1B inputs 24 REMEDIATED / 0 VERIFIED — NO CHANGE
  REQUIRED / 2 AUDIT FINDING CORRECTED.
- **Ambiguity register (exclusive):** 2 / 5 / 55 / 1 merged
  = 63 entries; 62 distinct questions; 60 with residual
  openness.

## 7. Remaining blockers

None. Genuine historical uncertainties (60 distinct open
questions) remain open by design and are not blockers for
this documentation remediation; they require missing primary
sources or future owner decisions, not further R1D work.
