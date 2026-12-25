# 03 — Lexical Structure

**Sources:** S09 (names, whitespace, comments, symbol operators), S11
(numeric/character literals), S12 (quoted/configured text, character
names), S25 (variable naming), S07/S18 (operator grouping), S26
(example-supported usage). All claims labelled.

## 1. Source text and whitespace

- Whitespace characters: space, tab, line break, carriage return.
  **DOCUMENTED** (S09 Whitespace). Non-breaking space is explicitly **not
  permitted** in KL source text. **DOCUMENTED** (S09).
- Whitespace is **not ignored**: it is optional, required, or prohibited
  depending on position; removing/inserting it arbitrarily usually makes
  the program invalid. **DOCUMENTED** (S09).
- One allowed whitespace character may be replaced by one or more
  whitespace characters of any/mixed type without changing meaning;
  multiple whitespace ≡ one. **DOCUMENTED** (S09).
- No significance is attached to the *count* of whitespace (no indentation
  semantics). Commands are "normally 1 per line" but multiple commands may
  share a line and a command may span lines — termination is by `;`, not
  by line break. Indentation (tabs preferred) is cosmetic. **DOCUMENTED**
  (S09).
- Whitespace separates words and symbol operators; inside a word, number,
  or multi-character operator it would split the token. Adjacent words with
  no separator merge into one word. E.g. `foo+bar` lexes as `foo`, `+`,
  `bar` (alpha→symbol boundary suffices), but `foo3bar` is one name.
  **DOCUMENTED** (S09).

## 2. Names

- A name contains only: `a–z`, `A–Z`, `0–9`, `_`. It cannot contain
  whitespace, symbols/punctuation (incl. `.`), or accented Latin letters.
  **DOCUMENTED** (S09 Names).
- **General rule (S09):** a name may not begin with a digit (digits allowed
  elsewhere/end) — this is how names are distinguished from numbers.
- **Variable-name rule (S25, stricter):** a variable name may not begin
  with an uppercase letter or digit; first character must be lowercase
  `a–z` or `_`. Valid examples: `foobar`, `fooBar`, `foo_bar`, `fooBAR3`,
  `love2eat`. Invalid: `Foobar`, `FOOBAR`, `foo bar`, `foo.bar`, `2Hot4U`.
  **DOCUMENTED** (S25). Whether the stricter rule applies to *all* names
  (commands, modules, types, parameters, locations) or only variables is
  **AMBIGUOUS**: S09 states only the digit rule generally, while S08 says
  location names "have the same restrictions as variable names" and S19
  uses capitalised record names (`TPerson`, `TRect`) and S03 uses
  capitalised command names (`Test`). **INFERRED:** the first-character rule
  is scope/kind-dependent (lowercase-first for variables/locals, capitalised
  for types/commands by convention), but the corpus never states the general
  rule. See AM-17.
- Names are **case-sensitive** (`tortilla` ≠ `Tortilla`; `foobar` ≠
  `fooBar`). **DOCUMENTED** (S09, S25).
- Minimum name length 1. Maximum "not defined exactly but is within the
  range 63 to 255 characters (inclusive)". **DOCUMENTED as an unresolved
  range** (S25) — the exact limit is UNDOCUMENTED. See AM-18.
- Full-path names: two items may share a name if their parents differ
  (e.g. `MyProgram.BakeChippies.chippies` vs `…EatChippies.chippies`; a
  variable named `loc` does not conflict with the `loc` command).
  **DOCUMENTED** (S25 Conflicting Variable Names).
- **No reserved-keyword list exists in the corpus** (grep-verified).
  Command names (`var`, `set`, `if`, …) are written like names and are
  distinguished positionally (first token of a line). Whether any name is
  forbidden as an identifier is **UNDOCUMENTED**. See AM-16.

## 3. Symbol operators

- Symbols (`+`, `*`, `/`, …) are operators; multi-character operators are
  single tokens when adjacent without whitespace: `<=`, `++` (vs `+ +` =
  two additions). **DOCUMENTED** (S09 Symbol Operators).
- Separators for symbol operators: whitespace, alphabetic characters,
  digits, and underscore. Symbol characters appearing together without a
  separator form one operator — e.g. `x,+y` is an error (`,+` is not a
  valid operator), so operators should be space-separated. **DOCUMENTED**
  (S09).
- Bracket characters (round, square, curly) are **always separate
  1-character operators**, never grouped. **DOCUMENTED** (S07 Symbol Infix
  Shortcut).
- `;` is a non-combining symbol: `n++;` is three elements (`n`, `++`,
  `;`). **DOCUMENTED** (S25).
- Sign vs. operator disambiguation is by whitespace: `-3` is the negative
  number, `- 3` is subtraction; `9-1` is `9` then negative `1`, whereas
  `9 - 1` is subtraction (likewise `someVarName-46`). **DOCUMENTED**
  (S11, S07 Invert Sign). This whitespace rule is one of the few places
  where the corpus gives a precise lexical rule; implementations must
  preserve it (see AM-19 for its interaction with `++`/`--`).
- The complete symbol-operator set is the table in S07 §Symbol Infix
  Shortcut (reproduced in `06` §3) plus assignment shortcuts in S25
  (`=`, `+=`, …). No other symbol operators are documented. Whether an
  unlisted symbol sequence is a lexical error or merely an unknown
  operator is **INFERRED** (error message wording in S09 suggests error).

## 4. Comments

Two comment forms are documented; their coexistence was **unsettled** at
capture (S09 contains: `**** TO DO: **** Comments using curly brackets to
be removed, in favor of using C-style /* */ and // comments, because curly
brackets are too valuable …`).

### 4.1 Curly-bracket comments `{ … }`

- Enclose explanatory text; compiler ignores/skips it. May appear alone on
  a line or at end of a line; may span multiple lines; **nestable**
  (`{A test comment {with nested comment}}` is valid). **DOCUMENTED**
  (S09).
- Used to disable code (wrap commands in `{ … }`). **DOCUMENTED** (S09).
- A comment **separates words** like a space: `foo{comment}bar` = `foo`
  `bar` (not blindly removed). **DOCUMENTED** (S09).
- `//` inside a curly comment is inert. **DOCUMENTED** (S09).

### 4.2 Line comments `//`

- Begin with `//`, run to end of line; space after `//` customary but not
  mandatory. **DOCUMENTED** (S09).
- `//` inside a curly comment does not start a line comment. **DOCUMENTED**
  (S09).

### 4.3 Gaps

- Whether `/* */` comments ever existed/worked is **UNDOCUMENTED** (only
  the TO DO mentions them). Whether `{ }` comments are still legal in any
  later revision is **AMBIGUOUS** (AM-02).
- Does a `//` comment act as a word separator / may it appear inside a
  command before `;`? Not stated. **INFERRED:** end-of-line only, by
  definition. See AM-20.
- S26 uses only `{ }` comments, including multi-line and nested disabling
  of a whole block. **EXAMPLE-SUPPORTED** (S26).

## 5. Literals

### 5.1 Integer numbers (S11)

- Default radix 10. Binary prefix `0b`, hexadecimal prefix `0x`
  (digits `0–9A–F`, lowercase `a–f` also accepted). Internal conversion to
  binary; radix is presentational only. **DOCUMENTED** (S11).
- No spaces/commas as separators; `_` may group digits and is ignored
  (e.g. `1_315_000`, `0xA1B2_4444`). First digit cannot be `_`; for
  `0x`/`0b`, underscores must follow the prefix. Leading zeros are
  insignificant (after the prefix). `00x4D2` is **invalid**. **DOCUMENTED**
  (S11).
- Sign: leading `-` = negative, leading `+` optional; for `0x`/`0b` the
  sign precedes the prefix (`-0xA1D2`, `+0b111` valid; `0b-111` invalid).
  **DOCUMENTED** (S11).
- Range checking of a literal against its target type is described only
  for `var` initial values (compile-time disallow of out-of-range
  constants, S25) — general literal overflow at compile time is
  **UNDOCUMENTED** (AM-13).

### 5.2 Fractional / scientific numbers (S11)

- Decimal point requires ≥1 digit on **both** sides (`42.` and `.5`
  invalid). No spaces/commas; `_` allowed except as first digit and
  immediately adjacent to the point. **DOCUMENTED** (S11).
- Scientific notation requires the decimal point: `1.2e3`, `4.56e-5`
  valid; `1e8` **invalid**. `e` must be lowercase; exponent must be an
  integer. Valid/invalid examples are enumerated in S11 and reproduced in
  `04`/`05`. **DOCUMENTED** (S11).
- The type of a fractional literal (which floating-point type it becomes)
  is **UNDOCUMENTED** — see AM-21.

### 5.3 Quoted-character numbers (S11)

- Single quotes give the integer Unicode number of a character: `'A'` = 65
  = `0x41`. `'1'` = 49 (not 1). **DOCUMENTED** (S11).
- Characters may be given by name: `'<amp>'` = `&` = 38. **DOCUMENTED**
  (S11; name table in S12).
- Forbidden literally inside single quotes (must use name): `apos` (0x27),
  `quot` (0x22), `lt` (0x3C), `gt` (0x3E), `lcbra` (0x7B), `rcbra` (0x7D),
  `br` (0x0A), `crtn` (0x0D), `tab` (0x09), and the grave accent (0x60).
  The grave row's name cell is blank/garbled in the source table and no
  name for U+0060 appears in the S12 name listing — **recorded as a gap**
  (AM-22). **DOCUMENTED** except that cell.
- Multi-character quoted sequences pack characters as 8-bit values,
  max 8 characters (64 bits), basic characters only: `'ABC'` =
  `0x414243`. **DOCUMENTED** (S11). Packing order (first character in the
  most-significant byte, as `0x41_42_43` shows) is **INFERRED** from the
  example, not stated as a rule.

### 5.4 Quoted text (S12)

- Double quotes delimit text; quotes are not part of the text. A quoted
  text is a **read-only reference to read-only constant-size text**:
  `ReadOnly[Ref[ReadOnly[ConstantSize[TText, n]]]]`. **DOCUMENTED** (S12).
  KL has no `string` concept.
- Characters by name `<name>` (case-sensitive; `<AMP>` invalid), by number
  `<#hex>` (1–8 hex digits, Unicode number — **not** a byte value), or
  literally. Unknown names are a compiler error. **DOCUMENTED** (S12).
- Forbidden literally (must use name/number): `quot`, `lt`, `gt`,
  `lcbra`, `rcbra`, `br`, `crtn`, `tab`, grave (0x60, same blank-name
  issue as §5.3). Apostrophe **may** appear literally. No literal line
  break inside quoted text. **DOCUMENTED** (S12).
- **Concatenation:** adjacent quoted texts separated only by whitespace
  (0+) concatenate with nothing inserted: `"test" "ing"` ≡ `"testing"`.
  Comments may appear between concatenated parts. **DOCUMENTED** (S12).
- Configured literal text: `~~"…"` sets a configuration (line-break
  replacement, special-sequence open/close delimiters, comma-separated,
  names or `#hex`); `~"…"~` uses it (allows literal `"`, `<`, `>`, `{`,
  `}`, grave); `~---"…"---~` is multi-line (source line breaks replaced by
  the configured replacement; first/last source line break always
  stripped; name/number-specified breaks are not replaced). Configuration
  persists to end of file; using it before any configuration is an error;
  it is processed at **tokenisation**, before commands. **DOCUMENTED**
  (S12). Edge cases (empty configuration parameters, `~~"br,,` ≡
  `~~"br"`, quote-followed-by-tilde) are enumerated in S12 — preserved in
  `04`. Whether a configuration can be reset to the default (normal)
  form is **UNDOCUMENTED** (AM-23).
- Literal-character listing (which Unicode characters may appear literally
  in a plain-text source file) and the full character-name listing
  (HTML4-derived, plus `br`/`crtn`/`tab`/`sp`/bracket names marked
  "Not HTML") are given in S12. The listing is reproduced by reference
  only in this research; the tables are authoritative in S12 and are
  **not** re-typed here to avoid transcription error. Count of names: 265 data rows in the Character Name Listing table (1 header row + 265 data rows + 17 separator rows = 283 HTML table rows in total). A name for U+0060 is absent
  (AM-22).

### 5.5 Other literal forms

- `null` / `Null`, `true`/`True`, `false`/`False`, `Omit` are zero-arity
  functions, not literal tokens per se (S07). `Null` is also written
  lowercase `null` in many examples. **DOCUMENTED** (S07; case variants
  in S26/S02 — see AM-24 on case).
- Named constants / enumeration values are operands, not literals; no
  general named-constant definition syntax is documented (only `enum`
  in S06). See `07`, AM-25.

### 5.6 Measurement units (S14) — definitions only

S14 defines units, not language syntax: 1 byte = 8 bits; binary data
units are powers of two (Kilobyte = 2**10 = 1024 bytes, Megabyte =
2**20, Gigabyte = 2**30, …); the base time unit is the second
(1 s = 1000 milliseconds = 1,000,000 microseconds = …); data speed is
quantity per time (e.g. "128 KB/sec"). **DOCUMENTED as definitions
only** (S14) — no literal suffixes, types, or commands are defined
here, and no other page uses these units as syntax (grep-verified).
Recorded here so the brief's measurement-units topic is closed by
exclusion with the definitions on record.

## 6. Terminators and punctuation

- Every command invocation ends with `;`. **DOCUMENTED** (S09).
- Commas separate parameters and operands. **DOCUMENTED** (S09, S07).
- `[]` delimit function operands; `()` group sub-expressions in infix
  form; `.` qualifies module/command and record-attribute access; `:` is
  used in named-parameter invocation (`inNumB: 46`, S03). **DOCUMENTED**
  in the cited places; the `:` form's interaction with expressions is
  **UNDOCUMENTED** (AM-26).
