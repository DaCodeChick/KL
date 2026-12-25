# AGENTS.md — KL Repository Instructions

## Repository ownership

- `KL` (`~/Documents/GitHub/KL/`) is the active implementation and
  documentation repository. All work products belong here.
- `KL-old` (`~/Documents/GitHub/KL-old/`) is historical reference
  material and must remain **read-only**. Its contents — including
  `KL-old/ref/`, the salvaged historical HTML documentation — are
  primary historical evidence, not a workspace.
- All generated documentation, implementation code, tests, scripts,
  manifests, reports, and temporary artifacts belong inside `KL`.

## Mandatory filesystem rules

- Never write to `KL-old`. Never modify its Git state.
- Never create conversion output, caches, or build artifacts inside
  `KL-old`.
- Resolve and verify destination paths before file operations.
- Do not follow symlinks that redirect writes outside `KL`.
- Stop and report any operation that would require writes outside the
  active repository.
- Do not run destructive Git cleanup commands (`reset --hard`,
  `clean`, etc.) in either repository.
- Do not commit automatically. Report modified files and validation
  results instead.

## Documentation conversion rules

- Read historical HTML from `KL-old/ref/` (read-only).
- Write Markdown conversions into `KL/docs/reference/`.
- Preserve original technical content, examples, terminology,
  tables, and links. Preserve historical inconsistencies,
  warnings, TODOs, and unfinished sections instead of silently
  correcting them.
- Do not invent undocumented KL language semantics.
- Keep existing research documentation (`docs/research/`,
  `docs/audit/`) intact unless explicitly authorized.
- The Markdown mirror is a mechanically derived representation, not
  an independent historical source. The original HTML remains
  authoritative.

## Compiler development rules

- TypeScript is the preferred compiler implementation language.
- Maintain strict fidelity to the historical KL specification.
- Do not introduce speculative extensions.
- Do not revive the discarded Zig prototype. Do not consult the
  previous Zig implementation as evidence.
- Keep source material and generated documentation clearly
  distinguishable.

## Operational rules

- Inspect existing work before replacing it. Do not silently
  overwrite files.
- Treat repository boundaries as mandatory for every task.
- Work offline unless a task explicitly authorizes network access.
- Report modified files and validation results at the end of
  every task.
