# 07 — Candidate Admission Recommendations

Independent recommendations for all 27 candidate representations
(R2-S001…R2-S026, R2C-S001). No candidate is admitted by R2D;
no permanent identifier is allocated; no file is renamed or moved.
Previous conditional requirements for R2-S003 and R2-S024 are
satisfied (embedded captures verified, `03` §2), so both move to
unconditional primary recommendation. Categories are mutually
exclusive.

## 1. Individual recommendations

| Candidate | Provenance | Fidelity / relationship | Recommendation | Conditions |
|---|---|---|---|---|
| R2-S001 Configurations (KRE) | PRIMARY, HIGH | Distinct; only Configurations page | **RECOMMENDED PRIMARY EVIDENCE** | Cite as captured representation only; no compiler-tree authority implied. |
| R2-S002 Function Implementations (KRE) | PRIMARY, HIGH | Distinct; only Function Implementations page | **RECOMMENDED PRIMARY EVIDENCE** | Implementation status undetermined (documentation only). |
| R2-S003 MFile contents | PRIMARY, HIGH | Distinct; contents list only | **RECOMMENDED PRIMARY EVIDENCE** | Previous F011 condition satisfied (embedded `20080605011111` verified). Contents-only: no MFile semantics beyond the list. |
| R2-S004 ExampleProgram (playback wrap) | PRIMARY, HIGH | Archive-infrastructure variant of S26 capture | **RETENTION / DUPLICATE** | Retain as playback evidence; not a distinct historical document. |
| R2-S005 ExampleProgram (`id_` raw) | PRIMARY, HIGH | Formatting variant; content-equal to S26 after CRLF/blank-line normalisation | **RETENTION / DUPLICATE** | Retain as independent corroboration of S26 and of the S004 wrap; not raw-byte identity. |
| R2-S006 Compiler download dir (2008-10-11) | PRIMARY, HIGH | Distinct listing (0-23…0-27) | **RECOMMENDED PRIMARY EVIDENCE** | Listings only; no distribution content implied. |
| R2-S007 Compiler download dir (2008-06-04) | PRIMARY, HIGH | Distinct listing (a15–a17) | **RECOMMENDED PRIMARY EVIDENCE** | As S006. |
| R2-S008 KRE download dir | PRIMARY, HIGH | Distinct listing (0-23…0-25) | **RECOMMENDED PRIMARY EVIDENCE** | As S006. |
| R2-S009 KRE download/old | PRIMARY, HIGH | Distinct listing (a15–a22) | **RECOMMENDED PRIMARY EVIDENCE** | As S006. |
| R2-S010 Command Implementations (KRE) | PRIMARY, HIGH | Substantive variant of S03 | **RECOMMENDED PRIMARY EVIDENCE** | Admit as variant; Command options implementation status undetermined. |
| R2-S011 Expressions (KRE) | PRIMARY, HIGH | Substantive variant of S07 | **RECOMMENDED PRIMARY EVIDENCE** | Admit as variant; reference-catalogue placement differs from S07/S021. |
| R2-S012 Flow Control (KRE) | PRIMARY, HIGH | Substantive variant of S08 | **RECOMMENDED PRIMARY EVIDENCE** | While/EndWhile implementation status undetermined; Switch unfinished. |
| R2-S013 Design Philosophy (KRE) | PRIMARY, HIGH | Substantive variant of S05 | **RECOMMENDED PRIMARY EVIDENCE** | Admit as variant; polemic/audience wording, no language rules. |
| R2-S014 Records and Tuples (KRE) | PRIMARY, HIGH | Substantive variant of S19 | **RECOMMENDED PRIMARY EVIDENCE** | Admit as variant; fuller representation is not proven to match a shipping compiler. |
| R2-S015 References (KRE) | PRIMARY, HIGH | Substantive variant of S21 | **RECOMMENDED PRIMARY EVIDENCE** | Admit as variant, **not** as proven supersession of S21's model. |
| R2-S016 Variables (KRE) | PRIMARY, HIGH | Substantive variant of S25 | **RECOMMENDED PRIMARY EVIDENCE** | Both `=#` and `#=` forms must be cited; neither is canonical. |
| R2-S017 Variable/Attribute Types | PRIMARY, HIGH | Exact extracted-body duplicate of S24 | **RETENTION / DUPLICATE** | Retain as corroborating capture (distinct CDX digest); not a distinct document. |
| R2-S018 General Syntax | PRIMARY, HIGH | One-line substantive variant of S09 | **RETENTION / DUPLICATE** | Retain as capture evidence for the TO DO difference; not a distinct document. |
| R2-S019 Literal Numbers | PRIMARY, HIGH | One-line substantive variant of S11 | **RETENTION / DUPLICATE** | Retain as capture evidence for the `crtn` difference; not a distinct document. |
| R2-S020 Literal/Quoted Text | PRIMARY, HIGH | Substantive variant of S12 | **RECOMMENDED PRIMARY EVIDENCE** | Admit as variant; no authorship order asserted. |
| R2-S021 Expressions (compiler) | PRIMARY, HIGH | Substantive variant of S07 | **RECOMMENDED PRIMARY EVIDENCE** | Admit as variant; "Defining Your Own Functions" is undecided in source. |
| R2-S022 Documentation index | PRIMARY, HIGH | Substantive variant of S10 | **RECOMMENDED PRIMARY EVIDENCE** | Admit as variant; index differences do not prove page/feature existence. |
| R2-S023 Compiler landing page | PRIMARY, HIGH | Distinct | **RECOMMENDED PRIMARY EVIDENCE** | Beta/MSWin/SDK/invocation evidence only. |
| R2-S024 KRE landing page | PRIMARY, HIGH | Distinct | **RECOMMENDED PRIMARY EVIDENCE** | Previous F011 condition satisfied (embedded `20071216052145` verified). Assess claims as the December capture's. |
| R2-S025 Haxial KDX History (technowiki) | SECONDARY — RETROSPECTIVE, MODERATE | Distinct third-party retrospective | **SECONDARY CONTEXT ONLY** | Never language semantics evidence; corrected front matter is part of the record. |
| R2-S026 Haxial home (cessation) | PRIMARY, HIGH | Distinct | **RECOMMENDED PRIMARY EVIDENCE** | Cessation notice only. |
| R2C-S001 "WINE and Haxial programs" | SECONDARY — CONTEMPORARY, MODERATE | Distinct; pre-KL KDX/Wine discussion | **SECONDARY CONTEXT ONLY** | Claim-relative: firsthand-asserted KDX design claims, secondhand user reports, no KL/KRE/compiler evidence. **Retention condition:** owner disposition on full-HTML public retention before/with admission (R2D-F002). |

## 2. Exclusive totals (recomputed)

| Recommendation | Count |
|---|---:|
| RECOMMENDED PRIMARY EVIDENCE | 20 |
| CONDITIONAL PRIMARY EVIDENCE | 0 |
| RETENTION / DUPLICATE | 5 |
| SECONDARY CONTEXT ONLY | 2 |
| DEFER | 0 |
| REJECT | 0 |
| **Total** | **27** |

This supersedes the R2A distribution (18 primary / 2 conditional /
5 retention / 1 secondary) by promoting S003 and S024 on verified
metadata correction and adding R2C-S001. A duplicate may remain
valuable for provenance verification without being a separate
independent historical authority; a substantive variant may be
admitted without being selected as canonical; licensing retention
concerns (R2C-S001) affect public storage, not historical relevance.

## 3. Proposed historical source admission architecture

For the subsequent formal acceptance gate (R2D allocates nothing):

- **Preserve original S01–S26 identifiers** permanently; never
  renumber or overwrite the accepted corpus.
- **Stable permanent identifiers for newly admitted documents**
  should be allocated once, at the acceptance gate, by the
  project owner, in a scheme that distinguishes *documents* from
  *representations* (e.g. document identifier + capture
  representation identifier), so R3 can cite an exact capture
  without confusing it with an independent document.
- **Duplicate representations** (S004, S005, S017, S018, S019):
  admitted as representations of the underlying S26/S24/S09/S11
  documents, linked by a source-to-representation relationship,
  with their classification (archive-infrastructure, formatting,
  extracted-body duplicate, one-line substantive variant) carried
  as provenance metadata — not as new documents.
- **Multiple captures** of one URL (e.g. the two download
  directories, S006/S007): each capture is a separate
  representation with its own embedded timestamp and CDX digest;
  requested-vs-embedded timestamps must both be preserved.
- **Substantive variants** (S010–S016, S020–S022): admitted as
  distinct captured representations of the same documentation
  topic, kept separate (compiler vs KRE trees), with variant
  relationships recorded; no canonical merge, no chronology.
- **Secondary/contextual evidence** (S025, R2C-S001): admitted
  only as context, with provenance classification, confidence,
  claim-relative scope, and licensing/retention metadata; never
  citable for language semantics.
- **Provenance metadata** for every admitted representation:
  original URL, requested and embedded capture timestamps, CDX
  digest, stored SHA-256 (response-specific), retrieval URL,
  classification, confidence, duplicate/variant relationship,
  licensing class, and known limitations.
- **Historical evidence confidence** (HIGH/MODERATE) must travel
  with the representation, not be inferred from admission.
- **Licensing/storage restrictions** are admission metadata:
  R2C-S001's full HTML is subject to owner disposition; no
  distribution artifact may enter the public corpus without a
  licensing review.
