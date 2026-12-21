# 05 — Cross-Document Regression Audit

Corpus-wide targeted review of the remediated research
(`00`–`16`): introductions, summaries, tables, inventories,
detail sections, examples, source entries, register entries,
coverage matrix, cross-references, counts, and evidence
classifications. Mechanical searches were combined with
semantic review; absence of a search string was not treated
as proof of a conceptual fix.

## 1. Summary-versus-detail consistency

**Defect found (R1C-F001):** `04` §3 Switch row (line 85)
contradicts the corrected `04` §7, `09` §5, `14` §3, and
`15` AM-50. The row states the switch body is not
documented and cites only S23; the detailed sections
correctly record S08's Multi-Value and Action Switch
examples. This is exactly the summary-vs-detail omission
pattern SUP-06 identified.

Other summary passages were checked:

- `00` §4 (`09` scope) says "`switch` (largely unwritten)"
  and `00` §5.7 notes the S08 "MORE INFO" marking. Read
  against `09` §5, these refer to semantics/heading, not
  to syntax evidence; they are imprecise shorthand, not
  false statements, and are recorded as observations, not
  findings.
- `16` §2 "Complete except `switch` (AM-50)" and `16`
  §1 S08 row: the S08 row is correct; the topic row is
  shorthand for AM-50 semantics, consistent with the
  detailed record.
- `01` S08 row: correct ("Switch heading … MORE INFO";
  multi-value/action as proposals).
- `16` S25 row residual gap says "`TBool` table anomaly
  (AM-31)". "Anomaly" is stale wording after F005
  (table-vs-prose tension, not an anomaly); informational
  only, grouped under R1C-F004's minor wording category
  in `06`'s notes — see §6 below. No historical claim
  depends on it.
- `14` §1 "not the capitalised generation of S02/S18":
  true as a contrast (S26 is lowercase), and `14` §3/§4
  correctly qualify S18 as mixed. No defect.
- `14` §2.4 points to `06` §7 "for the verification
  caveat": stale after R1B replaced the caveat with the
  recomputation (R1C-F003).

## 2. Source and ambiguity reference integrity

- Scripted check: every `AM-xx` cited in `00`–`16` is in
  AM-01…AM-63 and every `Sxx` is in S01…S26. No undefined
  or invented identifiers.
- Spot-verified corrected pointers: `06` §6 → `10` §7;
  `16` S02 → `08` §6; `01` S20 → AM-04; `01` S03 `@` TO
  DO → S25. F010 corrections all hold.
- One newly introduced wrong pointer: `00` §3 "See `15`
  §A accounting note" — the accounting statement is the
  preamble before §A; §A is "Corpus / provenance"
  (R1C-F004, informational).

## 3. Historical syntax consistency

- No unsupported chronology remains in `04` §2, `15`
  AM-05/§H.2, or dependent recommendations (see `03` §1).
- S18 is recorded as mixed in every topical location
  inspected (`01`, `04`, `14`, `15`, `16`).
- Switch: `default;` (S08) vs `default:` (S23), nested,
  multi-value, stacked, and range forms are consistently
  distinguished in detail sections; semantics remain
  open everywhere (AM-50). Proposals are not presented
  as implemented semantics.
- Lowercase/capitalised, `.`/`::`, `RText`/`TText`, KRE/
  newer reference models remain flagged as contradictions,
  not harmonised.

## 4. Evidence classification consistency

- No new evidence class was introduced. PARTIALLY
  DOCUMENTED does not appear as a class in the research
  (only in `00` §3's negation and in remediation
  records describing the audit's usage).
- PARTIALLY RESOLVED is used as a register disposition
  in `15` and explained in `00` §3. The residual mixing
  of dispositions into the Status column is R1C-F002.
- `MText.Set`: DOCUMENTED via S12 in `12`/`14`; S26
  usage remains EXAMPLE-SUPPORTED. Correct.
- AM-30 resolution is confined to the S24 example and
  the documented left-to-right rule; no grammar or
  precedence conclusion was promoted from it.
- Historical proposals (`switch` multi-value, `@`
  shortcut, `{ }` comment removal), obsolete material
  (S21 KRE, S20 subsets), and unfinished pages (S08
  Switch heading, S23, S19 creation) remain qualified
  as such; examples are not assumed compiled or executed.

## 5. Aggregate count consistency

Independently recomputed counts agree across `01`, `02`,
`12`, `15`, `16` (see `03` §6): MText 45 (46 items),
MArray 51 (53 items), MURL 38, S10 16 to-be-added /
24 of 47 present / 21 absent module pages, S22 588,
S12 265 data rows. No contradictory count was found in
the research corpus. The only count defect is the
register's non-exclusive "56 unresolved" (R1C-F002),
which is not a historical count.

## 6. Coverage matrix accuracy

`16` rows for S02, S03, S08, S12, S13, S14, S15, S16,
S18, S19 are corrected as claimed and agree with the
topical documents. `16` §3's verification claim is now
qualified (existence grep-verified; section pointers
re-verified in R1B). `16` §4 correctly states 21 absent
module pages by category. Two wording imprecisions
remain (S25 "`TBool` table anomaly"; topic row
"Complete except `switch`"), neither of which changes
a coverage conclusion.

## 7. Newly introduced regressions

No historical regression was introduced: no corrected
detailed passage reintroduces a stale claim, promotes
an evidence class, or resolves an open question by
inference. New defects are confined to (a) the
uncorrected `04` §3 summary row (pre-existing omission
surviving R1B, not a new error), (b) the F017
disposition label, (c) the `00` §3 §A pointer, and
(d) register-accounting presentation. See `06`.

## 8. Stale claims surviving R1B

Only those listed above: `04` §3 Switch row (R1C-F001),
`14` §2.4 "verification caveat" pointer (R1C-F003),
`16` S25 "table anomaly" wording (informational),
and the register accounting presentation (R1C-F002).
Mechanical stale-claim searches for "only switch",
"four cmd blocks", "lines 4–131", "~55", "42
signatures", "17 module pages", "dated example",
"prefer the newer", "PARTLY DOCUMENTED", "gloss
artefact" return no hits in the research corpus except
negations and remediation-record descriptions of the
original defects.
