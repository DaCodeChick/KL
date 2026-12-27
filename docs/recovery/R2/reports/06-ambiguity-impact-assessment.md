# Phase R2 — Ambiguity-Impact Assessment

**Scope control.** This report assesses *potential* impact only. No
ambiguity-register entry is formally resolved, reclassified or
rewritten. `docs/research/15-ambiguity-register.md` is unchanged, no
new AM identifier is allocated, and no canonical syntax is selected.
All 60 distinct questions with residual openness remain open.

## 1. Method and classification scheme

Every one of the 60 distinct questions with residual openness was
assessed individually against the recovered candidates (raw HTML,
checked through the derived Markdown for navigation). For each row:
the accepted register question and disposition were read first; the
original R1 evidence was noted; each R2 candidate was searched for a
passage addressing *that* question (not merely a related topic);
and a single primary impact classification was assigned.

Primary impact classifications are mutually exclusive:

- **POTENTIALLY RESOLVING** — the candidate evidence, on its own,
  would settle the residual question. (None in this phase.)
- **PARTIALLY CLARIFYING** — a recovered primary source directly
  addresses a sub-question and narrows the evidence base, but the
  residual question remains open.
- **CORROBORATING** — a distinct-digest captured representation
  re-documents (or a complete negative search confirms the absence
  of) the existing R1 evidence, without narrowing the residual
  question. Corroboration is not clarification. Exact
  extracted-body duplicates (R2-S017) do not add a distinct
  representation and are not counted as corroboration.
- **CONTRADICTORY** — the candidate evidence directly contradicts
  a documented fact on the residual question. (None as a primary
  classification; contradictions preserved inside a row, e.g.
  AM-03, AM-05, AM-24, are recorded in the remaining-uncertainty
  column rather than collapsing the row.)
- **CONTEXTUAL ONLY** — the candidate discusses a related topic
  but does not address the specific accepted question.
- **NO NEW EVIDENCE** — investigated; no candidate passage
  addresses the specific accepted question.
- **NOT INVESTIGATED** — investigation was insufficient to make
  a negative claim. (None: all 60 rows were investigated by the
  method above; a row is NO NEW EVIDENCE only where the search was
  completed.)

**Evidence classification** in the matrix: PRIMARY = recovered
primary original Haxial publication; NONE = no candidate passage
for this question; CONTEXTUAL = primary publication, related topic
only.

**Investigation status** is INVESTIGATED for every row.

## 2. Complete primary matrix — all 60 distinct questions with residual openness

Accepted-disposition tokens are from the register (Status column,
with the register's merge rule applied). "R1 evidence" lists the
register's Sources. Passage references are to derived Markdown
files (checked against raw HTML for the key rows); line numbers
are for navigation only.

| AM | Accepted historical question | Accepted disposition | R1 evidence | R2 candidates | Supporting passage / traceable reference | Evidence class | Primary impact | Explanation | Remaining uncertainty | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| AM-02 | Are `{ }` comments still legal, or were they removed for `/* */` + `//` as the TO DO proposes? | AMBIGUOUS | S09 | R2-S018 | R1 S09: `**** TO DO: **** Comments using curly brackets to be removed…`; R2-S018 extracted body (99 vs 100 lines) lacks exactly that TO DO line and nothing else | PRIMARY | PARTIALLY CLARIFYING | Documents that the proposal is present in one captured representation and absent in another; legality of `{ }` comments is not stated in either | Whether `{ }` comments were legal, removed, or merely unproposed in the other capture; absence of a TO DO proves neither abandonment nor implementation | INVESTIGATED |
| AM-03 | Reference model: S21 declares object references removed; its body is the old KRE model. Which parts of S21's target list survive? | CONTRADICTORY | S21, S24, S19 | R2-S015, R2-S011, R2-S024 | R2-S015: no OLD INFO banner, new reference model + reference-function catalogue; R2-S024: KRE = "KDX Runtime Environment" / "KDX 2" | PRIMARY | PARTIALLY CLARIFYING | A distinct captured reference model exists alongside S21's; the generations are both documented | Which parts survive; no supersession or execution model is established; capture order is not authorship order | INVESTIGATED |
| AM-04 | Reference subsets: to be changed to iterators / slice storage method (S20 header); unresolved design issues. Does any subset feature exist in the new model? | AMBIGUOUS / SUPERSEDED | S20 | — | None — `refsubsets.html` is a same-digest page, not fetched; no candidate discusses subsets, iterators or slice storage | NONE | NO NEW EVIDENCE | No recovered passage addresses subsets or the new model | Whether any subset feature exists in the new model | INVESTIGATED |
| AM-05 | Two syntax generations: lowercase `cmd`/`prm`/`var`/`ecmd` (S03, S25, S26) vs capitalised `Command`/`Parameter`/`Variable`/`EndCommand` (S02; also S18, mixed). Aliases? Revisions? Which is canonical? No chronology established. | CONTRADICTORY / AMBIGUOUS | S02, S03, S18, S25, S26 | R2-S002, R2-S010–S016 | R2-S002 `Function <name>, <return type>` / `Parameter <name>, <type>`; R2-S010–S016 capitalised `Command`, `Variable`, `Attribute` forms throughout | PRIMARY | PARTIALLY CLARIFYING | Further capitalised-generation evidence from primary pages (not definitions/embedding — that is AM-10). Both generations are documented in primary sources | Alias vs revision status; canonical form; no chronology is established (capture dates are not revision dates) | INVESTIGATED |
| AM-06 | Text/array model: `RText`/`RNumArray` objects (`Create`, `::`) vs `TText`/`TArray[uint32]` variables (S26). Which is current? | CONTRADICTORY | S15, S13, S26 | R2-S012, R2-S014 | `Variable msg, TText;` (R2-S012); `Attribute name, TText;` (R2-S014). No `RText` or `RNumArray` passage in any R2 candidate (word search: zero hits) | PRIMARY | CONTEXTUAL ONLY | `TText` variable usage is documented in captured KRE pages; no passage compares the two models or states which is current | Which model is current; whether `RText`/`RNumArray` objects exist in any recovered tree | INVESTIGATED |
| AM-07 | Qualification: `.` (S09, S26) vs `::` (S15, S13 bodies). Module name: `MArray` vs `MNumArray`. Command names: `Append`/`Set`/`Get` vs `AppendItem`/`SetItem`/`GetItem`. | CONTRADICTORY / AMBIGUOUS | S09, S13, S15, S26 | — | None — MArray/MText/MURL are same-digest pages, not fetched; no candidate uses `::` for KL qualification or either naming set | NONE | NO NEW EVIDENCE | No recovered passage addresses qualification or the module/command naming conflict | All three sub-conflicts remain open | INVESTIGATED |
| AM-08 | HCLibDoc `C*` classes ↔ `M*` modules mapping; `(T)` generics, `S`/`T` naming, KL binding. Index only. | UNDOCUMENTED | S22, S10 | — | None — HCLibDoc detail pages were not recovered (see `07`); R2-S022 is an index only | NONE | NO NEW EVIDENCE | No candidate contains HCLibDoc class detail | Entire mapping remains index-only | INVESTIGATED |
| AM-09 | Function Implementations page absent. Definition syntax, return semantics, parameter handling (beyond S02's `Function … Return … EndFunction`). | UNDOCUMENTED | S10, S02 | R2-S002 | R2-S002: `Function <name>, <return type>` … `EndFunction [name]`; `Parameter <name>, <type>`; `Return <value>` required at least once (compiler error otherwise); module containment | PRIMARY | PARTIALLY CLARIFYING | The missing page itself is recovered with definition, parameter and return semantics | Reconciliation with S02's sketch; whether the page is complete; implementation status (documentation only) | INVESTIGATED |
| AM-10 | Record-instance creation command and dot-attribute access rules — both `***** TO DO *****`. Includes AM-54's sub-question: how are `UnchangingSize` and unnullable-ref attributes supplied at creation? | UNDOCUMENTED | S19 | R2-S014 | R2-S014: `Create` command and `Create` function; dot access; unnullable-ref attribute requires a non-null value at creation; `UnchangingSize` fixed to default or zero at creation (derived Markdown lines 278–280, 297) | PRIMARY | PARTIALLY CLARIFYING | Creation and dot access are documented in a fuller captured representation, including the AM-54 sub-question | Whether the fuller representation matched a shipping compiler; general creation rules beyond the documented cases | INVESTIGATED |
| AM-11 | No-crash claim vs pointer crashes and disableable safety checks. | CONTRADICTORY | S05, S18 | R2-S013 | R2-S013 "Crashes" section: "by definition impossible for a KL program to crash (unless safety checks are disabled)"; runtime may crash; error message instead of termination. Pointer-access crash statement is in the duplicate R2-S017 (S24) | PRIMARY | CORROBORATING | A distinct-digest KRE capture re-documents the qualified no-crash claim (safety checks enabled); it does not address disableable-check mechanics | Whether safety checks can be disabled, and how; pointer-crash qualification in the new model | INVESTIGATED |
| AM-12 | `Checked`/`Unchecked`: which functions are checkable? What does unchecked do (wrap/truncate)? Is "circular add" the only circular operation, and what is its syntax/name? | UNDOCUMENTED | S07, S01 | R2-S010 | R2-S010 "Options for Command Implementations": `Unchecked` — "not generate code that checks for arithmetic overflow within this Command Implementation" (line 240) | PRIMARY | PARTIALLY CLARIFYING | Command-level `Unchecked` option is documented; expression-level `Checked`/`Unchecked[expr]` are already in R1 S07 and reproduced in R2-S011/S021 | Which functions are checkable; wrap/truncate semantics; circular-add scope and syntax | INVESTIGATED |
| AM-13 | Division by zero, modulo sign rules, negative-division rounding, `Power` domain, floating-point NaN/±∞/subnormals/rounding mode, shift overflow, `MulDiv` precision, `InvSign[0]`, `RndToInt` ties. | UNDOCUMENTED | S07, S11, S25 | — | None — R2-S011/S021 expression tables reproduce R1 S07 entries without any of these edge-case passages | NONE | NO NEW EVIDENCE | No candidate passage addresses any listed edge case | All listed edge cases remain undocumented | INVESTIGATED |
| AM-14 | `Configurations` page absent: safety-check catalogue/defaults, portable-executable format and verification procedure, compiler invocation. | UNDOCUMENTED | S05, S10 | R2-S001, R2-S006–S009, R2-S023, R2-S024 | R2-S001: `Info Generate` (Portable `.kex`, CPPCode, CCode, CHeader, Standalone), `Info Debug`, `Info Optimize`; R2-S023 invocation `HaxialCompiler.exe "ExampleProgram.kl" CfgFC` | PRIMARY | PARTIALLY CLARIFYING | Configurations and invocation are documented; no safety-check catalogue, portable format definition or verification procedure was recovered | Safety-check catalogue/defaults; portable-executable format; verification procedure | INVESTIGATED |
| AM-15 | Entry point (`SetInitCmd` — S26 only), `import`/`include`/`use`/linking, top-level rules, file-extension rules. | UNDOCUMENTED | S26, S10 | R2-S001, R2-S023, R2-S024, R2-S005 | R2-S001: `Info InitCommand, MyProgram.Initialize;` (not `Info SetInitCmd`); R2-S023 `CfgFC` invocation; R2-S005 example uses the distinct top-level `SetInitCmd` | PRIMARY | PARTIALLY CLARIFYING | Entry-point configuration and invocation are documented; the `Info InitCommand` / `SetInitCmd` distinction is preserved | import/include/use/linking, top-level and extension rules remain undocumented | INVESTIGATED |
| AM-16 | Is there a reserved-keyword set distinct from command names? | UNDOCUMENTED | (no list anywhere) | — | None — no candidate lists reserved keywords | NONE | NO NEW EVIDENCE | No recovered passage defines a keyword set | Whether a reserved set exists | INVESTIGATED |
| AM-17 | Does the first-character rule (lowercase/`_`, no digit) apply to all names or only variables/locations? Capitalised commands/types/records coexist. | AMBIGUOUS | S09 vs S25/S08/S19/S03 | R2-S002, R2-S014, R2-S016 | Capitalised `Function`, `Parameter`, `Variable`, `Attribute`, `Command` throughout R2-S002/S014/S016 | PRIMARY | PARTIALLY CLARIFYING | Further primary examples of capitalised commands/types/records coexist with the lowercase first-character rule as stated for variables/locations | The rule's scope (all names vs variables/locations only) is not stated in any candidate | INVESTIGATED |
| AM-18 | Maximum name length: documented only as "within 63 to 255". | UNDOCUMENTED | S25 | — | None — no candidate states an exact maximum | NONE | NO NEW EVIDENCE | No recovered passage gives an exact value | Exact maximum remains undocumented | INVESTIGATED |
| AM-19 | Sign-vs-operator whitespace rule (`-3` vs `- 3`, `9-1`) — precise tokenisation, and interaction with `++`/`--` and `**`. | PARTIALLY RESOLVED | S11, S07, S25 | — | None — R2-S016/S019 contain no tokenisation passage on sign-vs-operator whitespace (capitalised forms are AM-05/AM-17 evidence, not this question) | NONE | NO NEW EVIDENCE | No candidate passage addresses precise tokenisation or `++`/`--`/`**` interaction | General tokenisation remains ambiguous; residual question open | INVESTIGATED |
| AM-20 | Does `//` act as a word separator, and may it appear mid-command before `;`? | UNDOCUMENTED | S09 | R2-S018 | R2-S018 reproduces the S09 `//` comment discussion (single-line comments begin with `//`) with the sole TO DO difference; no separator / mid-command passage | PRIMARY | NO NEW EVIDENCE | The near-duplicate capture adds no passage on separator or mid-command use | Both sub-questions remain undocumented | INVESTIGATED |
| AM-21 | Which floating-point type does a fractional/scientific literal take? | UNDOCUMENTED | S11, S25 | R2-S019 | R2-S019 is a one-line variant of S11 (missing `crtn` name only); no floating-point type passage added | PRIMARY | NO NEW EVIDENCE | No candidate passage states the type a fractional/scientific literal takes | Type assignment remains undocumented | INVESTIGATED |
| AM-22 | Grave accent U+0060: forbidden literally, but its name cell is blank in both forbidden lists and no name exists in the character-name listing. | UNDOCUMENTED | S11, S12 | R2-S019, R2-S020 | R2-S019/R2-S020 forbidden lists reproduce the blank name cell for `0x0060` Grave accent; no name is supplied | PRIMARY | NO NEW EVIDENCE | Near-duplicate captures reproduce the same blank; no candidate supplies a name | Name remains missing | INVESTIGATED |
| AM-23 | Can a text configuration (`~~"…"`) be reset to the default normal form? | UNDOCUMENTED | S12 | R2-S020 | R2-S020 lacks the Configured Literal Text Sequences section present in R1 S12; no reset passage in either representation | PRIMARY | NO NEW EVIDENCE | Absence of the section in one captured representation does not address reset; capture order does not establish addition/removal | Whether reset is possible remains undocumented | INVESTIGATED |
| AM-24 | Paired full/shortcut spellings documented. Residual: are pairs distinct registered names or case-insensitive aliases? | PARTIALLY RESOLVED | S25, S08, S07, S09 | R2-S002, R2-S014, R2-S016 | R2-S016 capitalised/shortcut pairs; R2-S002 `EndFunction [name]` optional name; R2-S016 SetRef/SetPtr shortcut: prose `=#`, example `x #= y;` (R2A-OBS-01) | PRIMARY | PARTIALLY CLARIFYING | Paired spellings and optional ending names are documented in captured KRE pages; the alias mechanism is not stated | Distinct names vs case-insensitive aliases; the `=#`/`#=` contradiction is preserved, neither form canonical | INVESTIGATED |
| AM-25 | `enum` semantics: auto-numbering? type vs named constants? conversion? Only one example exists. | UNDOCUMENTED | S06 | — | None — no candidate is an Error Management / `enum` page | NONE | NO NEW EVIDENCE | No recovered passage on `enum` semantics | All sub-questions remain beyond the single example | INVESTIGATED |
| AM-26 | Named-parameter `name: value` — interaction with expressions, `:` in other contexts. | UNDOCUMENTED | S03 | R2-S010 | R2-S010 adds only the Options section; no named-parameter passage | PRIMARY | NO NEW EVIDENCE | No candidate passage addresses named parameters or `:` interaction | Interaction remains undocumented | INVESTIGATED |
| AM-27 | `@output` shortcut (`TestCommand 123, @pizzaNum;`) — TO DO in S25; available or not? | UNDOCUMENTED (proposed) | S25 | R2-S016 | R2-S016 reproduces the same `**** TO DO: Support a shortcut… @pizzaNum` text as R1 S25 | PRIMARY | NO NEW EVIDENCE | The shortcut remains a TO DO proposal in the recovered capture; availability is not documented | Whether `@output` was ever supported | INVESTIGATED |
| AM-28 | Unary no-bracket function binding/chaining beyond `Not Equal[a,b]` examples. | UNDOCUMENTED | S07 | R2-S011, R2-S021 | R2-S011/S021 reproduce the S07 binding discussion without new binding/chaining examples | PRIMARY | NO NEW EVIDENCE | No candidate passage extends binding/chaining beyond the documented examples | Binding/chaining beyond examples remains undocumented | INVESTIGATED |
| AM-29 | No formal grammar exists. What counts as compile-time-determinable (initial values, type expressions, `aso`)? | UNDOCUMENTED | All | — | None — no candidate provides a grammar; compile-time statements in R2-S014/S016 are type/attribute-local, not a general rule | NONE | NO NEW EVIDENCE | No recovered passage defines compile-time determinability in general | Grammar and general criterion remain to be reconstructed, not assumed | INVESTIGATED |
| AM-31 | S25 table gives `TBool` size 1 (min 0, max 1); prose says size is not precisely defined (may be 8/32 bits; `TBool8` precise). Effective size when `TBool8` is not used? | PARTIALLY RESOLVED | S25 | R2-S016 | R2-S016 (KRE Variables capture) reproduces the S25 `TBool` table/prose statements (seven `TBool` occurrences across four lines in the derived text); R2-S017 is an exact extracted-body duplicate of S24, which contains no `TBool` statements | PRIMARY | NO NEW EVIDENCE | The recovered capture reproduces the same statements; neither statement resolves effective size | Effective size when `TBool8` is not used remains ambiguous | INVESTIGATED |
| AM-32 | Default text format is "usually UTF8". Is it guaranteed? | AMBIGUOUS | S24 | R2-S017 | R2-S017 reproduces S24's text-format statements unchanged (duplicate capture) | PRIMARY | NO NEW EVIDENCE | No candidate passage upgrades "usually" to a guarantee | Whether UTF8 is guaranteed remains ambiguous | INVESTIGATED |
| AM-33 | `TAny` runtime-check functions (unnamed); reference comparison catalogue; `EqualNull` used but never defined. | UNDOCUMENTED | S24, S07, S18 | R2-S011, R2-S015, R2-S021 | Reference-function catalogues in R2-S011/S021/S015 (`EqualRef`, `EqualTarget`, `EqualNull`, `Deref`, …) with single-dereference semantics for `Deref`/`EqualTarget` | PRIMARY | PARTIALLY CLARIFYING | `EqualNull` and the comparison catalogue are now defined in captured variants | `TAny` runtime-check function names/semantics remain undocumented | INVESTIGATED |
| AM-34 | Are storage methods enforced at compile time or only by runtime errors (e.g. Constant Size overflow)? | UNDOCUMENTED | S24 | R2-S017 | R2-S017 reproduces S24's storage-method statements unchanged (duplicate capture) | PRIMARY | NO NEW EVIDENCE | No candidate passage states enforcement timing | Compile-time vs runtime enforcement remains undocumented | INVESTIGATED |
| AM-35 | General conversion rules (integer sizes/signedness, int↔float, text↔number, boolean); what "compatible" parameters means. | UNDOCUMENTED | S07, S13, S08 | — | None — no candidate states general conversion or compatibility rules | NONE | NO NEW EVIDENCE | No recovered passage on conversions | Conversion rules remain undocumented | INVESTIGATED |
| AM-36 | Silent upgrading (S25) vs overflow checking width (S01). Upgrading permitted, not guaranteed — is checking at the declared width when not upgraded, and for other widths? | PARTIALLY RESOLVED | S25, S01 | — | None — no candidate passage on upgrading or checking width | NONE | NO NEW EVIDENCE | No recovered passage addresses the non-upgrade case | Non-upgrade checking width remains undocumented | INVESTIGATED |
| AM-37 | Infix re-bracketing to "minimally-bracketed form" (S07) — does rearrangement preserve overflow/error behaviour? | UNDOCUMENTED | S07 | R2-S011, R2-S021 | R2-S011/S021 reproduce the S07 re-bracketing discussion without an overflow/error-preservation passage | PRIMARY | NO NEW EVIDENCE | No candidate passage addresses preservation of overflow/error behaviour | Preservation remains undocumented | INVESTIGATED |
| AM-38 | Functions without a symbol: determined by omission from S07's table (`InvSign`, `Clamp`, `If`, …). | INFERRED (by omission; unresolved) | S07 | R2-S011, R2-S021 | Function tables in R2-S011/S021 list functions (including reference functions) without a symbol-omission criterion passage | PRIMARY | CONTEXTUAL ONLY | A fuller function catalogue is related context; the omission criterion itself is not stated or settled by any candidate | Whether omission from the symbol table determines symbol-lessness remains inferred only | INVESTIGATED |
| AM-39 | `If[cond,t,f]` laziness; `And`/`Or` short-circuiting; operand evaluation order in prefix form. | UNDOCUMENTED | S07 | R2-S011, R2-S021 | R2-S011/S021 reproduce the S07 `If`/`And`/`Or` entries without laziness, short-circuit or evaluation-order passages | PRIMARY | NO NEW EVIDENCE | No candidate passage addresses evaluation semantics | All three sub-questions remain undocumented | INVESTIGATED |
| AM-40 | Variadic comparisons: does `Less[a,b,c]` mean `a<b`, `b<c`, or a chain? | AMBIGUOUS | S07 | — | None — `oper-prec.html` is a same-digest page, not fetched; no candidate discusses variadic comparisons. (Not operator precedence: AM-40 is variadic comparisons.) | NONE | NO NEW EVIDENCE | No recovered passage addresses `Less[a,b,c]` or chain semantics | Meaning of variadic comparisons remains ambiguous | INVESTIGATED |
| AM-41 | `IsEmpty`/`GetSize`/`GetCount`/`GetMax*` — applicable types and units. Residual: is `GetSize` on text bytes or characters, and which types apply? | PARTIALLY RESOLVED | S07, S24, S18, S26 | R2-S011, R2-S021 | R2-S011/S021 reproduce the S07 `GetSize` entry ("size of the specified text attribute (or other applicable type)") with no unit stated | PRIMARY | NO NEW EVIDENCE | No candidate passage states a unit for `GetSize` on text or the applicable types | `GetSize` on text (bytes vs characters) and applicability remain open | INVESTIGATED |
| AM-42 | Declaration placement rules; do parameters and locals share one namespace? May `var` appear after statements (S26 implies yes)? | UNDOCUMENTED / INFERRED | S25, S03, S26 | R2-S002, R2-S016 | R2-S002 `Parameter` declarations and R2-S016 `var` forms; no placement or namespace-sharing rule passage | PRIMARY | NO NEW EVIDENCE | No candidate passage states placement rules or namespace sharing | Placement remains undocumented; shared namespace remains inferred only | INVESTIGATED |
| AM-43 | Are `src*`/`dst*`/`sd*` parameter-naming conventions enforced (read-only/write-only targets)? | UNDOCUMENTED | S03 | R2-S010 | R2-S010 adds only the Options section; no `src*`/`dst*`/`sd*` passage | PRIMARY | NO NEW EVIDENCE | No candidate passage addresses naming-convention enforcement | Enforcement remains undocumented (convention only) | INVESTIGATED |
| AM-44 | Does an unqualified name resolve to a command in the same module? | UNDOCUMENTED | S03, S08/S26 | R2-S002 | R2-S002 states a Function Implementation cannot be defined outside a module; no unqualified-name resolution rule | PRIMARY | NO NEW EVIDENCE | Module containment is a different question from unqualified name resolution | Resolution rule remains undocumented | INVESTIGATED |
| AM-45 | Forward references: deferred for tuples (S19); general rules for commands/records? | UNDOCUMENTED | S19 | R2-S014 | R2-S014 documents fuller record/tuple creation; no forward-reference passage (word search: only "forward slash") | PRIMARY | NO NEW EVIDENCE | No candidate passage states general forward-reference rules | General rules remain undocumented beyond tuples | INVESTIGATED |
| AM-46 | May a reference variable be initialised to a non-null constant? | UNDOCUMENTED | S21 (old: only `null`) vs S19/S26 | R2-S014 | R2-S014: `Variable p4, Ref TPerson, Create[TPerson]; {LEGAL}` vs `p2, Ref TPerson, null; {ILLEGAL}`; unnullable-ref *attribute* creation requires a non-null value (line 278) | PRIMARY | CONTEXTUAL ONLY | The `Create[TPerson]` example is related but is not a constant initialisation; S016 requires initial values be compile-time constants. The attribute rule is a different question (record creation) | Whether a non-null *constant* may initialise a reference variable remains undocumented | INVESTIGATED |
| AM-47 | Variadic commands? Minimum/maximum parameter counts on invocation? | UNDOCUMENTED | S07 (functions only) | R2-S010 | R2-S010 `OverloadName` option only; no variadic-command or parameter-count passage | PRIMARY | CONTEXTUAL ONLY | Overload naming is related to command invocation but distinct from variadic commands / count bounds | Variadic commands and count bounds remain undocumented | INVESTIGATED |
| AM-48 | Recursion? Explicit return from a command implementation? | UNDOCUMENTED | — | R2-S002, R2-S012 | R2-S002: `Return <value>` required in Function Implementations; R2-S012 Early Return: no parameter in Command Implementations, one parameter in Function Implementations; implicit return only for Command Implementations | PRIMARY | PARTIALLY CLARIFYING | Explicit return semantics are documented in both implementation types | Recursion remains untouched by any candidate | INVESTIGATED |
| AM-49 | May `goto` jump into/out of `if`/`repeat` sections or over `var` declarations? | UNDOCUMENTED | S08 | R2-S012 | R2-S012 "Unconditional Goto": goto must stay within the same Command Implementation; no into/out-of-section or over-`var` passage | PRIMARY | NO NEW EVIDENCE | Same-Implementation restriction is not the asked question | All three jump forms remain undocumented | INVESTIGATED |
| AM-50 | `switch` semantics. Residual: fall-through vs grouping, `default` required?, expression values?, case exclusivity? | UNDOCUMENTED / PROPOSED | S08, S23 | R2-S012 | R2-S012 Switch section still `**** MORE INFO TO BE WRITTEN ****`; multi-value/action switch material present as proposed/unfinished | PRIMARY | CORROBORATING | A distinct-digest KRE capture confirms the Switch section was still unwritten in that representation; no semantics are settled | All residual sub-questions remain open; syntax documented in two differing forms | INVESTIGATED |
| AM-51 | `translate`: multi-value `aso 2 5 7, 20;` vs `aso (2,5,7), 20;` — page itself undecided; page is TO DO. | AMBIGUOUS | S23 | — | None — `translate.html` is a same-digest page, not fetched | NONE | NO NEW EVIDENCE | No candidate passage on `translate`/`aso` | Both forms remain undecided in the only source | INVESTIGATED |
| AM-52 | Automatic memory management algorithm (RC vs tracing), cycles, finalisation, destruction timing. | UNDOCUMENTED | S05 | R2-S013, R2-S014 | R2-S013 Memory Allocation: object destroyed "when there are no more references to it", deallocated "immediately or promptly" — no algorithm (RC vs tracing) stated; R2-S014 boxed/unboxed is AM-10 evidence | PRIMARY | NO NEW EVIDENCE | The "no more references" wording is not an algorithm statement; no candidate identifies RC vs tracing, cycles or finalisation | Algorithm, cycles, finalisation, timing remain undocumented | INVESTIGATED |
| AM-53 | What counts as an "object" for automatic destruction; allocation model of `TArray`/`TText` variables. | AMBIGUOUS | S05, S24, S19 | R2-S013, R2-S017 | R2-S013/R2-S017 reproduce the S05/S24 object/destruction statements; no definition of "object" or `TArray`/`TText` allocation model added | PRIMARY | NO NEW EVIDENCE | No candidate passage defines "object" or the allocation model | Both remain ambiguous/undocumented | INVESTIGATED |
| AM-55 | Pointer access enforcement (who may use pointers), provenance/aliasing, 32- vs 64-bit selection. | UNDOCUMENTED | S24, S18 | R2-S021 | R2-S021 lacks the pointer-symbol table and pointer-related wording present in R1 S07; no pointer-enforcement passage in any candidate | PRIMARY | NO NEW EVIDENCE | Absence of pointer material in a captured variant does not address enforcement, provenance or bit-width | All three sub-questions remain undocumented | INVESTIGATED |
| AM-56 | `MError` constants (`kError.*`, `kOption.*`, `kModule.*`) and module-ID assignments — referenced, never defined. | UNDOCUMENTED | S06, S13, S15 | — | None — no candidate defines `kError.*`/`kOption.*`/`kModule.*` (word search: zero hits) | NONE | NO NEW EVIDENCE | No recovered passage defines these constants | Constants and module IDs remain undefined | INVESTIGATED |
| AM-57 | On error, is the remainder of the *command* (S01) or the *implementation* (S06 examples) skipped? | AMBIGUOUS | S01, S06 | — | None — no candidate is an Error Management / Arithmetic Overflow page | NONE | NO NEW EVIDENCE | No recovered passage on error-skipping scope | Command vs implementation scope remains ambiguous | INVESTIGATED |
| AM-58 | `Finally` placement, uniqueness, and whether `ContinueError`/`CancelError` apply inside it. | UNDOCUMENTED | S06 | — | None — no candidate discusses `Finally`/`ContinueError`/`CancelError` (word search: zero hits) | NONE | NO NEW EVIDENCE | No recovered passage on `Finally` | All sub-questions remain undocumented | INVESTIGATED |
| AM-59 | Diagnostic model: formats, recovery, compile-time vs runtime error classification. | UNDOCUMENTED | S03, S12, S25 | — | None — no candidate states a diagnostic model | NONE | NO NEW EVIDENCE | No recovered passage on diagnostic formats, recovery or classification | Diagnostic model remains undocumented | INVESTIGATED |
| AM-60 | MURL: URL grammar, escaping, scheme list, error model. TOC only. | UNDOCUMENTED | S16 | — | None — `MURL.html` is a same-digest page, not fetched | NONE | NO NEW EVIDENCE | No candidate contains MURL detail | URL grammar and error model remain TOC-only | INVESTIGATED |
| AM-61 | Number-style constants (`kDecimal`, `kHexadecimal`, `kDigitGrouping3`, `kMinWholeDigits8`, `kRadixPrefix`, `kBinary`) and `AppendUInt32`/`AppendDecInt` options — S26/S22 only. | UNDOCUMENTED | S26, S22, S15 | R2-S012 | R2-S012 examples use `MText.AppendUInt32 msg, x, kDecimal;` (lines 372, 386, 401, 437, 451) | PRIMARY | CONTEXTUAL ONLY | A usage example confirms `kDecimal` in a captured example; no definition or options catalogue for the constants/`Append*` functions | Constant semantics and `AppendUInt32`/`AppendDecInt` options remain undocumented | INVESTIGATED |
| AM-62 | S17's `Operator Precedence_files/op-pref-form.gif` is absent; one precedence-form image is unrecoverable. | UNDOCUMENTED (lost evidence) | S17 | — | None — no candidate recovers the image; `Operator Precedence_files/*` CDX query returned 0 captures in the recorded queries | NONE | NO NEW EVIDENCE | No recovered artifact contains the precedence-form image | Image remains unrecovered within the investigated scope | INVESTIGATED |
| AM-63 | `inc` spelling: S06's retry example uses `inc retryCount;`; S25 documents only `Increment`/`incr`. Third spelling or example error? | UNDOCUMENTED | S06, S25 | R2-S016, R2-S012 | Word-boundary search of all 26 recovered candidates: `inc` zero hits; only `Increment`/`incr` (e.g. R2-S016, R2-S012) | PRIMARY | CORROBORATING | Complete negative search across the recovered set corroborates that no recovered page uses `inc`; it does not decide third-spelling vs example error | Whether S06's `inc` is a third spelling or an example error remains undocumented | INVESTIGATED |

## 3. Separate accounting (not in the 60-row matrix)

- **AM-01** — Fully resolved (owner authority: `KL-old/ref/` is the
  correct corpus). No R2 impact; excluded from the 60 rows.
- **AM-30** — Fully resolved by primary evidence (prefix, KL
  shortcut and C++ parenthesised forms all mean 18). No R2 impact;
  excluded from the 60 rows.
- **AM-54** — Merged into AM-10 (retained for history). Its
  sub-question (how `UnchangingSize` and unnullable-ref attributes
  are supplied at record-instance creation) is assessed under
  AM-10 in the matrix, where R2-S014 answers it as documented
  above. AM-54 is not a distinct row and is not double-counted.

Register totals verified against
`docs/research/15-ambiguity-register.md`: 63 entries; 2 fully
resolved, 5 partially resolved, 55 exclusively unresolved, 1
merged; 62 distinct questions; 60 distinct questions with residual
openness. The matrix above has exactly 60 primary rows.

## 4. Impact totals (exclusive, recomputed from §2)

| Primary impact | Count |
|---|---|
| POTENTIALLY RESOLVING | 0 |
| PARTIALLY CLARIFYING | 12 (AM-02, AM-03, AM-05, AM-09, AM-10, AM-12, AM-14, AM-15, AM-17, AM-24, AM-33, AM-48) |
| CORROBORATING | 3 (AM-11, AM-50, AM-63) |
| CONTRADICTORY | 0 |
| CONTEXTUAL ONLY | 5 (AM-06, AM-38, AM-46, AM-47, AM-61) |
| NO NEW EVIDENCE | 40 |
| NOT INVESTIGATED | 0 |
| **Total** | **60** |

Zero entries are formally resolved. The earlier R2B "11 supported /
49 not supported" distribution is superseded: it included AM-05
for the wrong reason (records/embedding — that is AM-10) and AM-46
as "as AM-10", and it omitted AM-03, AM-11, AM-17, AM-50 and AM-63
from the affected set while mislabelling AM-40 as operator
precedence.

## 5. New observations and historical uncertainties preserved

1. **KRE vs compiler tree divergence**: the two trees contain
   overlapping and substantively divergent historical
   representations (e.g. reference-function placement; Records
   completeness). Which tree reflects the shipping compiler is not
   documented; authorship chronology, development relationship,
   version association and relative authority remain undetermined.
2. **Configurations / Function Implementations recovery scope**:
   located only under `/kre/` (R2-S001, R2-S002). Whether the
   compiler tree ever had them remains unknown — absence in the
   recorded CDX queries is not proof of non-existence.
3. **While/EndWhile implementation status**: documented in R2-S012
   only; whether `While` was in the compiler version is
   undetermined.
4. **Command options implementation status**: the `Command`
   second-parameter options (R2-S010) have no counterpart in the
   R1 Command Implementations page; implemented vs planned is
   undocumented.
5. **R2A-OBS-01** — `=#` vs `#=` internal contradiction in the
   KRE Variables source (R2-S016: prose `=#`, example `x #= y;`).
   Preserved as recovered; no canonical form selected.
6. **R2A-OBS-02** — Which captured representation (early vs later
   digest) a given feature (e.g. `crtn`, Configured Literal Text)
   belongs to, where capture order is not authorship order.
   Preserved; no feature is assigned to a representation by date.
7. **R2A-OBS-03** — The KRE landing capture actually used
   (2007-12-16, embedded/CDX `20071216052145`) differs in date
   from the requested 2007-11-15 capture; the preserved artifact
   is the December one. Its status claims are assessed as the
   December capture's, not as the requested capture's.

These are recorded as observations only; no new AM identifiers are
assigned in this phase.

## 6. Bottom line

12 of 60 open questions are PARTIALLY CLARIFYING, 3 CORROBORATING
and 5 CONTEXTUAL ONLY; 40 have NO NEW EVIDENCE; **zero are
resolved** and none is POTENTIALLY RESOLVING. Formal disposition
remains a later-phase matter (R3/R4 after R2C/R2D and formal R2
acceptance).
