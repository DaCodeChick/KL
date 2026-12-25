# 02 — Ambiguity Register Reconciliation

## 1. Original counts (as committed at R1A baseline)

- Entries: AM-01…AM-62 (62).
- Open: 61 (all except AM-01, resolved by owner authority).
- The register's own §H.4 contradicted the header by treating
  AM-19 and AM-38 as "not open questions"; the audit's assessments
  (`04`) stated 60 of 62 genuinely open and suggested 58–59 after
  treating AM-19/AM-30/AM-38 as evidence-status notes.

## 2. Counting methodology (R1B)

Every entry is assigned exactly one of the four mutually exclusive
resolution dispositions below. The disposition is derived from the
Status token of the updated `15` (RESOLVED / PARTIALLY RESOLVED /
any other token) plus the single merge rule for AM-54, whose
Status token records its evidence class (UNDOCUMENTED) while its
disposition is Merged:

- **Fully resolved** — the question is answered by primary
  evidence or by owner authority.
- **Partially resolved** — part of the question is documented and
  the residual part remains open. Partial evidence is labelled at
  sub-claim level in topical documents (DOCUMENTED / UNDOCUMENTED /
  AMBIGUOUS); PARTIALLY RESOLVED is a register disposition, not an
  evidence class (`00` §3 rule, SUP-05).
- **Unresolved** — no part of the question is answered by primary
  evidence, or evidence is contradictory/inferential only.
- **Merged** — an entry retained for identifier/history continuity
  whose question is counted under another entry; it is not a
  distinct question and is not double-counted.

Deferred questions are not counted separately: every unresolved or
partially resolved entry is implicitly deferred to a later
specification/reconstruction phase (or to recovery of missing
primary sources). "Deferred" is therefore a scheduling statement,
not a disposition category, and no entry was closed by deferral.

## 3. Revised counts

| Disposition | Entries |
|---|---|
| Fully resolved | **2** — AM-01 (owner authority), AM-30 (primary evidence) |
| Partially resolved | **5** — AM-19, AM-24, AM-31, AM-36, AM-41 |
| Unresolved | **55** — all others except the merged entry, including AM-38 (INFERRED by omission) |
| Merged | **1** — AM-54, merged into AM-10 (evidence class UNDOCUMENTED; disposition Merged) |
| **Total entries** | **63** (AM-01…AM-63; AM-63 added for `inc`, R1A-F013) |

Derived totals:

- Distinct historical questions: **62** (63 entries − 1 merged
  duplicate, AM-54 → AM-10).
- Distinct questions with residual openness: **60**
  (55 exclusive unresolved + 5 partially resolved).
- This reconciles the audit's two figures: "60 of 62 genuinely
  open" was correct at the *distinct-question* level before AM-63
  was added; the audit's "58–59" suggestion conflated
  evidence-status notes (AM-19, AM-38) with resolutions — AM-19 is
  only partially resolved and AM-38 remains an inference, so neither
  may be subtracted.

## 4. Every changed ambiguity entry

| ID | Previous classification | Revised classification | Supporting evidence | Justification |
|---|---|---|---|---|
| AM-01 | RESOLVED (owner) | RESOLVED (unchanged) | Owner confirmation 2026-12-20 | Preserved; not reopened |
| AM-30 | AMBIGUOUS (gloss artefact) | **RESOLVED** | S24 three forms, all meaning 18; S07/S17 left-to-right | Supervisor SUP-01: forms equivalent in their respective contexts; C++ parentheses preserve KL order |
| AM-31 | CONTRADICTORY (cell "10") | **PARTIALLY RESOLVED** | S25 table cells `1\|0\|1`; S25 Booleans prose | F005: "10" was extraction concatenation; table value and prose qualification both documented, effective size open |
| AM-36 | AMBIGUOUS | **PARTIALLY RESOLVED** | S25: upgraded `TUInt8` "with 32-bit overflow checking" | F009: upgraded-width checking documented; non-upgrade case open |
| AM-19 | DOCUMENTED in examples; general rule AMBIGUOUS | **PARTIALLY RESOLVED** | S11/S07/S25 examples | F012/SUP-02: examples documented, general tokenisation open |
| AM-24 | AMBIGUOUS (case-sensitive?) | **PARTIALLY RESOLVED** | S25, S08, S07 full/shortcut pairs | F019: pairs documented; alias mechanism open |
| AM-41 | PARTLY DOCUMENTED | **PARTIALLY RESOLVED** | S24 (storage text sizes = bytes); S18 (`GetTargetSize` bytes) | SUP-05 granular labelling; `GetSize` on text and applicability remain open |
| AM-50 | UNDOCUMENTED / PROPOSED | UNDOCUMENTED / PROPOSED (extended) | S08 Multi-Value/Action Switch; S23 | F002: syntax now recorded in two differing forms; semantics still open |
| AM-05 | CONTRADICTORY / AMBIGUOUS | CONTRADICTORY / AMBIGUOUS (extended) | S18 mixed page; S26 undated | F001/F008: within-page coexistence added; chronology explicitly not established |
| AM-54 | UNDOCUMENTED | **Merged into AM-10** | S19 | F012: sub-question of AM-10; retained for history, not double-counted |
| AM-10 | UNDOCUMENTED | UNDOCUMENTED (extended) | S19 | Now explicitly includes AM-54's `UnchangingSize`/unnullable-ref sub-question |
| AM-62 | UNDOCUMENTED (lost evidence) | UNDOCUMENTED (narrowed) | S17; Wayback asset analysis | F020: narrowed to the one original image |
| AM-63 | — (new) | UNDOCUMENTED | S06 `inc`; S25 `Increment`/`incr` | F013: third spelling; alias vs example error open |

All other entries (AM-02…AM-29, AM-32…AM-35, AM-37…AM-49,
AM-51…AM-53, AM-55…AM-61) retain their classifications; the audit's
per-entry verdicts for them were confirmed and no change was
justified.

## 5. Remaining open questions

60 distinct questions retain residual openness (55 exclusive
unresolved entries + 5 partially resolved; AM-54 counted under
AM-10). The
largest groups: missing primary sources (Function Implementations,
Configurations, 21 module pages, 588 HCLibDoc detail pages — AM-09,
AM-14, AM-56, AM-60, AM-61, AM-08); generation contradictions
(AM-03, AM-05, AM-06, AM-07); undocumented semantics (AM-13, AM-35,
AM-39, AM-40, AM-48, AM-50, AM-52, AM-55). These remain explicitly
unresolved in `15`; remediation closed none of them by invention.
