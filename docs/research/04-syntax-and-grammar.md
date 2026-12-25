# 04 — Syntax and Grammar

**Sources:** S09 (invocation form), S03 (definitions), S07 (expressions),
S24 (type expressions), S08/S06 (sections), S25, S19, S26.
**Scope note:** The corpus contains **no formal grammar** (no BNF/EBNF,
no precedence table, no token list). This document reconstructs the
*documented* shapes only, in descriptive form. Any EBNF-like notation
below is **research shorthand, labelled INFERRED**, not a historical
artefact, and must not be mistaken for a settled grammar. Where the corpus
is silent, the entry is marked UNDOCUMENTED.

## 1. Top-level shape

```
program        := command-invocation*          (INFERRED shorthand)
command-invocation := command-name parameter-list? ';'
```

- Command name first, no spaces inside it; qualified name uses `.`
  (`MText.AppendChar`). Parameters separated by commas; `;` terminates.
  **DOCUMENTED** (S09).
- Parameters may be: literal constant, named constant/enumeration value,
  local variable, record attribute value, expression. **DOCUMENTED** (S09
  Parameters; S07 operand list).
- An invocation cannot contain another command invocation. **DOCUMENTED**
  (S09, S07).
- Multiple commands per line and commands split across lines are allowed
  (semicolon, not line break, terminates). **DOCUMENTED** (S09).
- **UNDOCUMENTED:** whether a file must begin with `module`; whether
  top-level invocations outside any module/cmd are legal; file-extension
  rules (`.kl` is EXAMPLE-SUPPORTED only, S26); any prologue/epilogue.
  S26 begins with a comment then `module MyProgram;` and ends with
  `emodule MyProgram;` then a top-level `SetInitCmd …;` **after**
  `emodule` — suggesting top-level commands after a module are legal, but
  this is a single example, not a rule. See AM-15.

## 2. Definition commands (all are ordinary invocations)

| Command | Form (documented) | Source |
|---|---|---|
| `module` / `emodule [name]` | `module MyProgram; … emodule [MyProgram];` | S03, S09 |
| `cmd` / `ecmd [name]` | `cmd Test; … ecmd [Test];` — optional ender name must match exactly, else compiler error. | S03 |
| `prm` | `prm name, type-expression [, initial-value];` — same parameter syntax as `var`. | S03 |
| `var` | `var name, type-expression [, initial-value];` | S25 |
| `record` / `erecord` | `record TPerson; atr …; erecord;` | S19 |
| `tuple` / `etuple` | `tuple TRect; atr …; etuple;` | S19 |
| `atr` | `atr name, type-expression [, initial/default];` inside record/tuple. | S19 |
| `alias` | `alias newName, existingAttribute;` — only after the attribute is defined. | S19 |
| `enum` / `eenum` | `enum kMyError, uint32; val Name, value; eenum;` | S06 (single example) |
| `translation` / `etranslation` | Named translation definition (S23). | S23 |

- Command implementations **cannot be defined outside a module**.
  **DOCUMENTED** (S03).
- **Syntax generations:** S03/S25/S26 use the lowercase short forms above.
  S02 uses capitalised long forms: `Module … EndModule`,
  `Command … EndCommand`, `Parameter …`, `Variable …`, `Function …,
  returnType … EndFunction`. S18 is **mixed within one page**: its early
  pointer examples use `Command`/`Parameter`/`Variable`, but its final
  `Load`/`Store` example uses the lowercase generation (`cmd Test1; prm
  inX, uint16; … ecmd;`). S15/S13 body pages use `::` qualification
  (`MText::Create`, `MNumArray::Append`). **CONTRADICTORY / AMBIGUOUS** —
  the corpus never states whether these are aliases, successive revisions,
  or distinct notations, and **no chronology between the lowercase and
  capitalised forms is established by any evidence in the corpus**: S26
  carries no date or metadata of any kind, and Wayback capture dates are
  not revision dates (see `01` §5). Recorded as AM-05; both forms are
  preserved verbatim in the topical documents; neither is preferred on
  chronological grounds.
- `Function` implementations: the dedicated page is absent (S10 link,
  AM-09). The only shape is S02's `Function ActionFunc, TUInt, Stub; …
  EndFunction;` and `Return inA + inB;`. Whether a lowercase `func`
  form exists is **UNDOCUMENTED**.

## 3. Section constructs

Sections are opened by a command and closed by a distinct ender command;
contents are ordinary invocations. Documented pairs:

| Section | Open | Close | Notes |
|---|---|---|---|
| Module | `module` | `emodule` | S03 |
| Command impl. | `cmd` | `ecmd` | S03 |
| If | `if` | `eif` | `elif`/`else` between; nesting ≥10 deep documented. S08 |
| Repeat | `repeat` | `erepeat` | S08 |
| Switch | `switch` | `eswitch` | S08's `Switch` heading is unwritten ("MORE INFO TO BE WRITTEN"), but its Multi-Value Switch and Action Switch sections give examples — nested switches, `switch a, b; case 1, 60;`, stacked `case` lines, `default;` (no colon) — as proposal/pattern syntax. S23 (unfinished) gives `default:` (colon) and the `case 300 .. 399;` range form. Semantics open (AM-50). See §7. |
| Translate | `translate` | `etranslate` | S23 |
| Translation def. | `translation` | `etranslation` | S23 |
| Record / tuple | `record` / `tuple` | `erecord` / `etuple` | S19 |
| Enum | `enum` | `eenum` | S06 |
| ErrorResponse | `ErrorResponse [errType] [, errInfo]` | (no ender; must end with `ContinueError`/`CancelError`; at end of impl., only one) | S06 |
| Finally | `Finally` | (no ender; mutually exclusive with `ErrorResponse`) | S06 |

- `ErrorResponse`/`Finally` have no distinct ender because they are
  terminal sections of a command implementation. **INFERRED** from S06
  ("it must be at the end"); the corpus does not state an explicit rule
  about what may follow them.
- **UNDOCUMENTED:** nesting rules for `ErrorResponse`/`Finally` inside
  `if`/`repeat`; whether `switch` cases are sections; whether `case`
  falls through (S23's stacked `case 2; case 5; case 7;` suggests
  fall-through grouping, but this is **INFERRED**).

## 4. Parameter / operand forms

- Positional: values in definition order. **DOCUMENTED** (S03).
- Named: `name: value` (colon), any order when *all* are named; mixed
  named/positional must remain in definition order (names then only
  clarify). **DOCUMENTED** (S03 "Invoking with Parameter Names").
- Omitted: write `Omit` or leave blank (`CookBurrito cookingTime, ,
  temperature;`). **DOCUMENTED** (S03, S07 `Omit` zero-arity function).
- Output-parameter shortcut `@name` (e.g. `TestCommand 123, @pizzaNum;`):
  marked `**** TO DO ****` in S25 — **not documented as implemented**.
  See AM-27.
- Assignment shortcuts (`n = 123;`, `n += 3;`, `n++;`): the compiler
  distinguishes them by the **second syntax element** being `=`/`++` etc.
  Left side of `=` may be a (possibly dotted) name only, not an
  expression; right side may be an expression. Assignment operators are
  **not** valid inside expressions. **DOCUMENTED** (S25).
- `set` command: `set destination, expression;` (also `Set` capitalised
  in many examples). Destination may be a variable, dotted attribute, or
  (for pointers) target — see `10`. **DOCUMENTED** (S25, S07, S18).

## 5. Function-expression syntax

```
function-expression := Name '[' operand (',' operand)* ']'   (prefix, default)
                     | Name operand                           (unary shortcut)
                     | operand symbol operand                 (infix shortcut)
```

- Prefix form: `Add[56, 89]`; no whitespace permitted between function
  name and `[`; whitespace allowed inside brackets. **DOCUMENTED** (S07).
- Zero-arity functions are written **without** brackets: `56`, `True`,
  `Null`, `Omit`. **DOCUMENTED** (S07).
- Unary shortcut: single-operand functions may drop brackets:
  `Not x` ≡ `Not[x]`. **DOCUMENTED** (S07).
- Infix shortcut: functions with a symbol may be written infix with
  exactly 2 operands; variadic functions become non-variadic in symbol
  form. **DOCUMENTED** (S07).
- Parentheses group infix sub-expressions, may nest; prefix form needs
  none; styles may be mixed. **DOCUMENTED** (S07).
- Symbol grouping: adjacent symbol characters (other than brackets) form
  one operator; brackets always separate. **DOCUMENTED** (S07, S09).
- **UNDOCUMENTED:** how the parser decides between a unary-shortcut
  function and a two-word command sequence when brackets are omitted;
  whether `Not Equal[a,b]` binds as `Not[Equal[a,b]]` (S07 asserts this
  equivalence, so the rule exists but its general form — e.g. chaining —
  is unstated). See AM-28.
- Type expressions use the same function syntax (`Ref[uint]`,
  `ConstantSize[TArray[uint], 4]`, shortcut `Ref uint`, `TArrayCS[uint, 4]`,
  `6+3*2` inside brackets). **DOCUMENTED** (S24). Type expressions are
  expressions evaluated at compile time (AM-29).

## 6. Literals in grammar terms

See `03` §5 for lexical rules. Grammar-relevant facts:

- Numbers: decimal / `0b` / `0x`, `_` grouping, sign rules, fractional
  and `e`-notation rules (S11). Character numbers `'A'`, `'<amp>'`,
  multi-char packing (S11).
- Quoted text: `"…"`, concatenation of adjacent quoted texts, configured
  forms `~~"…"`, `~"…"~`, `~---"…"---~` (S12). Configured forms are
  **tokenisation-level**, not command-level (S12). Their interaction with
  concatenation (allowed for `~"…"~`, **not** for `~---"…"---~`) is
  documented (S12).
- `null`/`true`/`false`/`Omit` as zero-arity functions (S07) — so they
  appear wherever a function/operand is expected, not as dedicated tokens.

## 7. What cannot be reconstructed

- No token/keyword table; no precedence table (deliberately — see `06`);
  no rules for error recovery; no statement of which commands may appear
  where (e.g. is `var` legal only inside `cmd`? S25 says "within a
  Command Implementation"; `prm` only there too — but no general
  placement grammar exists). **UNDOCUMENTED** throughout.
- `switch` syntax is documented in two places, and they differ. S23
  (self-marked unfinished) gives `switch sourceVar; case 123; … case 300
  .. 399; … default:` — `default:` **with colon**. S08's `Switch` heading
  itself is `**** MORE INFO TO BE WRITTEN ****`, but its following
  Multi-Value Switch and Action Switch sections give complete examples
  using `default;` (**no colon**), nested switches, multi-value
  `switch a, b; case 1, 60;`, and stacked `case` lines. Whether stacked
  cases fall through or group, and whether `default` is required, is
  **UNDOCUMENTED** (AM-50). See `09` §5.
- This document therefore **does not define a grammar**. It inventories
  documented shapes so a later specification phase can decide what to
  settle. See AM-29.
