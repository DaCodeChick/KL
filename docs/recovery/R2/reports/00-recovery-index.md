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
- 39 HTTP attempts (35 HTTP_OK, 4 errors: 2×404, 1×403, 1×503) in
  a 65-row retrieval log (budget: 300); 622,185 stored bytes
  (budget: 1 GiB); 26 artifacts (budget: 150). Sequential fetches
  only; 1 retry (the R2-S021 Expressions fetch, 503→200) succeeded. The 622,185-byte
  total counts stored artifact bytes only; CDX response bytes,
  error-body bytes, and search bytes are not in the log and are
  excluded from the total.
- New historical content not in the R1 corpus: 2 previously unknown
  documentation pages (Configurations, Function Implementations),
  MFile module contents, 7 substantive KRE documentation variants,
  the early compiler documentation index, 2 product landing pages,
  4 download-directory listings, and the 2009 cessation home page.
- 1 exact extracted-body duplicate (Variable/Attribute Types early
  capture), 2 one-line substantive historical content variants
  (General Syntax, Literal Numbers), 1 formatting-only variant
  (ExampleProgram.kl `id_`), 1 archive-infrastructure variant.
  Substantive content variants in total: 12 (10 multi-difference
  variants — 7 KRE variants plus R2-S020, R2-S021, R2-S022 — plus
  the 2 one-line variants).
- HCLibDoc detail pages (588): no status-200 capture was found in
  the recorded CDX queries; sampled fetches returned 404. Compiler
  distribution ZIPs likewise have no status-200 capture in the
  recorded queries, and 24 module names are absent from the union
  inventory (see `07`).
- Ambiguity impact: 12 of 60 open questions are PARTIALLY CLARIFYING,
  3 CORROBORATING, 5 CONTEXTUAL ONLY, 40 NO NEW EVIDENCE (see `06`
  for the complete 60-row matrix); none is formally resolved, and
  none is POTENTIALLY RESOLVING or CONTRADICTORY as a primary
  classification. See `06`.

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
