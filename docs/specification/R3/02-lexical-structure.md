# 02 — Lexical Structure

Evidence: S11 (text/characters), S12 (text tokenisation), S09 (symbols), S17 (precedence discussion), S26 (example usage), S31 (comments, admitted in R2). All claims labelled.

## 1. Source text

- `LEX-001` — KL source is plain text. **DOCUMENTED** (S11, S26; S44 describes `TestProgram.kl` as a plain text file).
- `LEX-002` — Every command invocation is terminated by `;`. **DOCUMENTED** (S09, S26).
- `LEX-003` — There is no block-delimiter syntax (`{ }` blocks) in the canonical profile; structure is by paired ender commands (`cmd`/`ecmd`, `if`/`eif`, `repeat`/`erepeat`, `while`/`ewhile`, `module`/`emodule`, `Configuration`/`EndConfiguration`). **DOCUMENTED** (S03, S08, S27). `{` `}` are comment delimiters only (§3).
- `LEX-004` — No compiler directives (`#`-directives, `pragma`, preprocessor) exist in any admitted source. **UNDOCUMENTED** (verified by absence across S01–S45; the `Configurations` page S27 uses in-source `Configuration` commands instead).

## 2. Identifiers and names

- `LEX-005` — Identifiers are case-sensitive. **INFERRED** (S25's discussion of name clashes between `loc` labels and variables presupposes distinct name spaces; no admitted page states case sensitivity explicitly — recorded as inference, not rule).
- `LEX-006` — Canonical keywords are lowercase: `module`, `emodule`, `cmd`, `ecmd`, `func`, `efunc`, `prm`, `var`, `atr`, `set`, `if`, `elif`, `else`, `eif`, `repeat`, `erepeat`, `while`, `ewhile`, `goto`, `loc`, `break`, `continue`, `return`, `switch`, `case`, `default`, `translate`, `aso`, `record`, `tuple`, `enum`, `Configuration`, `EndConfiguration`, `Info`. **DOCUMENTED** (S03, S08, S27–S34, S39; S26 uses lowercase throughout).
- `LEX-007` — The capitalised generation (`Module`, `Command`, `Parameter`, `Function`, `EndCommand`, …) is the compiler-tree variant profile, not canonical. **CONTRADICTORY** (CR-02); canonical mapping in `01` §3.
- `LEX-008` — Module-qualified names use `.` in the canonical profile (`MyProgram.Initialize`, `MText.Set`). **DOCUMENTED** (S26, S27, S34). The `::` form (`MText::Create`) is the compiler-tree variant. **CONTRADICTORY** (CR-03).
- `LEX-009` — Type names: canonical profile uses both `T`-prefixed (`TText`, `TArray`, `TBool`, `TURL`) and bare names (`uint`, `uint32`, `char`, `uint16`, `int`). **DOCUMENTED** (S26, S34, S39, S40). The compiler-tree generation uses `T`/`R`-prefixed names (`TUInt32`, `RText`) — variant profile.
- `LEX-010` — Enders may optionally repeat the opening name (`ecmd Test;`, `EndFunction Test;`, `EndCommand Test;`); when present it must match exactly, otherwise a compiler error. **DOCUMENTED** (S03, S28).

## 3. Comments

- `LEX-011` — `{ … }` comments: content is ignored; comments nest. **DOCUMENTED** (S31, admitted in R2; S26's commented-out file-creation block uses nested braces). Resolves AM-02 (see `17`).
- `LEX-012` — A comment runs to the matching closing brace; nesting depth is counted. **DOCUMENTED** (S31).
- `LEX-013` — No line-comment syntax (`//`, `--`, `;`) is documented in any admitted source. **UNDOCUMENTED**.
- `LEX-014` — Comments are not string literals: text inside `{ … }` is not tokenised. **INFERRED** (from S31 and S26's commented-out block containing otherwise-valid commands).

## 4. Literals

### 4.1 Integer literals

- `LEX-015` — Decimal integer literals: `123`. **DOCUMENTED** (S09, S11).
- `LEX-016` — Hexadecimal integer literals: `0x` prefix (e.g. `0x1F`). **DOCUMENTED** (S11).
- `LEX-017` — Binary integer literals: `0b` prefix. **DOCUMENTED** (S11).
- `LEX-018` — Invalid number forms are compile-time errors. **DOCUMENTED** (S11).
- `LEX-019` — Whether integer literal overflow is an error or wraps is **UNDOCUMENTED** (see `05`).

### 4.2 Character literals

- `LEX-020` — Single-quoted character literals: `'z'`, `'C'`. **DOCUMENTED** (S26).
- `LEX-021` — Character-by-name: `'<deg>'`, `'<apos>'` (angle-bracket names inside single quotes). **DOCUMENTED** (S11, S26).
- `LEX-022` — Character-by-number: `'<#65>'`-style numeric form in angle brackets. **DOCUMENTED** (S11/S12, as `<#hex>` form). The exact numeric radix of the `<#…>` form is **AMBIGUOUS** (S11/S12 present it without an explicit radix statement in the admitted extracts).
- `LEX-023` — Unknown character name → compiler error message. **DOCUMENTED** (S12).

### 4.3 Text literals

- `LEX-024` — Double-quoted text literals: `"Hello world!"`, `"The temperature is "`. **DOCUMENTED** (S09, S26).
- `LEX-025` — Character names may appear inside quoted text: `"<apos>s."`. **DOCUMENTED** (S26); `MText.AppendChar msg, '<deg>';` (S26) corroborates.
- `LEX-026` — Configured text: `~"…"~` — literal text whose embedded configuration is processed before commands. **DOCUMENTED** (S12, tokenisation-level facility; not a compiler directive, see `LEX-004`).
- `LEX-027` — The exact escape set for quoted text is **UNDOCUMENTED** beyond character names; no backslash-escape rule is stated in any admitted source.

### 4.4 Boolean literals

- `LEX-028` — `True` / `False` boolean literals. **DOCUMENTED** (S07, S17). Their exact spelling/case in the canonical profile is **AMBIGUOUS** (sources use both `True`/`False` and `true`/`false` forms).

## 5. Operators and punctuation

- `LEX-029` — `,` separates parameters and list items. **DOCUMENTED** (S09).
- `LEX-030` — `=` is declaration default assignment and the `var` initial value separator; `set` is the assignment command. **DOCUMENTED** (S25, S34). The assignment operators `=#` / `#=` are treated in `05` §6 (CR-01).
- `LEX-031` — `..` range operator appears in `switch` case ranges (`300 .. 399`). **EXAMPLE-SUPPORTED** (S23, unfinished page). Status: `PROPOSED`.
- `LEX-032` — `&`, `|`, `^`, `~` bitwise operators. **DOCUMENTED** (S07).
- `LEX-033` — Pointer-comparison symbols `==#`, `!=#`, `<#`, `>#`, `<=#`, `>=#` exist in the compiler-tree generation (S07, S18) and are **variant-profile only**. **CONTRADICTORY** (see `09` §5, `18` CR-01 family).
- `LEX-034` — Temporary labels `#1` / `#2` appear in S17's precedence discussion as illustration only. **DOCUMENTED as illustration**; not a general label syntax.

## 6. Tokenisation

- `LEX-035` — Tokenisation is whitespace-insensitive except inside literals and comments. **INFERRED** (examples vary freely; no admitted page states a whitespace rule).
- `LEX-036` — The compiler may remove unnecessary parentheses and re-bracket infix expressions (S07). This is a compiler freedom, not a lexical rule; see `05` §4.
