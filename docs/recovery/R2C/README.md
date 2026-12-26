# Phase R2C — Targeted Historical Software and Documentation Recovery

Bounded, evidence-driven recovery investigation addressing the
remaining deferred R2A finding **R2A-F014 — Authorised recovery
scope not executed (MAJOR)**.

Starting revision: `999cdad0d7e6c4e9bab74f1ba5a95b40e0a8b5c4`
(R2B.1 residual remediation; verdict PASS — RESIDUAL REMEDIATION
COMPLETE; READY FOR R2C).

## Outcome summary

- **No historical compiler distribution was located or recovered.**
  All 13 exact distribution filenames (extracted deterministically
  from preserved R2 directory listings) were searched by exact
  quoted filename, stem, archive metadata, and catalog search.
  `kre-mswin.zip` has only a 404 Wayback capture.
- **One candidate recovered:** R2C-S001 — a contemporary (2001)
  Haxial-authored wine-devel mailing-list post about KDX under
  Wine. Pre-KL; contextual only.
- **No HCLibDoc, module documentation, example program, SDK, or
  executable** was located in the searched scope.
- **48 external operations** logged; 0 retries; 8,206 stored bytes.
  No software was executed; no archive was extracted; nothing was
  quarantined.
- **Ambiguity impact:** all 60 open questions NO NEW EVIDENCE.
  No ambiguity formally resolved.

Verdict: **PASS — TARGETED RECOVERY COMPLETE; READY FOR R2D**
(see `reports/11-recovery-verdict-and-pending-targets.md`).

## Layout

| Directory | Contents |
|---|---|
| `discovery/` | Search and archive-metadata summaries |
| `raw/` | Preserved raw candidate artifacts (HTML/other) |
| `quarantine/` | Historical software quarantine (empty; gitignored) |
| `derived/` | Mechanical derived text and inventories |
| `manifests/` | Machine-readable provenance, hashes, retrieval log, target/state inventories |
| `reports/` | Human-readable reports `00`–`11` |
| `tools/` | Retrieval logging and verification utilities |
| `work/` | Temporary working files (gitignored) |

R2C is a candidate-recovery phase only. No candidate is admitted
into the accepted historical corpus; no ambiguity is resolved; no
historical software was executed.
