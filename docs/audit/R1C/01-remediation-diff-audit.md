# 01 — Remediation Diff Audit

## 1. Actual committed changes since R1A

Audited diff: `git diff d2a7323d27e5cd4e0fd918823be9947fa66c1963..51a8408a84b77f1a1af64e9ad168d60659a851c7`
(22 files, 818 insertions, 135 deletions).

| Kind | Files |
|---|---|
| Modified research documents (16) | `00`, `01`, `02`, `03`, `04`, `05`, `06`, `07`, `08`, `09`, `10`, `12`, `13`, `14`, `15`, `16` |
| Added remediation documents (6) | `remediation/00`–`05` |
| Unchanged | `11-error-management.md`; all nine `docs/audit/R1A/` documents |
| Not present | No configuration, dependency, lockfile, source code, script, or other file was added or modified. |

The single commit `51a8408` contains exactly these changes.
The working tree was clean at commencement, so the committed
revision and the audited tree coincided.

## 2. Comparison against the R1B change log

`remediation/04-research-change-log.md` lists every modified
document and the finding(s) behind each change. I compared it
against the diff section by section.

- **Consistent:** all 16 modified documents are listed; `11`
  is correctly recorded as unmodified; every substantive
  research change I inspected (switch, chronology, counts,
  TBool, `MText.Set`, silent upgrading, `inc`, S18 mixed
  generations, S21 banner, S20 restriction, S12 count, S14
  §5.6, `#` inventory, register) is present in the diff and
  attributed to the finding the change log claims.
- **Discrepancy 1 (finding R1C-F003):** `remediation/01`
  dispositions R1A-F017 as **VERIFIED — NO CHANGE REQUIRED**,
  but the diff changes `06` §7 (research caveat replaced by
  the recomputation). The change log's `06` entry lists F017
  among the changes. The label contradicts both the diff and
  the disposition definition in `remediation/01` itself.
  The underlying recomputation is correct (`03` §7); the
  accounting label is not.
- **Discrepancy 2 (finding R1C-F002):** `remediation/04`
  records `15` accounting as "56 unresolved; AM-54 merged",
  which is the same non-exclusive presentation criticised in
  §7.2 of the closure authorisation and in `remediation/02`'s
  own mutually-exclusive definition. The change log does not
  claim an exclusive table was produced; the defect is in
  `15`/`02`, not a false statement in `04`.
- **Discrepancy 3 (finding R1C-F001):** `remediation/04`
  records `04` §7 and `09` §5 as the switch corrections. The
  diff confirms both, but also shows `04` §3's summary-table
  Switch row was left unchanged. The change log does not
  claim §3 was corrected, so this is an incomplete
  remediation, not a false change-log entry.
- No change in the diff was found that the change log fails
  to mention, and no change-log entry was found without a
  corresponding diff hunk.

## 3. Scope-compliance verification

- Documentation only: research documents and remediation
  records. No grammar, semantics, canonical-syntax selection,
  specification, architecture, implementation, dependency,
  or configuration work was introduced in the diff.
- `11-error-management.md` required no change and was not
  changed.
- No commit or push was made by this audit; R1B's own
  commit is the single audited change.
- **PASS** on scope compliance, subject to the accounting
  and summary defects above (which are documentation
  defects, not scope violations).

## 4. Audit-document integrity verification

`git diff d2a7323..HEAD -- docs/audit/R1A/` is **empty**:
all nine committed R1A audit documents are byte-identical
between the baseline and the R1B revision. Audit-internal
inconsistencies identified by R1B (AM-30 gloss characterisation,
60 vs 58–59 counts, 16 vs 17 module pages, F002 scope in
`07` §1) were recorded in `remediation/01` and superseded by
the remediation records, not by rewriting the audit. This
matches the R1B approach and is confirmed by the diff.
**PASS.**

## 5. Historical corpus integrity verification — limitation

No baseline SHA-256 (or other hash) record for
`~/Documents/GitHub/KL-old/ref/` exists in the `KL`
repository or in the R1A audit documents. I recorded
SHA-256 digests of all 26 `ref/` files at audit commencement
and found the `KL-old` working tree clean against its own
HEAD with uniform file timestamps, but I have **no
pre-R1B baseline against which to prove the corpus was
unchanged by R1B**. The R1B statements that the corpus was
verified by SHA-256 comparison (`remediation/00` §1,
`remediation/03` preamble, `remediation/05`) are therefore
**UNVERIFIABLE from available records** and are not relied
on in this audit. All primary-evidence conclusions in
`03` rest on direct inspection of the corpus as found, not
on the integrity claim. This is a limitation of the audit
record, not evidence that the corpus was modified: nothing
in the diff touches `KL-old`, and the corpus contents are
internally consistent with the R1A audit's findings.

## 6. Unexpected changes

None. Every diff hunk is a research-document correction or a
new remediation record attributable to a listed finding.
One newly introduced navigational slip was found in
`00` §3 (`15` §A reference; finding R1C-F004, informational)
and one counting-phrasing imprecision in `03` §5.4
(separator rows; same finding). Neither changes any
historical conclusion.

## 7. Conclusion

The R1B commit is exactly the remediation it claims to be
in scope and in the substance of its detailed corrections.
Its defects are residual: a stale summary-table row, a
non-exclusive register accounting, a mislabelled disposition,
and minor traceability slips — all documented as closure
findings in `06`.
