# Phase R2C — Recovery Index

## 1. Phase purpose

Execute the outstanding authorized recovery scope deferred as
**R2A-F014 (MAJOR)**: non-Wayback historical software archives,
mirrors, distribution repositories, and contemporary developer
discussions, with the highest-value target being an authentic
surviving Haxial Compiler / KRE / KLCompiler distribution.
R2B.1 closed all locally remediable findings; R2C is the
separately authorized execution phase. Failure to locate
additional artifacts is an acceptable outcome if the
investigation was thorough and accurately documented.

## 2. Starting revision and baselines

| Item | Value |
|---|---|
| Starting Git revision (KL HEAD) | `999cdad0d7e6c4e9bab74f1ba5a95b40e0a8b5c4` (R2B.1) |
| Initial working tree | Clean |
| Accepted R1 baseline | `610ad3ac17cd1ef713912ff014d4bc4f484ba3f2` (present) |
| R2 recovery commit | `eb7d536aa559c09419abed2be7b77972ca59f092` (present) |
| Independent R2A audit commit | `0c91031c5f5f975f2beb2b7f0098c841dd25796d` (present) |
| R2B remediation commit | `028133ed44633785da11d0a8b422cb0cde2350ba` (present) |
| R2B.1 residual remediation | `999cdad0d7e6c4e9bab74f1ba5a95b40e0a8b5c4` (present) |
| Historical KL-old baseline | `6920656aecd3507b6ae2127797e96c2664085f30` (present; clean) |
| Project-owner modifications | None (clean worktree) |

## 3. Initial integrity results (all passed)

| Check | Result |
|---|---|
| Original 26 historical sources (R1D manifest) | 26/26 OK |
| Original Markdown mirror `--verify` | Verify OK: 26 sources |
| R2 raw artifacts | 26/26 OK |
| R2 derived artifacts | 54/54 OK |
| R2 Markdown mirror `--verify` | Verify OK: 24 sources |
| 46 immutable inputs (R2B) | 46/46 OK |
| R2A audit vs committed baseline | Unchanged |
| R2 discovery records / retrieval log | Unchanged (within immutable inputs) |
| KL-old | Clean, unchanged |
| `verify_r2b1.py` | ALL CHECKS PASS (27 checks) |

## 4. Authorized scope

Bounded external network access for historical Haxial KL source
recovery only: public search engines, historical software
archives, FTP mirror discovery, Internet Archive item/metadata
search, public repository metadata, contemporary discussion
archives, historical documentation mirrors, and limited Wayback
verification of newly discovered URLs. No account creation,
authentication, CAPTCHA/paywall circumvention, private access,
contacting developers or archive operators, uploading local
files, executing recovered software, or installing dependencies.
Budget ceilings: 300 HTTP attempts, 150 artifacts, 2 GiB
transferred, 512 MiB per artifact, 3 concurrent requests,
2 retries per request, 3 hours active.

## 5. Recovery methodology

1. Extracted exact distribution filenames deterministically from
   preserved R2 directory-listing raw HTML (R2-S006–S009) rather
   than trusting secondary transcriptions.
2. Built a target matrix (`manifests/TARGET-INVENTORY.json`)
   before extensive searching.
3. Searched each target by exact quoted filename, stem, archive
   metadata, and catalog. Every external operation was appended
   to `manifests/RETRIEVAL-LOG.jsonl` (48 operations).
4. Inspected only metadata/listings for adjacent KDX products;
   no KDX client/server/tracker software was downloaded (not a
   KL compiler distribution).
5. Preserved the one recovered candidate (R2C-S001) raw and as a
   mechanical derived text extraction; no archive was extracted
   and no software was executed.

## 6. Executive recovery summary

- **Distributions located: 0. Distributions recovered: 0.**
  All 13 exact filenames and `kre-mswin.zip` were searched;
  no surviving copy was located within the searched scope.
- **Candidates recovered: 1** (R2C-S001, SECONDARY —
  CONTEMPORARY, contextual only). Primary: 0. Secondary: 1.
  Unverified: 0. Rejected: 0.
- **Documentation recovered: 0. HCLibDoc: 0 of 588.**
  **Missing module documentation: 0 of 24.** Example programs:
  0 new.
- **Ambiguity impact:** 60/60 NO NEW EVIDENCE; 0 resolved.
- **F014 investigation:** all six categories meaningfully
  investigated (see `09`). R2D determines closure.

## 7. Deliverable inventory

| Area | Deliverables |
|---|---|
| Reports | `reports/00`–`11` (this index, distributions, catalogue/provenance, licensing/quarantine, archive content, documentation/HCLibDoc, discussions, variants, ambiguity impact, F014/accounting, integrity/safety, verdict) |
| Manifests | `SOURCE-MANIFEST.json`, `RAW-SHA256.txt`, `QUARANTINE-SHA256.txt`, `DERIVED-SHA256.txt`, `RETRIEVAL-LOG.jsonl`, `TARGET-INVENTORY.json`, `DISTRIBUTION-INVENTORY.json`, `ARCHIVE-MEMBER-INVENTORY.json`, `DUPLICATE-MAP.json`, `LICENSE-INVENTORY.json`, `RECOVERY-STATE.json` |
| Raw / derived | 1 raw candidate, 1 derived text, ambiguity matrix (`derived/inventories/`) |
| Tools | `tools/log_op.py`, `tools/verify_r2c.py` |
