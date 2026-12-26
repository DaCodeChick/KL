# 04 — Historical Claim and Ambiguity Audit

## 1. Claim verification (raw HTML, not derived Markdown)

Verdicts: **Verified** = exact in raw source; **Qualified** =
true with a qualification R2 omitted or misstated; **Incorrect** =
raw source contradicts the report wording. All claims are
DOCUMENTED (what the page says), not evidence of implemented
compiler behaviour.

### R2-S001 Configurations

- `Configuration`/`EndConfiguration`, `Info Generate` with
  `Portable` (`.kex`), `CPPCode`, `CCode`, `CHeader`, `Standalone`:
  **Verified**.
- `Info Debug` options `Off|On|Aggressive|Verbose|FastCompile`,
  default `FastCompile` when omitted: **Verified**. `Info Optimize`:
  **Verified** (options Off/On/Maximum/FastCompile).
- `Info UserInterfaceMode`: **Verified**. File/folder inclusion:
  **Verified** as `Info IncludeFile`, `Info OutputFolder`, etc.
- "`Info SetInitCmd`" (`05` §1, `06` AM-15): **Incorrect** — the raw
  page documents **`Info InitCommand`** (e.g.
  `Info InitCommand, MyProgram.Initialize;`). `SetInitCmd` is the
  separate top-level command in R1 S26 only. See F002.

### R2-S002 Function Implementations

- `Function <name>, <return type>` … `EndFunction [name]`,
  `Parameter <name>, <type>`, `Return <value>` required (compiler
  error if absent), exactly one return value, module containment:
  **Verified** (raw wording: "A Function Implementation cannot be
  defined outside of a module").
- R2's "exactly one return value" is source-derived; do not
  generalise to commands.

### R2-S010 Command Implementations (KRE)

- Second, optional `Command` parameter with space-separated options
  `Inline`, `Unchecked`, `OverloadName`, `Export`, `Import`,
  `Stub`, `Predefined`: **Verified**. Descriptions are compiler
  instructions (inlining, overflow-check suppression, same-name
  overloads, library visibility, external code, no-code stub,
  predefined external). R2 correctly does not infer FFI or modern
  generic overloading semantics; `Import`/`Export` here are
  library-visibility/stub mechanisms as documented, not a proven
  foreign-function interface.

### R2-S011 Expressions (KRE) / R2-S015 References (KRE)

- Reference-function catalogue (`EqualRef`, `EqualTarget`,
  `IsNullRef`, `EqualNull`, `NotEqualNull`, `Deref`, `Deref2`,
  `MakeRef`, `TargetOf`, `GetTargetSize`): **Verified**.
- `EqualTarget`/`Deref` single-dereference (first target, not
  ultimate): **Verified** for `Deref` and `EqualTarget`.
- "Supersedes the R1 S21 OLD INFO model" (`05` §4): **Qualified** —
  the KRE page presents a different model without the banner, but
  no explicit supersession or order is documented (F001). Do not
  assert supersession without qualification.

### R2-S012 Flow Control (KRE)

- `While`/`EndWhile`: condition on `While` = pre-test; condition
  on `EndWhile` = post-test, body executed at least once:
  **Verified** (raw: "executed at least once regardless of the
  condition expression").
- Early `Return`: no parameter in Command Implementations, one
  parameter in Function Implementations: **Verified**.
- "Falling off the end is an implicit return" (`05` §5, unqualified):
  **Qualified/overgeneralised** — raw states this only for Command
  Implementations; Function Implementations require `Return`
  (S002). See F004.
- Switch still `**** MORE INFO TO BE WRITTEN ****`; multi-value /
  action switch material present as proposed/unfinished:
  **Verified**.

### R2-S014 Records and Tuples (KRE)

- Boxed (Record) vs unboxed (Tuple); definitions vs instances;
  `Create` command and `Create` function; dot access; unnullable
  reference attributes require a non-null value at creation;
  `UnchangingSize` defaults to default value or zero and then
  cannot change; heap-allocated boxed record cannot contain a
  reference to an embedded/unboxed type: all **Verified** with
  exact qualifications preserved.

### R2-S016 Variables (KRE)

- Capitalised forms; `Increment`/`incr` only, no `inc` anywhere in
  the R2 raw set (word-boundary search): **Verified**.
- SetRef/SetPtr shortcut: **Qualified** — raw prose says `"=#"`,
  the immediately following example uses `x #= y;`. Both forms
  occur in the authentic source; neither R2 report's single form
  is canonical. See F003.

### Landing pages and download listings

- Compiler landing (S023): beta, MSWin-only (Mac/Linux "not quite
  working yet"), SDK required (MS Windows SDK or VS 2008),
  `HaxialCompiler.exe "ExampleProgram.kl" CfgFC`, `.exe` output:
  **Verified**. KRE landing (S024): alpha, MSWin-only,
  `KLCompiler.exe` + `KRE.exe`, `TestProgram.kl` →
  `UntitledProgram.kex`, KRE = "KDX Runtime Environment",
  "probably be renamed to KDX 2": **Verified** (note: the actual
  capture is 2007-12-16, F011).
- Download listings (S006–S009): exact ZIP names verified —
  `HaxialCompiler-0-23…0-27-MSWin.zip` (S006), `a15…a17` (S007),
  `0-23…0-25` (S008), `a15…a22` (S009). Listings are not
  distributions; no implementation detail is inferred from
  filenames.
- Cessation (S026): company unable to continue, suspended,
  software no longer distributed/sold: **Verified**.

## 2. Independent AM mapping assessment

R2 claims 19 entries affected, none resolved. The 19 in the
manifest and in `06` §1 are the same set. Audit verdicts:

| AM | R2 claim | Audit verdict |
|---|---|---|
| AM-03 | KRE landing + new References model | Partially clarifying — supported as context; execution model still undocumented |
| AM-05 | Definitions/embedding (S002, S014) | **Misaligned** — AM-05 is syntax generations; records defs/instances is AM-10. Capitalised forms in KRE pages do bear on AM-05, but R2's stated reason does not |
| AM-06 | New reference model supersedes OLD INFO | **Misaligned/overstated** — AM-06 is the text/array model (`RText` vs `TText`); supersession order unestablished |
| AM-09 | S002 is the missing page | Supported (partially clarifying) |
| AM-10 | S014 fuller records | Supported |
| AM-12 | `Unchecked` option | Supported (partially; checkable-function scope still open) |
| AM-14 | Configurations + landing + listings | Supported (partially; safety-check catalogue still absent) |
| AM-15 | `Info SetInitCmd`, `CfgFC` | **Qualified** — name is `Info InitCommand` (F002); entry-point corroboration stands |
| AM-19 | "Variable declarations"; capitalised forms | **Misdescribed** — AM-19 is sign-vs-operator whitespace tokenisation; S016 adds no such evidence |
| AM-23 | Section "added later"; chronology | **Unsupported** (F001); does not address the reset question at all |
| AM-24 | `#=` shortcut; optional ending names | Partially supported; operator form is contradictory in source (F003) |
| AM-33 | Reference-function catalogue | Supported |
| AM-38 | Reference-function semantics | **Weak** — AM-38 is functions-without-symbol by omission from S07's table; S011's catalogue does not settle omission semantics |
| AM-46 | S014 records | **Weak** — AM-46 is variable initialisation to non-null constants; S014's unnullable-attribute rule is a different question |
| AM-47 | `OverloadName` | **Weak** — AM-47 is variadic commands / parameter-count bounds; overload naming is related but distinct |
| AM-48 | Return semantics | Partially supported (explicit return yes; recursion untouched) |
| AM-50 | Switch still unwritten | Supported (confirms, does not resolve) |
| AM-52 | Boxed/unboxed definition | **Misaligned** — AM-52 is the automatic memory-management algorithm (RC vs tracing); boxed/unboxed definition is AM-10 |
| AM-63 | No `inc` in recovered evidence | Supported (verified by search) |

**Independently verified as genuinely affected (partially
clarifying or confirming): 11** (AM-03, AM-09, AM-10, AM-12,
AM-14, AM-15, AM-24, AM-33, AM-48, AM-50, AM-63). The remaining 8
are misaligned, misdescribed, weak, or unsupported as stated.
**Zero formally resolved** — verified, and correct.

### Coverage of the 60 open questions

R2 did **not** demonstrate coverage of all 60 distinct questions
with residual openness. `06` §2 states "remaining 44 register
entries (of 63)" — that is entry arithmetic (63 − 19), not
question arithmetic (60 − 19 = **41** open questions remaining).
Its enumeration omits six open questions entirely: **AM-02,
AM-04, AM-07, AM-08, AM-11, AM-13** (plus resolved AM-01, AM-30).
AM-02 is arguably affected (S018 lacks the `{ }` TO DO), and
AM-07/AM-17-type generation questions are touched by the KRE
capitalised variants; AM-04, AM-08, AM-11, AM-13 are plausibly
unaffected, but R2 does not say so. `06` §2 also mislabels AM-40
as "operator precedence" (AM-40 is variadic comparisons). See F007.

### Omitted relevant mappings

- AM-02: S018's missing TO DO is direct evidence on the comment
  proposal's presence/absence across captures (chronology-free).
- AM-17 / AM-05: KRE capitalised forms are further generation
  evidence; R2 maps AM-05 for the wrong reason.
- AM-54 (merged into AM-10): S014's unnullable/`UnchangingSize`
  creation rules do address AM-54's sub-question via AM-10; R2
  should state this explicitly rather than leaving AM-54
  unmentioned.

## 3. Newly surfaced uncertainties

| R2 item | Audit assessment |
|---|---|
| 1. KRE vs compiler tree divergence | Genuinely new, well-founded (verified in `03`). Not a duplicate of any AM. |
| 2. Configurations/Function Implementations only under `/kre/` | Genuinely new as a *located-capture* fact (compiler-path CDX empty, incl. unfiltered external check for Configurations). Whether the compiler tree ever had them remains unknown — correctly stated. |
| 3. While/EndWhile implementation status | Genuinely new uncertainty (documented in KRE only). Correctly framed as undetermined. |
| 4. Command options implementation status | Genuinely new uncertainty. Correctly framed. |

Additional uncertainties introduced by the audit (temporary
observation IDs, no permanent AM assignment):

- **R2A-OBS-01:** `=#` vs `#=` internal contradiction in the
  authoritative KRE Variables source (F003).
- **R2A-OBS-02:** Which captured representation (early vs later
  digest) a given feature (e.g. `crtn`, Configured Literal Text)
  belongs to, where capture order is not authorship order.
- **R2A-OBS-03:** Whether the KRE landing capture actually used
  (2007-12-16) differs in status claims from the requested
  2007-11-15 capture — the preserved artifact is the December one.

No new AM identifiers were assigned. These should be incorporated
during specification reconciliation, not by reclassifying the
accepted register.
