# 06 — Consolidated Closure Findings

New findings discovered by the closure audit, grouped by
severity. Each finding gives stable identifier, severity,
related earlier findings, exact location at the audited
revision (`51a8408`), primary historical source, current
claim, actual evidence, discrepancy, consequences, and
recommended corrective action. No finding recommends a
change to the reference implementation; corrections are
documentation-only.

## Summary

| Severity | Count | IDs |
|---|---|---|
| CRITICAL | 0 | — |
| MAJOR | 0 | — |
| MINOR | 4 | R1C-F001, R1C-F002, R1C-F003, R1C-F005 |
| INFORMATIONAL | 1 | R1C-F004 |
| **Total new findings** | **5** | |

There are no OPEN or REGRESSION dispositions among the
28 mandatory inputs; the six PARTIALLY CLOSED inputs are
accounted for by the findings below. Genuine historical
uncertainties (60 distinct open questions) are not
research defects and are not findings.

---

## MINOR

### R1C-F001 — Residual switch summary-table omission (SUP-06)

- **Severity:** MINOR · **Related:** R1A-F002 (PARTIALLY CLOSED), R1B-SUP-06.
- **Affected:** `docs/research/04-syntax-and-grammar.md`, §3 section-constructs table, Switch row, **line 85** at `51a8408`.
- **Primary source:** S08 (`Flow Control.html`) Switch heading, Multi-Value Switch, Action Switch; S23 (`Translate.html`) switch example.
- **Current claim:** "Body **not documented** (S08 "MORE INFO"). S23 gives `switch … case … default: … eswitch;` and `case 300 .. 399;` range form."
- **Actual evidence:** S08's following sections give complete switch examples: nested switches, `switch a, b; case 1, 60;`, stacked `case` lines, and `default;` (no colon). S23 gives `default:` (colon) and the range case. The detailed `04` §7 (lines 175–182), `09` §5, `14` §3, and `15` AM-50 record all of this correctly.
- **Discrepancy:** the §3 row omits the S08 evidence and implies S23 is the sole switch-syntax source — the same defect F002 corrected in detail sections. It is a summary-vs-detail inconsistency, not a historical error in the detail text.
- **Consequences:** a reader using only §3 (or a grammar phase scanning the inventory table) would miss the `default;` variant, multi-value and stacked-case forms, and the S08/S23 discrepancy.
- **Recommended correction:** replace the row's Notes with a summary of both sources (S08 heading unwritten; Multi-Value/Action examples with `default;`, nested/multi-value/stacked; S23 `default:` and range case; semantics open, AM-50), cross-referencing §7. **Mandatory before Phase R1 acceptance** (see `07`).

### R1C-F002 — Non-exclusive ambiguity-register accounting (SUP-07)

- **Severity:** MINOR · **Related:** R1A-F012 (PARTIALLY CLOSED), R1B-SUP-02 (PARTIALLY CLOSED), R1B-SUP-07.
- **Affected:** `docs/research/15-ambiguity-register.md` header (lines 3–12) and §H.4; `docs/research/16-research-coverage-matrix.md` §4 (line 103); `docs/research/remediation/00` §3/§4, `01` (F012, SUP-02 rows), `02` §3, `03` §2, `04` §15 entry.
- **Primary source:** the register itself (63 Status rows); S19 for the AM-10/AM-54 merge.
- **Current claim:** "Unresolved: 56" (including AM-54) alongside "One entry, AM-54, is a sub-question merged into AM-10" and "60 (56 unresolved + 5 partially resolved − 1 merged duplicate)"; `remediation/02` §2 defines four mutually exclusive dispositions (Fully resolved / Partially resolved / Unresolved / Merged).
- **Actual evidence (independently recomputed):** 2 RESOLVED, 5 PARTIALLY RESOLVED, 56 by elimination — but one of the 56 is the merged AM-54. Exclusive accounting is 2 / 5 / 55 / 1 merged = 63 entries; distinct questions 62; distinct with residual openness 60. The derived totals are correct; the category presentation is not exclusive.
- **Discrepancy:** the "Unresolved" category as published includes a merged entry, contradicting the mutually-exclusive definition and making the accounting reproducible only by subtracting the merged entry after counting it. `15`'s header additionally claims the Status column "uses the evidence classes from `00` §3", although RESOLVED/PARTIALLY RESOLVED are dispositions, and AM-54's Status is UNDOCUMENTED rather than "Merged".
- **Consequences:** bookkeeping only; no historical conclusion depends on it, and AM-54 traceability is preserved. But F012/SUP-02 cannot be called fully closed while the register's own accounting contradicts its definition.
- **Recommended correction:** adopt the exclusive table (2 / 5 / 55 / 1) in `15` (header and §H.4), `16` §4, and the remediation records; state explicitly that AM-54's Status token is an evidence class (UNDOCUMENTED) while its disposition is Merged. **Mandatory before Phase R1 acceptance** (see `07`).

### R1C-F003 — R1A-F017 disposition mislabelled; stale `14` pointer

- **Severity:** MINOR · **Related:** R1A-F017 (PARTIALLY CLOSED).
- **Affected:** `docs/research/remediation/01-finding-disposition-matrix.md` (F017 row) and `remediation/00` §4, `remediation/05` (aggregate counts); `docs/research/14-historical-examples.md` §2.4 (line 83).
- **Primary source:** S26 `TestSomeArithmetic`; S25 truncating division.
- **Current claim:** F017 dispositioned **VERIFIED — NO CHANGE REQUIRED** ("no document change was justified"), with aggregate counts "20 REMEDIATED, 1 VERIFIED — NO CHANGE REQUIRED". `14` §2.4 directs the reader to `06` §7 "for the verification caveat".
- **Actual evidence:** the Git diff changes `06` §7 — the research caveat is replaced by the recomputation (`627562 / 107 = 5865`; `5865 − 1716 = 4149`). The recomputation is independently verified and correct (`03` §7). The change log correctly lists F017 under `06`.
- **Discrepancy:** the disposition label contradicts both the diff and the definition of VERIFIED — NO CHANGE REQUIRED in `remediation/01`. The `14` §2.4 pointer is stale: `06` §7 now contains the verification, not a caveat.
- **Consequences:** the historical conclusion is sound; the remediation accounting overstates the number of no-change dispositions by one (and understates remediated changes by one). Traceability of what R1B actually changed is weakened.
- **Recommended correction:** relabel F017 as REMEDIATED (the recomputation was added to the research) in `remediation/01`, `00` §4, and `05`, adjusting aggregate counts to 21 REMEDIATED for R1A findings; update `14` §2.4 to point to the recomputation in `06` §7. **Mandatory before Phase R1 acceptance** (see `07`).

### R1C-F005 — NA04 evidence incompletely traced into AM-41

- **Severity:** MINOR · **Related:** R1A-NA04 (R1A `04` §2); F012 register reconciliation.
- **Affected:** `docs/research/15-ambiguity-register.md`, AM-41 (line 75).
- **Primary source:** S07 (no `GetSize` unit stated), S24 (storage-method text sizes are bytes), S18 (`GetTargetSize` in bytes, "Same as `GetSize[TargetOf[p]]`"), S26 lines 250–257 (`MText.GetSize urlText, lastSlashOffset;` … `MText.Truncate urlText, lastSlashOffset;`).
- **Current claim:** AM-41 records S24 and S18 evidence, residual bytes-vs-characters for `GetSize` on text, and lists S26 among sources.
- **Actual evidence:** R1A NA04 identified the S26 `MText.GetSize` → `Truncate` offset usage as sharpening evidence. AM-41 does not describe that usage (nor S07's silence); the entry cites S26 without saying what S26 shows.
- **Discrepancy:** the unresolved question itself is preserved and not narrowed or resolved — the loss is one piece of identified evidence and its traceability, not the question.
- **Consequences:** a later phase tracing `GetSize`/`Truncate` units from the register alone would miss the S26 example; `14` §2.6 mentions `Truncate` without the preceding `GetSize`.
- **Recommended correction:** add to AM-41 (and optionally `14` §2.6) that S26 uses `MText.GetSize`'s result as a `Truncate` offset, noting this is module-command evidence distinct from the intrinsic `GetSize` function. **Mandatory before Phase R1 acceptance** as part of NA traceability (see `07`).

---

## INFORMATIONAL

### R1C-F004 — Minor navigational and wording imprecisions

- **Severity:** INFORMATIONAL · **Related:** R1B-SUP-05 (closed in substance).
- **Affected:**
  1. `docs/research/00-research-index.md` §3 (line 70): "See `15` §A accounting note" — the accounting statement is the preamble before §A ("Corpus / provenance"); the pointer is wrong.
  2. `docs/research/03-lexical-structure.md` §5.4 (line 210): "265 data rows (266 rows including the header row)" — the table has 283 `<tr>` total, including 17 separator rows; the phrasing is correct for data+header rows but omits the separator rows that explain the total.
  3. `docs/research/16-research-coverage-matrix.md` §1 S25 row (line 38): "`TBool` table anomaly (AM-31)" — stale wording after F005; AM-31 is a table-vs-prose tension, not an anomaly.
- **Discrepancy:** navigational/wording only; no historical conclusion is affected. These were introduced or left by R1B (items 1–2) or survived from the pre-R1B text (item 3).
- **Recommended correction:** point `00` §3 to the `15` header accounting statement; qualify `03` §5.4 as excluding 17 separator rows; replace "table anomaly" with "table-vs-prose tension" in `16`. **Owner disposition required; not blocking on its own** (see `07`).

---

## Classification of other matters (not findings)

- **Original findings remaining open:** none. All 21 R1A
  findings are closed or partially closed on minor
  documentation residuals only.
- **Defects introduced during remediation:** only the
  informational items in R1C-F004 (and the disposition
  label in R1C-F003, which is a misdescription of a
  correct change, not a historical regression).
- **Previously undiscovered defects:** R1C-F001 (surviving
  summary omission) and R1C-F005 (NA04 evidence loss)
  were not identified in R1A or in the R1B
  authorisation; R1C-F002 is SUP-07's subject.
- **Genuine historical uncertainties, not defects:** the
  60 distinct open questions in `15` (switch semantics,
  conversions, GC algorithm, missing pages, etc.).
  These are correctly preserved as open.
