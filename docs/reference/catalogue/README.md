# Historical Evidence Catalogue

The authoritative navigation and identifier layer for the
admitted historical corpus (R2 acceptance at `758dd83`).
Original raw artifacts remain the ultimate authority for
historical content; this catalogue does not copy or regenerate
them.

## Structure

- `SOURCE-CATALOGUE.json` — admitted historical documents
  (45 primary + 2 contextual).
- `REPRESENTATION-CATALOGUE.json` — 104 preserved
  representations (raw captures, derived Markdown/text,
  mirrors) and their document relationships.
- `IDENTIFIER-MAP.json` — original, temporary, permanent, and
  contextual identifier mappings.
- `SOURCE-INDEX.md` — human-readable index.
- `EVIDENCE-USE-POLICY.md` — rules for R3 and later phases.
- `HISTORICAL-LIMITATIONS.md` — accepted limitations.
- `tools/verify_catalogue.py` — deterministic verification.

## Identifier system

- **S01–S26**: original historical sources, preserved
  permanently (R1 corpus).
- **S27–S45**: newly admitted primary historical documents,
  allocated once at R2 acceptance in recovery-candidate order.
  A document id denotes a distinct admitted document or
  substantive historical variant; multiple captures of one
  listing URL (e.g. S30) share one document id.
- **CX-01, CX-02**: contextual (secondary) sources, kept in a
  separate namespace so they cannot be mistaken for primary KL
  language evidence.
- **Temporary aliases** (`R2-S001`…, `R2C-S001`) are preserved
  permanently as provenance aliases in `IDENTIFIER-MAP.json`.
  Duplicate/alternate representations reference their
  underlying document id and are not independent documents.

## Navigation

For any claim, resolve: document id → representations →
raw evidence path and readable representation path →
evidence-use restrictions. Use `SOURCE-INDEX.md` for a
readable overview. Verify with
`python3 docs/reference/catalogue/tools/verify_catalogue.py`.
