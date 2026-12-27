# 01 — Integrity and Remediation-Chain Audit

## 1. Original corpus integrity — PASS (Verified)

All 26 files in `KL-old/ref/` match
`docs/research/remediation/R1D/historical-corpus-sha256.txt`
(26 entries, base KL-old). Independently recomputed with
`tools/verify_r2d.py`; also passes in both prior verification
scripts. KL-old HEAD is `6920656…` and its working tree is clean
at start and end. Pre-R1B integrity remains not independently
established (accepted R1 limitation, not an R2D defect).

## 2. Original Markdown mirror — PASS (Verified)

`python3 docs/reference/tools/convert_ref.py --verify` →
"Verify OK: 26 sources, 26 up-to-date". The mirror is a derived
representation; this check attests conversion currency, not
independent historical authority.

## 3. R2 raw and derived integrity — PASS (Verified)

- Raw: 26/26 entries in `docs/recovery/R2/manifests/RAW-SHA256.txt`
  match disk; manifest `sha256`/`byte_size` agree; total stored
  bytes 622,185.
- Derived: 54/54 entries in `DERIVED-SHA256.txt` match disk.
- R2 mirror `--verify` (raw/html → derived/markdown): 24 sources
  up-to-date (24 HTML sources; the two `raw/other` artifacts have
  no Markdown mirror, by design).
- `git diff --name-only eb7d536..HEAD` contains no
  `docs/recovery/R2/raw/`, `discovery/`, `RETRIEVAL-LOG.jsonl`, or
  `RAW-SHA256.txt` path: raw artifacts, discovery records, and the
  retrieval log are byte-identical to the original R2 commit.

## 4. R2C raw and derived integrity — PASS (Verified)

- Raw: 1 entry (`R2C-S001`, 8,206 bytes,
  `2f3c7976…f7cc05`) matches disk and `SOURCE-MANIFEST.json`.
- Derived: 1 entry (1,633-byte text extraction) matches disk.
  Independent body comparison confirms the derived text preserves
  the message body verbatim apart from mechanical whitespace/HTML
  decoding (see `06`).
- Quarantine: `QUARANTINE-SHA256.txt` records an explicit empty
  inventory; `quarantine/distributions/` and `quarantine/extracted/`
  contain only `.gitkeep` files; the local R2C `.gitignore`
  excludes their contents. `ARCHIVE-MEMBER-INVENTORY.json` is an
  explicit empty inventory.

## 5. Immutable inputs — PASS (Verified)

All 46 entries in
`docs/recovery/R2/remediation/R2B/immutable-inputs-sha256.txt`
match (base KL root): 9 R2A audit files, 9 discovery records,
`RAW-SHA256.txt`, `RETRIEVAL-LOG.jsonl`, and 26 raw artifacts.
This independently confirms R2B/R2B.1 did not modify R2A records,
discovery data, the retrieval log, or any raw artifact.

## 6. Commit scope verification

| Transition | Files | Assessment |
|---|---|---|
| R2 → R2A (`eb7d536..0c91031`) | 9 added, 0 modified | Audit-only; correct. |
| R2A → R2B (`0c91031..028133e`) | 53 | Reports, manifests, derived front matter, `build_manifests.py`, new R2B set. No raw/discovery/log/R2A paths. |
| R2B → R2B.1 (`028133e..999cdad`) | 28 | R2 reports (00–06, 08–10), 3 manifests, R2B records, `build_manifests.py`, new R2B.1 set. No derived files, no raw/discovery/log. |
| R2B.1 → R2C (`999cdad..3d53a4a`) | 34, all under `docs/recovery/R2C/` | Correct confinement. |

`docs/research/` gained only `acceptance/R1-ACCEPTANCE.md` since
the R1 baseline; `docs/reference/` is unchanged. No phase modified
`AGENTS.md`, `docs/audit/R2A/`, or KL-old.

## 7. Existing verification utility assessment

- `verify_r2b1.py` (27 checks): actually performs the advertised
  work — hash manifests with correct path bases, mirror `--verify`
  subprocesses, R2A baseline diff, heading/severity extraction,
  by-(URL, embedded timestamp) capture recomputation, shared-digest
  recomputation from preserved CDX, duplicate classifications,
  60-row matrix parsing against the register, retrieval accounting.
  Its stale-claim scan is text-based and limited to specified
  patterns/locations; it does not prove historical correctness of
  matrix evidence cells (see the AM-31 defect in `04`). It was not
  modified.
- `verify_r2c.py`: performs the advertised hash, candidate, log,
  distribution-filename, and 60-row checks. Its "modifications
  confined to R2C" check is correct only at the R2C starting state;
  it necessarily fails once R2D files exist, which is expected and
  not a defect. It does not verify that each of the 13 distribution
  filenames was individually searched — the gap in `05`.
- `fix_capture_inventory.py --self-test`: passes (6 captures, 4
  assigned, 2 null).
- `build_manifests.py` regeneration was tested only in an isolated
  copy inside `docs/audit/R2D/tools/` (never in place). Result:
  `CAPTURE-INVENTORY.json` regenerates with identical capture
  associations (24 assigned); `URL-INVENTORY.json` and hash
  manifests regenerate identically. Regeneration loses a few
  hand-applied manifest enrichments (S018 `AM-02` relevance,
  S003/S024 correction notes, S017 CDX-digest note) because those
  are not encoded in `ASSESS` — recorded as R2D-F006
  (INFORMATIONAL). The current committed manifests are correct;
  this is a reproducibility limitation, not a current-state defect.

## 8. Independent verification calculations

`tools/verify_r2d.py` (29 checks, all PASS at completion)
independently recomputes: all hash manifests; mirror `--verify`;
16 finding headings/severities; capture associations from
`SOURCE-MANIFEST.json` + `CAPTURE-INVENTORY.json`; embedded
timestamps in raw Wayback chrome; 13 shared digests from preserved
CDX files only; raw-HTML historical claims; 13 distribution
filenames from raw listings; R2 retrieval accounting; register
counts; both 60-row matrices; module union (S10 24, S22 27,
union 28) and HCLibDoc 588 distinct hrefs; R2C log accounting and
the 3-only exact-filename coverage result. Variant line counts and
ratios were independently reproduced with `extract_text.py` +
`difflib` on isolated temp files (S017 205/205 ratio 1.000;
S018 99 vs 100 ratio 0.995; S019 188/188 ratio 0.995;
S021 250 vs 236 ratio 0.868; S022 47 vs 51 ratio 0.776;
S005/S26 content-equal after CRLF + leading/trailing blank-line
normalisation, 267 lines).

## 9. Regression checks (historical distinctions preserved)

- `Info InitCommand` in R2-S001 (heading + examples); `SetInitCmd`
  appears only as the distinct top-level S26 command. No
  indiscriminate replacement occurred.
- `=#` (prose) and `#=` (example) both preserved in raw R2-S016
  and in reports 04/05/06; no canonical form selected.
- Implicit return is Command-only (R2-S012); Function
  Implementations require `Return` at least once, compiler error
  otherwise (R2-S002). No invented default return semantics.
- No report asserts capture order as authorship order, KRE/compiler
  independent development, separate dialects, or a preferred tree
  (report `04` §5, `09` §2, `06` §5 use captured-representation
  language; stale-claim searches confirm only correction-notice
  mentions remain).
- Proposed/unfinished status preserved: `Switch` still
  `**** MORE INFO TO BE WRITTEN ****` in R2-S012; Multi-Value/Action
  Switch described as proposed; While/EndWhile and Command options
  documented only in R2-S012/R2-S010 with implementation status
  explicitly undetermined; "Defining Your Own Functions" in
  R2-S021 is marked undecided in the source itself.

## 10. Historical evidence preservation limitations

Hash verification proves integrity of stored representations, not
authenticity of the underlying historical claim; authenticity rests
on CDX-digest identity, site-chrome consistency, and cross-reference
coherence (assessed in `03`). Wayback playback bytes are
non-deterministic (F012): a matching stored SHA-256 attests only
to the preserved 2026-12-25 response. No historical software was
executed in any phase, so no claim in this audit concerns
implemented compiler behaviour. Search-result reproducibility is
inherently limited for R2C (see `05` §5).
