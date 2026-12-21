# 04 — Ambiguity Register Closure Audit

## 1. Independently recomputed register counts

Method: parsed every `| AM-xx | … |` row in
`docs/research/15-ambiguity-register.md` (script in
`/tmp/r1c-audit/count_register.py`). All 63 identifiers
AM-01…AM-63 are present exactly once (file order is by
register section, not numeric order).

Classification by the leading Status token:

| Status token | Entries |
|---|---|
| `**RESOLVED**` | 2 — AM-01 (owner authority), AM-30 (primary evidence) |
| `**PARTIALLY RESOLVED**` | 5 — AM-19, AM-24, AM-31, AM-36, AM-41 |
| All other Status tokens (UNDOCUMENTED / AMBIGUOUS / CONTRADICTORY / INFERRED / PROPOSED, incl. AM-54) | 56 |

Derived totals:

- **Distinct historical questions: 62** (63 entries − 1 merged duplicate, AM-54 → AM-10).
- **Distinct questions with residual openness: 60**
  (62 − 2 fully resolved = 60; equivalently 55 exclusive
  unresolved distinct + 5 partially resolved = 60).

The published figures "63 entries; 2 fully resolved;
5 partially resolved; 56 unresolved; 62 distinct; 60
with residual openness" are therefore **arithmetically
correct as derived totals**, but the category "56
unresolved" is **not exclusive**: it includes AM-54,
whose disposition is "Merged into AM-10". A consistent
exclusive accounting, independently derived here, is:

| Disposition | Entries |
|---|---|
| Fully resolved | 2 |
| Partially resolved | 5 |
| Unresolved | **55** |
| Merged | **1** (AM-54) |
| **Total entries** | **63** |
| Distinct questions | 62 |
| Distinct with residual openness | 60 |

No document in `docs/research/` or `docs/research/remediation/`
presents this exclusive form. `remediation/02` §2 defines
exactly these four mutually exclusive dispositions and
then, in §3, lists "Unresolved: 56 — all others, including
… AM-54 (merged)" — contradicting its own definition.
The same non-exclusive 56 appears in `15` (header,
§H.4 accounting context), `16` §4, `remediation/00` §3/§4,
`remediation/01` (SUP-02, F012), `remediation/03` §2,
and `remediation/04` §15 entry. **Finding R1C-F002.**

## 2. AM-54 merge verification

- AM-54's question (`UnchangingSize` / unnullable-ref
  attributes at record-instance creation) is preserved
  verbatim in the retained AM-54 row, marked "**Merged
  into AM-10** (retained for history)", Status
  UNDOCUMENTED, "counted under AM-10, not as a distinct
  question".
- AM-10 now explicitly includes the sub-question.
- AM-54 was not deleted; its traceability is preserved.
- **The merge itself is verified.** The defect is only
  the accounting presentation that simultaneously counts
  AM-54 inside "56 unresolved" and as a merged duplicate
  (R1C-F002). AM-54 does not carry a "Merged" Status
  token, so the merge is unambiguous in prose but not
  machine-reproducible from the Status column alone.

## 3. AM-30 resolution verification

Verified in `03` §3. AM-30 is RESOLVED on primary
evidence (S24 three forms; S07/S17 left-to-right). The
resolution does not resolve AM-29, AM-37, or AM-40.
**Closed.**

## 4. Partially resolved entry verification

| Entry | Partial evidence verified | Residual correctly open |
|---|---|---|
| AM-19 | Sign/operator whitespace documented in examples (S11/S07/S25) | General tokenisation, `++`/`--`/`**` interaction |
| AM-24 | Full/shortcut pairs documented (S25, S08, S07) | Distinct names vs case-insensitive aliases |
| AM-31 | Table size 1/min 0/max 1 and prose "not precisely defined" both documented | Effective size without `TBool8` |
| AM-36 | Upgraded-width 32-bit checking documented (S25) | Non-upgraded / other widths |
| AM-41 | Storage-method text sizes in bytes (S24); `GetTargetSize` in bytes (S18) | `GetSize` on text bytes vs characters; applicability |

All five use PARTIALLY RESOLVED as a register disposition
with granular evidence classes at sub-claim level, per
`00` §3. **Verified.** AM-38 remains correctly treated
as an INFERRED determination by omission (unresolved as
a historical question), not as documentation.

## 5. Evidence-class vs disposition consistency

`00` §3 correctly defines PARTIALLY RESOLVED as a
disposition, not an evidence class, and no new class
was introduced. However, `15`'s header still states
'"Status" uses the evidence classes from `00` §3' —
which is false for the seven RESOLVED / PARTIALLY
RESOLVED rows, whose Status tokens are dispositions.
`remediation/02` §2 similarly claims every entry is
assigned a disposition "from the Status column", but
the Status column for unresolved entries gives evidence
classes (UNDOCUMENTED, AMBIGUOUS, …), not the
disposition "Unresolved". The mapping is implicit and
reproducible only by elimination, as in §1 above. This
is part of R1C-F002.

## 6. NA01–NA04 traceability verification

| Mapping | Verdict | Evidence |
|---|---|---|
| **NA01 → AM-50 extension** | **Preserved** | AM-50 now records S08 `default;` / stacked cases and S23 `default:` / range cases; residual fall-through vs grouping, `default` required, expression values, exclusivity. Matches R1A `04` §2 NA01. |
| **NA02 → AM-63** | **Preserved** | New AM-63: S06 `inc retryCount;` vs S25 `Increment`/`incr` only; third spelling or example error. Matches NA02. |
| **NA03 → AM-05 extension** | **Preserved** | AM-05 now cites S18's mixed page (`cmd Test1` alongside capitalised forms), aliases/revisions/canonical open, no chronology. Matches NA03. |
| **NA04 → AM-41 extension** | **Partially preserved** | AM-41 retains the bytes-vs-characters question, adds S18 `GetTargetSize` evidence, and lists S26 among sources. It does **not** record the NA04 sharpening evidence that S26 uses `MText.GetSize`'s result as a `Truncate` offset (S26 lines 250–257), nor explicitly that S07 does not state the unit. The unresolved question is not narrowed or resolved, but one piece of identified evidence is lost from the entry. See R1C-F005. |

No NA question was silently narrowed, discarded, or
prematurely resolved. NA04 is the only incomplete
mapping.

## 7. Improperly resolved or omitted questions

None found. No entry other than AM-01 (owner authority)
and AM-30 (primary evidence) is marked resolved, and
every other entry retains an open residual. AM-54 is
retained, not deleted. The register's 60 distinct open
questions are genuine historical gaps, not research
defects.

## 8. Remaining accounting inconsistencies

1. Non-exclusive "56 unresolved" including merged AM-54
   (R1C-F002) — present in `15`, `16`, and five
   remediation documents.
2. Status column mixing evidence classes and dispositions
   under a header claiming evidence classes only
   (R1C-F002).
3. `15` §H.4 correctly states the five partially resolved
   entries and AM-30/AM-38 treatment; its reconciliation
   with the header accounting depends on the same
   non-exclusive formula. Once the exclusive table in §1
   is adopted, §H.4 needs no further change.
