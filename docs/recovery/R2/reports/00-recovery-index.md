# Phase R2 — Historical Source Recovery: Index

## Formal acceptance of Phase R1

Phase R1 was formally accepted by the project owner at commit
`610ad3ac17cd1ef713912ff014d4bc4f484ba3f2`, recorded in
`docs/research/acceptance/R1-ACCEPTANCE.md` (created in this phase; no
existing R1 research or audit record was modified). Accepted baseline:
26 original historical source files, 17 research documents, 63
ambiguity-register entries (62 distinct questions: 2 fully resolved,
5 partially resolved, 55 unresolved, 1 merged), R1E verdict
**PASS — READY FOR FORMAL PHASE R1 ACCEPTANCE**.

## Objective

Recover additional authentic historical evidence for the Haxial KL
language, compiler, runtime, standard modules, documentation and
development environment, preserving it separately from the accepted
R1 corpus, with provenance, duplicate analysis and ambiguity-impact
assessment. Phase R2 does **not** formally resolve ambiguity-register
entries, select canonical syntax, freeze a specification, begin
compiler work, or merge candidates into `docs/reference/`.

## Workspace

All R2 work products are under `docs/recovery/R2/`:

| Path | Contents |
|---|---|
| `raw/` | Byte-preserving raw captures (`html/`, `documents/`, `archives/`, `other/`) |
| `derived/markdown/` | Mechanically converted Markdown (same utility as R1 mirror, run with `--source raw/html`) |
| `derived/extracted/` | Body-text extracts used only for variant comparison |
| `discovery/` | CDX inventories and retrieval discovery records |
| `tools/` | `r2_fetch.py` (bounded fetcher), `extract_text.py`, `build_manifests.py` |
| `manifests/` | `SOURCE-MANIFEST.json`, `RAW-SHA256.txt`, `DERIVED-SHA256.txt`, `RETRIEVAL-LOG.jsonl`, `URL-INVENTORY.json`, `CAPTURE-INVENTORY.json`, `DUPLICATE-MAP.json`, `RECOVERY-STATE.json` |
| `reports/` | This report set, `00`–`10` |

Candidate identifiers: `R2-S001` … `R2-S026`. `KL-old/` was read-only
throughout; no historical software was executed; nothing was committed
or pushed.

## Result summary

- 26 raw artifacts preserved (25 primary original Haxial publications
  via the Internet Archive Wayback Machine; 1 secondary retrospective).
- 39 external HTTP requests (budget: 300); 622,185 bytes downloaded
  (budget: 1 GiB); 26 artifacts (budget: 150). Sequential fetches only;
  maximum 2 retries (none needed beyond first attempts except
  documented 404/403 failures).
- New historical content not in the R1 corpus: 2 previously unknown
  documentation pages (Configurations, Function Implementations),
  MFile module contents, 7 substantive KRE documentation variants,
  the early compiler documentation index, 2 product landing pages,
  4 download-directory listings, and the 2009 cessation home page.
- 1 exact-duplicate body (Variable/Attribute Types early capture),
  3 formatting-only variants, 1 archive-infrastructure variant.
- HCLibDoc detail pages (588): **no status-200 capture exists** in the
  Wayback CDX index; sampled fetches returned 404. Compiler
  distribution ZIPs and 21 module pages likewise have no retrievable
  captures (see `07`).
- 19 ambiguity-register entries are touched by recovered material;
  none is formally resolved by this phase. See `06`.

## Report set

| Report | Contents |
|---|---|
| `00` | This index |
| `01` | Recovery methodology, sources and budget accounting |
| `02` | Candidate catalogue |
| `03` | Provenance and authenticity assessment |
| `04` | Duplicate and variant analysis |
| `05` | Language, compiler and runtime evidence recovered |
| `06` | Ambiguity-impact assessment |
| `07` | Missing documentation and HCLibDoc inventory |
| `08` | Integrity and reproducibility verification |
| `09` | Risks, limitations and contamination controls |
| `10` | Final verdict and recommended next steps |

## Final verdict

See `10-final-verdict.md`:
**PASS — READY FOR INDEPENDENT SOURCE RECOVERY AUDIT**
