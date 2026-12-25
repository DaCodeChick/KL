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
| KRE vs compiler tree authority | The two trees diverge substantively (e.g. References model, Records completeness). Future research must treat them as parallel variants; choosing one silently would be a provenance error. |
| Undated authorship | Capture dates do not establish which version was current at compiler release. R2-S020 shows an early capture can lack later material. |
| HCLibDoc/module absence | 588 HCLibDoc pages and 21 module pages remain undocumented; any future specification work inherits these gaps. |
| Distribution provenance | ZIPs are unarchived; any future acquisition would need separate licensing/ownership review (company ceased 2009). |
| Playback chrome | Raw captures include Wayback toolbar HTML; derived text extraction was used for comparisons, raw HTML for claims. |

## 3. Limitations of this phase

- Wayback CDX was the only systematic source; non-Wayback archives,
  private archives and the previous Zig implementation were excluded
  by instruction.
- Web search was limited to discovery; only two secondary pages were
  fetched, one refused access (403).
- Retrieval stopped inside all budgets once CDX evidence showed the
  remaining targets had no captures; this is a coverage conclusion
  about the Wayback Machine, not about the historical record as a
  whole.
- Variant comparison used body-text extraction; layout-only
  differences in tables were checked in raw HTML where material
  (e.g. Expressions catalogues), but pixel-level fidelity was not
  assessed.

## 4. No defects found in recovered material

No integrity or provenance defect was found among the 26 stored
artifacts. The three failed retrievals are recorded as access/capture
absence, not defects.
