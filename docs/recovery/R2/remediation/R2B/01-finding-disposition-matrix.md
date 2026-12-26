# Phase R2B — Finding Disposition Matrix

All 16 R2A findings are addressed. No finding was silently dropped.

| Finding | Severity | Disposition | Evidence / location |
|---|---|---|---|
| R2A-F001 Unsupported historical chronology | MAJOR | **REMEDIATED** | `02` §1; reports 03, 04, 05, 06, 09, 10; `SOURCE-MANIFEST.json`, `DUPLICATE-MAP.json`, `build_manifests.py` |
| R2A-F002 `Info SetInitCmd` misspelling | MINOR | **REMEDIATED** | `02` §2; reports 05, 06 |
| R2A-F003 `=#` / `#=` assignment shortcut | MINOR | **REMEDIATED** (preserved as historical contradiction; no canonical form selected) | `02` §3; reports 04, 05, 06; manifests |
| R2A-F004 Implicit return overgeneralized | MINOR | **REMEDIATED** | `02` §4; reports 05, 06 |
| R2A-F005 Duplicate/variant classification | MINOR | **REMEDIATED** | `03` §1; reports 01, 02, 04; manifests |
| R2A-F006 Shared-digest accounting | MINOR | **REMEDIATED** | `03` §2; reports 03, 04; `DUPLICATE-MAP.json` |
| R2A-F007 Ambiguity-impact reconstruction | MAJOR | **REMEDIATED** | `04` §1; report 06 rewritten; manifests |
| R2A-F008 Module inventory reconciliation | MINOR | **REMEDIATED** | `04` §2; reports 00, 01, 07, 09, 10; `RECOVERY-STATE.json` |
| R2A-F009 Negative recovery conclusions | MAJOR | **REMEDIATED** (qualified to recorded query scope; follow-up deferred to R2C) | `06` §1; reports 00, 02, 07, 09, 10 |
| R2A-F010 Recovery execution accounting | MINOR | **REMEDIATED** | `03` §3; reports 00, 01, 08 |
| R2A-F011 Capture-timestamp provenance | MINOR | **REMEDIATED** | `05` §1; `SOURCE-MANIFEST.json`, `build_manifests.py` |
| R2A-F012 ExampleProgram.kl equivalence | INFORMATIONAL | **VERIFIED — NO CHANGE REQUIRED** to evidence; wording corrected to "content equality, not raw-byte identity" | `05` §2; reports 04, 08 |
| R2A-F013 Derived provenance metadata | MINOR | **REMEDIATED** | `05` §3; `docs/recovery/R2/tools/r2b_fix_derived_metadata.py`; 24 derived files + integrity records |
| R2A-F014 Non-Wayback recovery scope incomplete | MAJOR | **DEFERRED WITH JUSTIFICATION** — bounded R2C handoff only; no new recovery in R2B | `06` §2 |
| R2A-F015 Retrieval/byte accounting gaps | MINOR | **REMEDIATED** | `03` §3; reports 00, 01, 08; `RECOVERY-STATE.json` note |
| R2A-F016 (informational) | INFORMATIONAL | **REMEDIATED** as part of `06` handoff (scope, licensing, safety constraints) | `06` §3 |

**Counts:** REMEDIATED 14, VERIFIED — NO CHANGE REQUIRED 1,
DEFERRED WITH JUSTIFICATION 1, PARTIALLY REMEDIATED 0, BLOCKED 0.

No finding is BLOCKED. F014 is deferred because executing the
non-Wayback scope requires network access and separate
authorization, both excluded from R2B; the handoff is bounded and
complete (`06`).
