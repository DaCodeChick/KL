# Phase R2 — Risks, Limitations and Contamination Controls

## 1. Contamination controls applied

- R2 candidates live only under `docs/recovery/R2/`; nothing was
  merged into `docs/reference/`, and no R1 research/audit record was
  edited. The accepted corpus (26 files) and mirror are untouched
  (verified in `08`).
- KL-old was never written to; no file was created there.
- No historical software was downloaded or executed. Distribution
  ZIPs were inventoried from directory listings only.
- No specification was frozen, no canonical syntax selected, no
  ambiguity-register entry resolved or reclassified.
- Secondary material (R2-S025) is labelled SECONDARY and used for
  context only; no language claim rests on it.

## 2. Remaining risks

| Risk | Assessment |
|---|---|
| KRE vs compiler tree authority | The two trees contain overlapping and substantively divergent historical representations (e.g. References model, Records completeness). Their authorship chronology, development relationship, version association, and relative authority remain undetermined. Future research must keep them as separate captured representations; choosing one silently would be a provenance error. |
| Undated authorship | Capture dates do not establish which version was current at compiler release, nor authorship/revision order between captures. R2-S020 lacks a section present in the R1 S12 captured representation; whether that section was added or removed is undetermined. |
| HCLibDoc/module absence | 588 HCLibDoc pages and 24 module names (union inventory) remain undocumented; any future specification work inherits these gaps. |
| Distribution provenance | ZIPs are unarchived; any future acquisition would need separate licensing/ownership review (company ceased 2009). |
| Playback chrome | Raw captures include Wayback toolbar HTML; derived text extraction was used for comparisons, raw HTML for claims. |

## 3. Limitations of this phase

- Wayback CDX was the only systematic source; non-Wayback archives,
  private archives and the previous Zig implementation were excluded
  by instruction.
- Web search was limited to discovery; only two secondary pages were
  fetched, one refused access (403).
- Retrieval stopped inside all budgets once CDX evidence showed the
  remaining targets had no status-200 captures in the recorded
  queries; this is a coverage conclusion about the recorded query
  scope, not about the historical record as a whole. Non-Wayback
  sources were outside the executed scope (see R2B R2C handoff).
- Variant comparison used body-text extraction; layout-only
  differences in tables were checked in raw HTML where material
  (e.g. Expressions catalogues), but pixel-level fidelity was not
  assessed.

## 4. Defects found by independent audit (R2B remediation)

The independent R2A audit found no integrity or provenance defect
in the 26 stored raw artifacts themselves, but 16 findings
(R2A-F001–F016) in reports, manifests, derived metadata and
methodology. R2B remediated the report/manifest/derived-metadata
defects without modifying any raw artifact. The four failed
retrieval attempts (2×404, 1×403, 1×503) are recorded as
access/capture absence in the recorded attempts, not defects.
