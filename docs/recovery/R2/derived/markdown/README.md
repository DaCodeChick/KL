# Historical KL Documentation — Markdown Mirror

Persistent, mechanically converted Markdown mirror of the R2 recovered
Haxial KL documentation candidates. **The original HTML in
`docs/recovery/R2/raw/html/` is the authoritative source for these
candidates.** This mirror is a derived representation for reading,
searching, and navigation; it is not independent historical evidence,
and these candidates are not admitted historical sources.

## Rules

- Use this mirror for routine reading, searching, and navigation.
- Inspect the original HTML when table structure, historical warning
  placement, unusual syntax, conversion ambiguity, or contradictory
  evidence is material.
- Cite original historical source identifiers and filenames.
- Do not treat converted Markdown as independent historical evidence.
- Do not regenerate unchanged documents; do not create redundant
  temporary Markdown mirrors.
- Do not follow archived hyperlinks over the network unless separately
  authorized during a historical source recovery phase.
- Do not consult the previous Zig implementation.
- Never write to `KL-old`. All outputs live in this directory.

## Structure

- Converted documents preserve the source filename stems:
  `Flow Control.md`, `examples/ExampleProgram.kl` (verbatim copy).
- `MANIFEST.json` — per-file provenance, hashes, utility/config
  versions, warnings.
- `SOURCE-SHA256.txt` — deterministic hashes of all originals.
- `MARKDOWN-SHA256.txt` — hashes of generated documents and the
  verbatim KL example (manifests excluded from their own inventories).
- `LINK-MAP.json` — every hyperlink with its extracted historical
  destination and local resolution status (no network requests).
- `CONVERSION-REPORT.md` — methodology, validation, warnings,
  missing assets, unresolved links.
- `tools/convert_ref.py` — the deterministic, offline, standard-
  library-only conversion utility.

## Required utilities

Python 3 (standard library only). No packages, no network.

## Commands

Initial conversion / incremental regeneration (regenerates only
invalidated documents; unchanged documents are skipped):

```sh
python3 ~/Documents/GitHub/KL/docs/reference/tools/convert_ref.py --source ~/Documents/GitHub/KL/docs/recovery/R2/raw/html --dest ~/Documents/GitHub/KL/docs/recovery/R2/derived/markdown
```

Full regeneration:

```sh
python3 ~/Documents/GitHub/KL/docs/reference/tools/convert_ref.py --source ~/Documents/GitHub/KL/docs/recovery/R2/raw/html --dest ~/Documents/GitHub/KL/docs/recovery/R2/derived/markdown --full
```

Verification only (writes nothing; nonzero exit on any mismatch):

```sh
python3 ~/Documents/GitHub/KL/docs/reference/tools/convert_ref.py --source ~/Documents/GitHub/KL/docs/recovery/R2/raw/html --dest ~/Documents/GitHub/KL/docs/recovery/R2/derived/markdown --verify
```

Custom source/destination (destination must not be inside the
source directory):

```sh
python3 ~/Documents/GitHub/KL/docs/reference/tools/convert_ref.py --source DIR --dest DIR
```

## Known limitations

- Wayback Machine toolbar infrastructure is removed; the historical
  content after the toolbar insert is converted. Hyperlinks are
  unwrapped from Wayback playback URLs to their historical
  destinations, and rewritten to local Markdown only when the target
  unambiguously exists in the local corpus.
- Tables with row/column spans or irregular row lengths are
  preserved as embedded HTML (fidelity over Markdown purity).
- Missing historical assets (e.g. the S17 precedence-form image)
  are preserved as references and recorded in the report.
- The HCLibDoc index contains 588 links to absent detail pages;
  these are preserved as unresolved historical destinations.
