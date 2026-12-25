# 03 — Cross-Document Consistency Report

Verification performed by script (temporary, in `/tmp`, outside both
repositories) plus manual re-reading of every modified passage.
Baseline: commit `d2a7323`. Corpus and audit verified unchanged
after remediation (SHA-256 comparison of all 26 corpus files;
`git diff -- docs/audit/` empty).

## 1. Source identifiers — PASS

- S01–S26 defined in `01` §2 (26 rows); all 26 cited somewhere in
  the research corpus; no undefined or invented S-IDs.
- Per-file provenance (URLs, capture dates, sizes) was not altered
  and was confirmed by the audit; R1B changed only
  characterisations (S03, S08, S13, S16, S18, S20 rows).

## 2. Ambiguity identifiers — PASS

- AM-01…AM-63 defined in `15` (63 register rows); all 63 cited
  elsewhere; no undefined AM-IDs. AM-63 added (R1A-F013);
  AM-54 retained as merged entry, not deleted.
- Register accounting recomputed (exclusive dispositions;
  Status tokens plus the AM-54 merge rule): 2 fully resolved,
  5 partially resolved, 55 unresolved, 1 merged (see `02`).
- No AM entry was removed; the audit's R1A-NA01…NA04 were
  dispositioned as: NA01 → AM-50 extension, NA02 → new AM-63,
  NA03 → AM-05 extension, NA04 → AM-41 extension.

## 3. Internal cross-references — PASS (after correction)

- The five R1A-F010 slips were fixed (`01` S03/S08/S20, `16`
  S02/S03, `06` §6 → `10` §7).
- Section references in modified passages were re-checked against
  target headings (`10` §7 pointer table; `03` §5.6; `12` §2
  `MText.Set`; `08` §6 for S02; `04` §7/§2 switch and generation
  statements).
- `16` §3's verification claim was qualified: AM/S *existence*
  grep-verified; section-level pointers re-verified in R1B.

## 4. Historical syntax examples — PASS

- Switch examples now agree across `04` §7, `09` §5, `14` §3:
  S08 (`default;`, nested, multi-value, stacked) and S23
  (`default:`, range case) both recorded, discrepancy preserved.
- S18 recorded as mixed-generation in `01`, `04`, `14`, `15`,
  `16`; no passage claims S18 is capitalised-only.
- S26 facts consistent: five `cmd` blocks, `Initialize` lines
  6–135 (`07` §8, `14` §1); `MText.Set` documented via S12 in
  `12` and `14`.

## 5. Evidence classifications — PASS

- No new evidence class introduced (SUP-05). `00` §3 now states
  the partial-evidence rule explicitly.
- The only former "PARTLY DOCUMENTED" usage (AM-41) was replaced
  by granular DOCUMENTED/AMBIGUOUS/UNDOCUMENTED sub-claims.
- `MText.Set` evidence class corrected from example-only to
  DOCUMENTED (S12) in `12`/`14`; S26 usage remains
  EXAMPLE-SUPPORTED.

## 6. Module and source counts — PASS (recomputed)

Counting methodology: TOC items are `class="TOCItem"` anchors in
the HTML; command entries exclude non-command items (Description,
Ordinals).

| Item | Count | Method |
|---|---|---|
| Corpus files | 26 (25 HTML + 1 `.kl`) | `find` |
| S10 linked targets | 47 = 22 core + 1 HCLibDoc + 3 modules + 16 to-be-added + 5 third-party | HTML link parse |
| S10 targets present | 24 (20 core + HCLibDoc + 3 modules) | Corpus presence |
| MText TOC | 45 command entries (46 items incl. Description) | TOCItem count |
| MArray TOC | 51 command entries (53 items incl. Description, Ordinals) | TOCItem count |
| MURL TOC | 38 signatures | TOCItem count |
| S12 character names | 265 data rows (266 incl. header) | Table row parse |
| S22 | 588 unique detail-page links; 58 top-level | Audit-recomputed; unchanged |

Stale-claim scan (grep) for "only switch", "four cmd blocks",
"lines 4–131", "~55", "42 signatures", "17 module pages",
"dated example", "prefer the newer", "PARTLY DOCUMENTED": clean
(remaining hits are negations or explanatory mentions).

## 7. Historical terminology — PASS

- KL-specific terms preserved: command invocation, `ErrorResponse`,
  storage method, boxed/unboxed, reference subset, circular add,
  silent upgrading, KRE (historical only). No modern-language
  terminology introduced.
- `MFile` vs `MFileSys` distinguished (`01` §4, `12` §7); `MText.Set`
  vs S15 `MText::` body distinguished.

## 8. Contradictory historical generations — PASS

- Lowercase/capitalised, `::`/`.` , `RText`/`TText`, KRE/newer
  reference models remain flagged as contradictions in `04`, `09`,
  `10`, `12`, `14`, `15` — not harmonised, not dated, no canonical
  generation selected.
- The unsupported chronology inference (F001) was removed from
  every occurrence (`04` §2, `15` §H.2); no dependent conclusion
  remains (AM-05/AM-06/AM-07 stay open).

## 9. Repeated semantic claims — PASS

- Left-to-right evaluation: `02`, `04`, `06`, `09`, `14` consistent;
  S26 4149 recomputation now shown in `06` §7.
- Silent upgrading / 32-bit checking: `05` §7, `06` §7, `07` §5
  consistent after F009.
- Overflow-as-error, `ErrorResponse` unwinding, pointer crash
  risk: unchanged from audit-confirmed text.

## 10. Coverage matrix accuracy — PASS (after correction)

- `16` §1 rows corrected for S02, S03, S08, S12, S13, S14, S15,
  S16, S18, S19; §2 measurement-units pointer fixed; §4 residual
  gaps now state the 21 absent module pages by category and the
  reconciled register accounting.
- `11` (unchanged) remains fully covered by the audit's
  confirmation.

## 11. Remaining inconsistencies

None known. Residual *historical* uncertainties (60 distinct
open questions) are not inconsistencies; they are preserved as
open in `15` by design.
