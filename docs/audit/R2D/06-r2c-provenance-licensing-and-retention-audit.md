# 06 — R2C Provenance, Licensing and Retention Audit

## 1. R2C-S001 provenance verification — PASS with MODERATE confidence

| Field | Reported | Independently verified |
|---|---|---|
| Source URL | `https://www.mail-archive.com/wine-devel@winehq.com/msg05887.html` | Current fetch returns the same message body; canonical link in stored raw matches. |
| Stored size | 8,206 bytes | Verified on disk. |
| SHA-256 | `2f3c7976…f7cc05` | Verified on disk and against `RAW-SHA256.txt`. |
| Title | "WINE and Haxial programs" | Present in stored raw (`<title>` and subject heading). |
| Date | 2001-10-27 | Stored raw: `Sat, 27 Oct 2001 07:21:21 -0700`. |
| Poster | `haxial` | Stored raw sender/author field: `haxial` (schema.org author). |
| List | wine-devel@winehq.com | Stored raw navigation/canonical URL; list info page fetched externally. |
| Representation | mail-archive.com rendering | Stored raw is archive-generated HTML (navigation, reply form, Cloudflare script), not original 2001 message bytes — correctly recorded. |
| Derived text | Mechanical extraction | Body preserved verbatim apart from whitespace/HTML decoding; no KL/KRE/compiler content. |
| Historical claims | KDX under Wine; own GUI/graphics; single `.exe` | Present in raw; user reports are explicitly attributed ("I'm told", quoted users). |
| Direct KL evidence | None | Confirmed: zero KL/KRE/compiler/language references in raw or derived text. |

External verification (3 fetch-tool invocations, logged in
`external-verification-log.jsonl`): the current archive rendering
matches the stored body; the mail-archive FAQ contains no
copyright/redistribution/permission/license terms for archived
messages; no authorship authentication for `haxial` was obtained.
Current rendering need not reproduce stored bytes, and a matching
hash would prove integrity only, not authenticity. Poster identity
remains a claimed Haxial representative (MODERATE confidence),
not independently established authorship.

## 2. Claim-relative evidence classification — SUP-03 PARTIALLY CONFIRMED

The catalogue label `SECONDARY — CONTEMPORARY` is defensible for
the KL corpus (third-party archive rendering, pre-KL, no language
evidence), but it is not a universal evidentiary property:

| Claim scope | Evidentiary status |
|---|---|
| Message authenticity (archived 2001 post exists, by poster `haxial`) | Supported by archive rendering; attribution MODERATE. |
| KDX architecture claims (own GUI, own graphics routines, no obscure DLLs, single `.exe`, no registry/MFC) | Potentially firsthand: poster says "My company produces a few programs…" and speaks in first person about KDX design. Still author-asserted, not independently verified. |
| Reported Wine compatibility ("runs FLAWLESSLY", text input broken) | Secondhand: poster reports what users "have been saying" / "I'm told". Not verified behaviour. |
| Haxial KL language | No evidence. |
| KRE | No evidence (KRE is a 2008-era product; message is 2001). |
| Historical compiler behaviour | No evidence. |

R2C-S001 should be catalogued claim-relatively (firsthand-asserted
for KDX design, secondhand for user reports, irrelevant to KL/KRE/
compiler) rather than promoted to primary status or dismissed as
universally secondary. Admission recommendation: SECONDARY
CONTEXT ONLY (see `07`), with this claim-relative note. Related
finding: R2D-F008 (INFORMATIONAL).

## 3. Licensing assessment — SUP-02 CONFIRMED

Recorded classification `PUBLIC DOWNLOAD PERMITTED;
REDISTRIBUTION UNESTABLISHED` is accurate as far as it goes:
the message is publicly accessible, but no evidence was found
(and the R2D external FAQ check found none) that the author,
WineHQ, or mail-archive.com grants redistribution rights to the
complete message or to archive-generated HTML. Public availability
≠ permission to retrieve ≠ permission to quote ≠ permission to
preserve locally ≠ permission to redistribute a complete message
≠ permission to redistribute archive HTML. The absence of explicit
permission does not prove infringement; equally, it does not
establish a right to redistribute.

**Defect (R2D-F002, MINOR):** both the complete 8,206-byte
archive-generated HTML and the derived text are committed to the
public repository while redistribution is recorded as
unestablished, and R2C report `11` §4 / `03` §5 describe the
retention as "research-only" without reconciling that with the
committed state. The R2C workspace was itself public by design,
so this is a licensing-review/retention defect requiring owner
disposition, not a finding of infringement. Recommended
conservative policy (owner decision, §5 below): retain
bibliographic metadata, SHA-256, and a concise historical summary
in the public repository; retain the complete artifact only in a
local ignored research archive until redistribution is
established; limit public quotation to what is justified.
Removing a file in a later commit would not remove it from
existing Git history — any history remediation is a separate,
owner-authorized decision (not undertaken by R2D).

## 4. Safety and scope audit — PASS (with stated limits)

- No compiler, KRE, KLCompiler, or executable-bearing
  distribution was recovered; no archive member was extracted
  (archive-member inventory explicitly empty); no software was
  executed; no comprehensive reverse engineering occurred; no
  artifact was uploaded. All supported by the R2C manifests,
  quarantine inventory, and commit scope.
- Quarantine rules (local `.gitignore` for
  `quarantine/distributions/*` and `quarantine/extracted/*`) would
  exclude restricted executable-bearing material if present;
  the repository-wide `.gitignore` was not modified.
- No pre-existing recovery or research file was modified by R2C.
- Limit: available records establish that no executable was
  recovered, hence none could have been executed from this
  phase's artifacts; absence of a recovered executable is not,
  by itself, proof that no executable was ever launched on the
  researcher's machine. R2C's own statement is accepted as the
  phase record, with this epistemic limit noted.

## 5. Owner decisions required

1. R2C-S001 retention: confirm the conservative retention policy
   in §3 (public metadata/hash/summary vs local-only complete
   artifact), and whether any Git-history remediation is desired.
2. Whether to pursue the 403-blocked Fandom wiki KL section and
   Macintosh Garden through legitimate channels.
3. Whether to seek owner-supplied distribution material (see
   `05` §6, `08`).
