# Phase R2 — Candidate Catalogue

Machine-readable form: `../manifests/SOURCE-MANIFEST.json` (hashes,
sizes, URLs, classifications verified in `08`). 26 candidates:
25 PRIMARY — ORIGINAL HAXIAL PUBLICATION, 1 SECONDARY — RETROSPECTIVE.

## A. Previously unknown documentation (Priority A)

| ID | Title | Original URL | Capture | Duplicate class |
|---|---|---|---|---|
| R2-S001 | Configurations | `www.haxial.com/products/kre/docs/configurations.html` | 20080907191614 | DISTINCT |
| R2-S002 | Function Implementations | `www.haxial.com/products/kre/docs/func-impls.html` | 20081121040833 | DISTINCT |
| R2-S003 | MFile module (contents) | `www.haxial.com/products/compiler/docs/MFile.html` | 20080605011111 (requested 20080605011122) | DISTINCT |

## B. KRE documentation variants (Priority B)

| ID | Title | Capture | Variant |
|---|---|---|---|
| R2-S010 | Command Implementations | 20081121022402 | SUBSTANTIVE (adds "Options" section) |
| R2-S011 | Expressions | 20080907193003 | SUBSTANTIVE (reference-function catalogue in Expressions) |
| R2-S012 | Flow Control | 20081121055938 | SUBSTANTIVE (While, Early Return) |
| R2-S013 | Design Philosophy and Advantages | 20080907191720 | SUBSTANTIVE (audience/C++ polemic) |
| R2-S014 | Records and Tuples | 20081121014653 | SUBSTANTIVE (much fuller) |
| R2-S015 | References | 20081121055343 | SUBSTANTIVE (new model; no OLD INFO banner) |
| R2-S016 | Variables | 20081121030500 | SUBSTANTIVE (capitalised forms; SetRef/SetPtr shortcut contradictory in source: prose `=#`, example `x #= y;`) |

## C. Compiler-tree early captures (Priority B)

| ID | Title | Capture | Variant |
|---|---|---|---|
| R2-S017 | Variable/Attribute Types | 20080605083935 | EXACT-EXTRACTED-BODY DUPLICATE of R1 S24 |
| R2-S018 | General Syntax | 20080605083958 | SUBSTANTIVE HISTORICAL VARIANT (ONE-LINE CONTENT DIFFERENCE) of R1 S09 (lacks the `**** TO DO ****` comment-removal proposal) |
| R2-S019 | Literal Numbers | 20080605084000 | SUBSTANTIVE HISTORICAL VARIANT (ONE-LINE CONTENT DIFFERENCE) of R1 S11 (lacks the `crtn` character name, 0x000D Carriage return) |
| R2-S020 | Literal/Quoted Text | 20080605084007 | SUBSTANTIVE (this captured representation lacks the Configured Literal Text Sequences section present in R1 S12; revision order undetermined) |
| R2-S021 | Expressions | 20080605083715 | SUBSTANTIVE variant of R1 S07: pointer-symbol table and pointer-related wording present in R1 S07 are absent here; reference-function catalogue and 'Defining Your Own Functions' section present here are absent in R1 S07; setting examples use lowercase `set` |
| R2-S022 | Compiler Documentation index | 20080604082520 | SUBSTANTIVE (module list differs from R1 S10 capture: MFile present; MImage/MWindow/MNetwork to-be-added; MSocket present in R1 S10 and absent here; also lacks Configurations, Function Implementations, Pointers, Command and Function References, Measurement Units, Criticisms of Other Languages, and Standard Library Reference links present in R1 S10; MURL/MGUI/MCLI/MJPEG/MRegex descriptions differ in wording) |

## D. Product pages and downloads (Priority D/E)

| ID | Title | Capture |
|---|---|---|
| R2-S023 | Haxial Compiler landing page | 20081011045229 |
| R2-S024 | KRE landing page | 20071216052145 (requested 20071115181625) |
| R2-S006 | Compiler download directory (0-23…0-27) | 20081011231332 |
| R2-S007 | Compiler download directory (a15…a17) | 20080604082525 |
| R2-S008 | KRE download directory | 20080725184710 |
| R2-S009 | KRE download/old (a15…a22) | 20081121054419 |
| R2-S026 | Haxial home page — cessation announcement | 20090803062008 |

## E. Example program and secondary source

| ID | Title | Capture | Note |
|---|---|---|---|
| R2-S004 | ExampleProgram.kl.txt (playback wrap) | 20080604082514 | Archive-infrastructure variant |
| R2-S005 | ExampleProgram.kl.txt (`id_` raw) | 20080604082514 | Content-identical to R1 S26 after CRLF/blank-line normalisation |
| R2-S025 | Haxial KDX — History (technowiki) | live, 2026 | SECONDARY — RETROSPECTIVE; contextual only |

## Not candidates

Failed retrievals recorded in `../manifests/RETRIEVAL-LOG.jsonl` only:
HCLibDoc detail samples `104233DB.htm` and `109F5A00.htm` (HTTP 404
in the recorded retrieval attempts), `haxial.fandom.com/wiki/KL`
(HTTP 403 — access refused; no retry). The 404/403 results establish
absence in the recorded attempts only, not non-existence in any
archive. No artifact was classified REJECTED: every stored artifact
is authentic historical material.
