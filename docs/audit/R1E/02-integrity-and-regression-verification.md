# 02 — Integrity and Regression Verification (Phase R1E)

## 1. Historical corpus enumeration and SHA-256 verification

- Independently enumerated `~/Documents/GitHub/KL-old/ref/`:
  **26 files** (25 HTML documents plus
  `examples/ExampleProgram.kl`).
- Every file was hashed with SHA-256 and compared against
  `docs/research/remediation/R1D/historical-corpus-sha256.txt`
  (paths prefixed `ref/`): **all 26 hashes match**.
- The R1D manifest is therefore verified from the current
  working tree. This establishes integrity from the R1D baseline
  onward only; no claim is made that pre-R1B corpus integrity has
  been independently established (no such baseline exists).

## 2. R1D and Markdown mirror source manifests

- `docs/reference/SOURCE-SHA256.txt` also contains 26 entries
  (paths without the `ref/` prefix; `examples/ExampleProgram.kl`
  included).
- Normalising the R1D manifest's `ref/` prefix, the two manifests
  are **identical hash-for-hash for all 26 sources**.
- Independently hashing the actual KL-old files reproduced the
  R1D manifest exactly (see §1).

## 3. Markdown mirror verification

From the KL repository root:

```sh
python3 docs/reference/tools/convert_ref.py --verify
# Verify OK: 26 sources, 26 up-to-date
```

Exit status 0. `git status` was empty both before and after the
run, confirming the command was write-free. No regeneration
(full or incremental) was invoked.

## 4. Verbatim KL example

- `docs/reference/examples/ExampleProgram.kl` compared
  byte-for-byte with `KL-old/ref/examples/ExampleProgram.kl`
  (`cmp`): **identical**.
- Its SHA-256 (`8c2bc128…bf16a2bb`) matches the entry in both
  `SOURCE-SHA256.txt` and `MARKDOWN-SHA256.txt`.
- All 26 entries in `MARKDOWN-SHA256.txt` were independently
  re-hashed and match the generated files on disk.

## 5. Conversion-sensitive spot checks

- **MText command/parameter boundaries:** `docs/reference/MText.md`
  preserves `Set` and `inDstTxt, inSrcTxt` as separate spans
  (e.g. the TOC entry `**Set** *inDstTxt, inSrcTxt*`); no
  malformed `SetinDstTxt` occurs anywhere in `docs/reference/`
  (the converter's own test asserts its absence). The previously
  corrected concatenation defect does not recur.
- **S25 TBool cells:** the mirror preserves the separate cells
  `TBool | bool | 1 | 0 | 1` (and `TBool8 | bool8 | 8 (1) | 0 |
  255`), matching the original HTML row-for-row.
- **S08/S23 switch distinctions:** the mirror preserves S08's
  `**** MORE INFO TO BE WRITTEN ****`, `default;` (no colon),
  nested/multi-value/stacked examples, and S23's `default:`
  (colon) and `case 300 .. 399;`. Both were verified against the
  original HTML during the F001 check.
- **S26 arithmetic and text-processing passages:** the mirror's
  `ExampleProgram.kl` is byte-identical (§4), including the
  `TestSomeArithmetic` lines and `MText.GetSize`/`MText.Truncate`
  at lines 250/257.

These checks establish only that the mirror is suitable for this
targeted verification. No comprehensive converter audit was
performed, and no mirror discrepancy was discovered.

## 6. Historical repository revision and status

- KL-old HEAD: `6920656aecd3507b6ae2127797e96c2664085f30`
  ("stubs"), matching the stated baseline.
- KL-old working tree: clean (`## main...origin/main`, no entries).
- KL-old was not modified, and its Git state was not changed.

## 7. R1D committed diff inventory

`git diff --name-status d7b7a2e… ca80171…` gives exactly
**18 files**:

- 6 existing historical research documents modified:
  `00`, `03`, `04`, `14`, `15`, `16`.
- 6 existing R1B remediation records modified:
  `remediation/00`–`05`.
- 5 new R1D Markdown reports: `remediation/R1D/00`–`04`.
- 1 new manifest: `remediation/R1D/historical-corpus-sha256.txt`.

This matches the reported inventory exactly. All 18 paths are
under `docs/research/`. `git diff --check` on the range passes.
The full diff was reviewed: every hunk is a correction required
by one of the five R1C findings or a dependent accounting/pointer
statement, as logged in R1D `02`. No implementation files,
dependencies, lockfiles, or configuration were introduced; no
historical conclusion was reversed; no ambiguity was resolved;
no canonical syntax was selected; and the correction provenance
of the amended R1B records is preserved (notably the F017
mislabelling note in `remediation/01`).

## 8. Markdown mirror commit scope

`git show --stat 55f463b…` (parent `ca80171…`) adds
`docs/reference/` (35 files including `tools/convert_ref.py`,
`tools/test_convert_ref.py`, manifests, and the verbatim example),
`AGENTS.md`, and a two-line `__pycache__/` addition to `.gitignore`.
**No file under `docs/research/` or `docs/audit/` was added,
modified, or deleted** by the mirror commit. The mirror commit is
therefore not conflated with the R1D remediation diff, and the
mirror did not modify any historical research conclusion.

## 9. Historical audit integrity

- `git diff --name-only d7b7a2e… ca80171… -- docs/audit/` is
  empty: **R1A and R1C audit records are unchanged** by R1D.
- Within the R1D range, audit directories appear in no diff hunk.
- The R1B remediation records were amended only where R1C
  findings required it, with provenance notes retained.

## 10. Independently recomputed ambiguity-register accounting

Parsed every `| AM-xx |` row of `docs/research/15-ambiguity-register.md`
(63 rows; AM-01…AM-63 each exactly once, no duplicates):

| Disposition | Count | Entries |
|---|---:|---|
| Fully resolved | 2 | AM-01, AM-30 |
| Partially resolved | 5 | AM-19, AM-24, AM-31, AM-36, AM-41 |
| Unresolved (exclusive) | 55 | All other entries except AM-54 |
| Merged | 1 | AM-54 → AM-10 |
| **Total entries** | **63** | |
| Distinct historical questions | 62 | 63 − 1 merged |
| Distinct with residual openness | 60 | 55 unresolved + 5 partially resolved |

Status-token distribution (evidence classes for most entries):
UNDOCUMENTED 41, AMBIGUOUS 7, PARTIALLY RESOLVED 5, CONTRADICTORY 3,
RESOLVED 2, plus compound tokens (CONTRADICTORY / AMBIGUOUS ×2,
UNDOCUMENTED / PROPOSED ×1, AMBIGUOUS / SUPERSEDED ×1, INFERRED ×1).
AM-54's token is UNDOCUMENTED (evidence class) with disposition
Merged, stated explicitly in both its row and the header. The
exclusive totals in `15` (header and §H.4), `16` §4, and the six
R1B remediation records all agree with this recomputation. The
expected accounting from the R1E brief is reproduced exactly.

## 11. Independently recomputed remediation disposition accounting

Parsed the final disposition of all 26 rows of
`docs/research/remediation/01-finding-disposition-matrix.md`:

| Group | REMEDIATED | AUDIT FINDING CORRECTED | VERIFIED — NO CHANGE REQUIRED |
|---|---:|---:|---:|
| R1A findings (21) | 21 | 0 | 0 |
| R1B-SUP-01…05 (5) | 3 | 2 | 0 |
| **Aggregate (26)** | **24** | **2** | **0** |

The only two remaining occurrences of "VERIFIED — NO CHANGE
REQUIRED" in that file are the disposition definition and the
F017 provenance note recording the original mislabelling. These
totals agree with `remediation/00` §4 and `remediation/05`.
The R1B Git diff for `06` independently confirms that F017
changed `06` §7 (see `01`, R1C-F003).

## 12. NA01–NA04 traceability

| Mapping | Verification |
|---|---|
| NA01 → AM-50 | AM-50 records S08 `default;`/stacked cases and S23 `default:`/range cases; residual fall-through, `default` requirement, expression values, exclusivity open |
| NA02 → AM-63 | AM-63 records S06 `inc retryCount;` vs S25 `Increment`/`incr` only |
| NA03 → AM-05 | AM-05 records S18's mixed capitalised/lowercase page; no chronology |
| NA04 → AM-41 | AM-41 now records S26 lines 250–257 `MText.GetSize` → `MText.Truncate` module-command evidence, S07's silence on the unit, S18 `GetTargetSize` bytes, S24 storage-method bytes; remains PARTIALLY RESOLVED |

`remediation/03` records the same four mappings. No NA question
was discarded, narrowed, or prematurely resolved.

## 13. Targeted regression results

Checked against the R1D diff and the affected passages:

- Historical evidence representation: switch, TBool, S12 counts,
  arithmetic, and GetSize evidence all verified against original
  HTML (see `01`).
- Proposals remain qualified: Multi-Value Switch ("proposed"),
  Action Switch (pattern), AM-50 UNDOCUMENTED / PROPOSED.
- Obsolete/unfinished material remains marked: S23 unfinished
  page, S08 unwritten heading, AM-50 semantics open.
- No syntax-generation chronology was invented; `default;` and
  `default:` remain contradictory and unresolved.
- No evidence classification was promoted: AM-41, AM-31, AM-50
  keep their dispositions; no new evidence class was introduced.
- No unresolved semantics were established; summaries agree with
  their detail sections (`04` §3 ↔ §7; `16` §4 ↔ `15` header;
  `remediation/00` §4 ↔ `01` matrix); updated cross-references
  (`00` §3 → `15` preamble; `14` §2.4 → `06` §7; `04` §3 → §7)
  point to the correct sections.
- Stale-statement searches over current research and remediation
  text found no residual "Body **not documented**", "only
  switch", "verification caveat", "table anomaly", "§A accounting",
  or "56 unresolved" claims (occurrences in R1D records and audit
  documents describe the superseded defects historically).
- No regression affecting any of the 22 previously closed inputs
  was introduced by the R1D diff.

## 14. Verification limitations

- Corpus integrity is established only from the R1D baseline
  forward; pre-R1B integrity cannot be independently established
  (no baseline existed).
- Historical examples were not executed; arithmetic verification
  rests on documented evaluation rules and recomputation.
- The regression pass was targeted to the R1D changes and the
  five findings, not a second full claim-by-claim audit of
  uncorrected passages.
- The mirror was spot-checked for the conversion-sensitive
  passages relevant to R1E, not comprehensively re-audited.
