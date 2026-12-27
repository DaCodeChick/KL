# Phase R2 — Language, Compiler and Runtime Evidence Recovered

All claims below are source-derived from raw captures in `../raw/`
(cited by candidate ID); none resolves an ambiguity-register entry
formally — see `06`.

## 1. Configurations (R2-S001, previously unknown)

The only Configurations page, under `/kre/` only. Documents the
`Configuration`/`EndConfiguration` block and `Info` commands:

- `Info Generate, <Portable|CPPCode|CCode|CHeader|Standalone>` —
  output targets, including ".kex" (Portable) and C/C++ code
  generation.
- `Info Debug, <Off|On|Aggressive|Verbose|FastCompile>` (default
  `FastCompile`), `Info Optimize`, `Info UserInterfaceMode`.
- `Info InitCommand` (initialisation command; spelled
  `Info InitCommand` in both the heading and the example in the raw
  capture — the earlier `Info SetInitCmd` wording in this report was
  an R2 transcription error) and file/folder inclusion commands.

This is the primary new evidence for compiler configuration (AM-14,
AM-15).

## 2. Function Implementations (R2-S002, previously unknown)

The only Function Implementations page, under `/kre/` only:

- `Function <name>, <return type>` … `EndFunction [name]`;
  exactly one return value; `Return <value>` required at least once;
  `Parameter <name>, <type>` declarations.
- Function Implementations must be inside a `Module`/`EndModule`.
- This is the principal new evidence on function implementation
  semantics (AM-09, AM-48, AM-24, AM-05).

## 3. Command implementation options (R2-S010)

The KRE variant adds an "Options for Command Implementations"
section: a second parameter to `Command` selecting `Inline`,
`Unchecked`, `OverloadName`, `Export`, `Import`, `Stub` or
`Predefined` — evidence on the `Unchecked` option (AM-12). The
`OverloadName` option is contextual only for AM-47 (variadic
commands / minimum-maximum parameter counts): no passage on
variadic commands or parameter-count bounds was recovered. The R1
S03 version has no such section.

## 4. Records, tuples and references (R2-S014, R2-S015, R2-S011)

- **Records/Tuples (R2-S014)**: boxed (Record) vs unboxed (Tuple);
  definitions vs instances; `Create` command/function; dot access;
  unnullable reference attributes requiring a value at creation;
  `UnchangingSize` attributes fixed (default or zero) at creation;
  a heap-allocated boxed record type cannot contain a reference to an
  embedded/unboxed type (AM-10; AM-05 and AM-24 via capitalised
  paired forms). The unnullable-attribute creation rule does not
  answer AM-46 (initialising a reference variable to a non-null
  constant) or AM-52 (automatic memory-management algorithm) — see
  `06`.
- **References (R2-S015)**: a parallel variant of the R1 S21 page
  that carries no "OLD INFO" banner and presents a different
  reference model — reference-function catalogue including `MakeRef`,
  `TargetOf`, `GetTargetSize`, `EqualNull`, `NotEqualNull` (AM-03,
  AM-33). Whether it supersedes, replaces, or merely parallels the
  R1 S21 model is undetermined; no supersession is asserted.
- **Expressions (R2-S011)**: reference-function catalogue placed in
  Expressions itself, with single-dereference semantics for
  `EqualTarget`/`Deref` (AM-33, AM-38).

## 5. Flow control (R2-S012)

Adds `While`/`EndWhile` (condition on `While` = pre-test, on
`EndWhile` = post-test, execute-at-least-once) and Early Return
(`Return` with no parameter in Command Implementations, one parameter
in Function Implementations). **Implicit return applies only to
Command Implementations**: the raw capture states that reaching the
end of a Command Implementation returns as if there were a `Return`
command at the end. Function Implementations are the opposite: the
`Return` command must be used at least once, and omitting it is a
compiler error (R2-S002). Falling off the end of a Function
Implementation is therefore not an implicit return. The `Switch` section is unchanged — still
`**** MORE INFO TO BE WRITTEN ****`; the multi-value and action
switch material remains proposed/unfinished (AM-50, AM-48, AM-63).

## 6. Variables (R2-S016)

Capitalised command forms and a SetRef/SetPtr shortcut whose form
is contradictory within the historical source itself: the prose
states the shortcut symbol `=#`, while the immediately following
example uses `x #= y;` (R2A-OBS-01). Both forms are preserved as
recovered; no canonical form is selected. No `inc` keyword appears
in any recovered candidate (only `Increment`/`incr`) — a negative
search that corroborates, but does not resolve, AM-63.

## 7. Compiler and runtime distribution evidence (Priority D/E)

- Compiler landing page (R2-S023): beta, MSWin-only, SDK required,
  invocation `HaxialCompiler.exe "ExampleProgram.kl" CfgFC`.
- KRE landing page (R2-S024): KRE = KDX Runtime Environment ("KDX 2"),
  `KLCompiler.exe` + `KRE.exe`, `TestProgram.kl` → `.kex`.
- Download directories (R2-S006–S009): distributions
  `HaxialCompiler_a{15–22}_MSWin.zip` (range notation, not a literal filename) (2007–2008) and
  `HaxialCompiler-0-23`–`0-27-MSWin.zip` (2008). No status-200 CDX
  capture of any listed `.zip` was found in the recorded queries
  (see `07`); no software was downloaded or executed.
- Cessation (R2-S026, 2009-08-03 capture): the company suspended
  operations; software no longer distributed or sold.

## 8. What was not found

No recovered page documents: the safety-check catalogue (AM-14 in
part), `inc` (AM-63), a finished `Switch` (AM-50), a Configuration
File Format definition beyond the examples, or any module beyond
MFile's contents list. See `07`.
