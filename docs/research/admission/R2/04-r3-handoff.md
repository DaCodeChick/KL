# R3 Handoff — Starting State

## Accepted state

- Formal R2 acceptance recorded at `758dd83`
  (`docs/research/acceptance/R2-ACCEPTANCE.md`).
- Historical corpus admitted: 45 primary documents
  (S01–S45) + 2 contextual sources (CX-01, CX-02); 104
  preserved representations.
- Unified catalogue at `docs/reference/catalogue/` is the
  authoritative navigation and identifier layer.

## Evidence navigation

1. Start from `docs/reference/catalogue/SOURCE-INDEX.md`.
2. Resolve document id → `REPRESENTATION-CATALOGUE.json` →
   raw evidence path and readable representation.
3. Cite primary claims by S-id; representation-specific
   claims by representation id; variants separately.
4. Consult `EVIDENCE-USE-POLICY.md` before making claims;
   consult `HISTORICAL-LIMITATIONS.md` for what is missing.

## Preserved uncertainties

60 ambiguities remain open (register: 63 entries; R2 impact
totals 12/3/5/40; R2C 60 NO NEW EVIDENCE). No ambiguity was
resolved by admission. Compiler/KRE tree authority,
publication chronology, and While/EndWhile and Command-options
implementation status remain undetermined.

## R3 task boundary

Reconcile historical specifications from the admitted corpus
only. Do not reopen recovery, do not consult the previous Zig
implementation, and do not invent semantics for missing
documentation (588 HCLibDoc pages, 24 module pages, no
compiler distribution).
