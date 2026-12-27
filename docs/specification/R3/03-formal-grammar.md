# 03 — Formal Grammar

**Status:** Candidate grammar. No formal historical grammar exists in the admitted corpus (`04` of R1 research: "No formal grammar exists"). This grammar is an R3 reconstruction from admitted rule statements and examples; every production carries a source and an evidence class. It is implementation-oriented but historical-fidelity-first: constructs the evidence does not support are excluded or marked.

**Notation:** EBNF. `⟨name⟩` non-terminal; `"literal"` terminal; `[ x ]` optional; `{ x }` zero or more; `( a | b )` alternation. Productions are listed in `manifests/GRAMMAR-PRODUCTIONS.json` with identical content.

## 1. Program structure

```
⟨program⟩        ::= { ⟨configuration⟩ | ⟨module⟩ }
⟨configuration⟩  ::= "Configuration" ⟨identifier⟩ ";" { ⟨info-command⟩ } "EndConfiguration" [ ⟨identifier⟩ ] ";"
⟨info-command⟩   ::= "Info" ⟨identifier⟩ { "," ⟨expression⟩ } ";"
⟨module⟩         ::= "module" ⟨identifier⟩ ";" { ⟨module-member⟩ } "emodule" [ ⟨identifier⟩ ] ";"
⟨module-member⟩  ::= ⟨command-impl⟩ | ⟨function-impl⟩ | ⟨type-declaration⟩ | ⟨enum-declaration⟩ | ⟨command-invocation⟩
```

Sources: S03 (module/cmd), S27 (Configuration/Info), S26 (module with five `cmd` blocks). Evidence: `DOCUMENTED` (structure); `SetInitCmd` is a post-`emodule` invocation (`EXAMPLE-SUPPORTED`, S26) — see `07` §7.

## 2. Declarations

```
⟨command-impl⟩   ::= "cmd" ⟨identifier⟩ [ "," ⟨command-option⟩ { "," ⟨command-option⟩ } ] ";"
                     { ⟨declaration⟩ | ⟨command-invocation⟩ | ⟨control⟩ } "ecmd" [ ⟨identifier⟩ ] ";"
⟨function-impl⟩  ::= "func" ⟨identifier⟩ "," ⟨type-expression⟩ [ "," ⟨command-option⟩ { "," ⟨command-option⟩ } ] ";"
                     { ⟨declaration⟩ | ⟨command-invocation⟩ | ⟨control⟩ } "efunc" [ ⟨identifier⟩ ] ";"
⟨command-option⟩ ::= "Inline" | "Unchecked" | "OverloadName" | "Export" | "Import" | "Stub" | "Predefined"
⟨declaration⟩    ::= ⟨variable-decl⟩ | ⟨parameter-decl⟩ | ⟨attribute-decl⟩
⟨variable-decl⟩  ::= "var" ⟨identifier⟩ "," ⟨type-expression⟩ [ "," ⟨expression⟩ ] ";"
⟨parameter-decl⟩ ::= "prm" ⟨identifier⟩ "," ⟨type-expression⟩ [ "," ⟨expression⟩ ] ";"
⟨attribute-decl⟩ ::= "atr" ⟨identifier⟩ "," ⟨type-expression⟩ [ "," ⟨expression⟩ ] ";"
⟨enum-declaration⟩ ::= "enum" ⟨identifier⟩ ";" { ⟨identifier⟩ { "," ⟨identifier⟩ } ";" } "eenum" ";"
```

Sources: S03, S28 (cmd/func, options), S25/S34 (var/prm/atr), S06 (enum — `EXAMPLE-SUPPORTED` only; `eenum` ender is **INFERRED**, no admitted source shows it).

## 3. Types

```
⟨type-expression⟩ ::= ⟨primitive-type⟩ | ⟨composite-type⟩ | ⟨reference-type⟩ | ⟨pointer-type⟩ | ⟨identifier⟩
⟨primitive-type⟩  ::= "uint" | "uint8" | "uint16" | "uint32" | "uint64" | "int" | "int8" | "int16" | "int32" | "int64"
                    | "char" | "bool" | "float" | "double" | "TBool" | "TText" | "TURL" | "TFile"
⟨composite-type⟩  ::= "TArray" "[" ⟨type-expression⟩ "]" | "TMatrix" "[" ⟨type-expression⟩ "," ⟨expression⟩ "]"
                    | "Record" ⟨identifier⟩ | "Tuple" ⟨identifier⟩
⟨reference-type⟩  ::= "Ref" "[" ⟨type-expression⟩ "]" | "Ref" ⟨type-expression⟩
⟨pointer-type⟩    ::= "Ptr" "[" ⟨type-expression⟩ "]" | "Ptr" ⟨type-expression⟩
⟨type-expression⟩ ::= ⟨type-expression⟩ ⟨binary-type-op⟩ ⟨type-expression⟩   (* type arithmetic, S24 *)
```

Sources: S24 (types as expressions, `ConstantSize`, `Preallocated`), S34/S39 (canonical `Ref[...]`, `Ptr[...]`), S26 (`TArray[uint32]`, `Ref TFile`, `Ref[TText]`). The bare `Ref ⟨type⟩` form is `EXAMPLE-SUPPORTED` (S26 `var openedFile, Ref TFile;`); bracketed form is `DOCUMENTED` (S34, S39). Type-arithmetic operators are **DOCUMENTED** as a concept (S24) but their exact operator set is `UNDOCUMENTED` — production retained as a placeholder, flagged in `04` §6.

## 4. Expressions

```
⟨expression⟩     ::= ⟨assignment-expr⟩ | ⟨logical-expr⟩
⟨assignment-expr⟩::= ⟨lvalue⟩ ⟨assign-op⟩ ⟨expression⟩
⟨assign-op⟩      ::= "#=" | "=#"          (* canonical "#="; variant "=#" — see CR-01, 05 §6 *)
⟨logical-expr⟩   ::= ⟨comparison-expr⟩ { ( "&&" | "||" | "And" | "Or" ) ⟨comparison-expr⟩ }
⟨comparison-expr⟩::= ⟨additive-expr⟩ { ⟨comparison-op⟩ ⟨additive-expr⟩ }
⟨comparison-op⟩  ::= "==" | "!=" | "<" | ">" | "<=" | ">=" | "<?" | ">?"
⟨additive-expr⟩  ::= ⟨term⟩ { ( "+" | "-" ) ⟨term⟩ }
⟨term⟩           ::= ⟨factor⟩ { ( "*" | "/" | "%" | "AddProd" ) ⟨factor⟩ }
⟨factor⟩         ::= ⟨unary-op⟩ ⟨factor⟩ | ⟨primary⟩
⟨primary⟩        ::= ⟨literal⟩ | ⟨identifier⟩ | ⟨qualified-name⟩ | "(" ⟨expression⟩ ")"
                   | ⟨function-call⟩ | ⟨type-expression⟩
⟨function-call⟩  ::= ⟨identifier⟩ "[" ⟨expression⟩ { "," ⟨expression⟩ } "]"
⟨qualified-name⟩ ::= ⟨identifier⟩ { "." ⟨identifier⟩ }
```

Sources: S07 (prefix function form `Add[24, 62]`, infix equivalence, `<?`/`>?` chaining), S17 (precedence discussion), S26 (mixed prefix/infix). Precedence of `*`/`/` vs `+`/`-` is **CONTRADICTORY** (CR-06, `05` §4). Variadic binding (`Max[a, b, x, y]`) is **AMBIGUOUS** (AM-40).

## 5. Commands and control

```
⟨command-invocation⟩ ::= ⟨qualified-name⟩ [ ⟨parameter-list⟩ ] ";"
⟨parameter-list⟩     ::= ⟨expression⟩ { "," ⟨expression⟩ }
⟨control⟩            ::= ⟨if-block⟩ | ⟨repeat-block⟩ | ⟨while-block⟩ | ⟨switch-block⟩ | ⟨goto-stmt⟩ | ⟨label⟩
                       | ⟨break-stmt⟩ | ⟨continue-stmt⟩ | ⟨return-stmt⟩ | ⟨set-stmt⟩
⟨set-stmt⟩           ::= "set" ⟨lvalue⟩ "," ⟨expression⟩ ";"
⟨if-block⟩           ::= "if" ⟨expression⟩ ";" { ⟨statement⟩ }
                         { "elif" ⟨expression⟩ ";" { ⟨statement⟩ } } [ "else" ";" { ⟨statement⟩ } ] "eif" ";"
⟨repeat-block⟩       ::= "repeat" ⟨expression⟩ ";" { ⟨statement⟩ } "erepeat" ";"
⟨while-block⟩        ::= "while" [ ⟨expression⟩ ] ";" { ⟨statement⟩ } "ewhile" [ ⟨expression⟩ ] ";"
⟨switch-block⟩       ::= "switch" ⟨expression⟩ { "," ⟨expression⟩ } ";" { ⟨case-clause⟩ } [ "default" ";" { ⟨statement⟩ } ] "eswitch" ";"
⟨case-clause⟩        ::= "case" ⟨expression⟩ { "," ⟨expression⟩ } ";" { ⟨statement⟩ }
⟨goto-stmt⟩          ::= "goto" ⟨identifier⟩ ";"
⟨label⟩              ::= "loc" ⟨identifier⟩ ";"
⟨break-stmt⟩         ::= "break" [ ⟨expression⟩ ] ";"
⟨continue-stmt⟩      ::= "continue" ";"
⟨return-stmt⟩        ::= "return" [ ⟨expression⟩ ] ";"
⟨statement⟩          ::= ⟨command-invocation⟩ | ⟨control⟩ | ⟨declaration⟩ | ⟨set-stmt⟩
```

Sources: S08 (`if`/`elif`/`else`/`eif`, `repeat`, `goto`/`loc`, `break`, `continue`, `switch` proposal), S33 (While/EndWhile, Early Return — admitted in R2), S26 (all lowercase forms). `switch`/`case`/`default` syntax is **PROPOSED** (S08 examples, S23 unfinished page) — `eswitch` ender is **INFERRED**. The `while` condition may be on `while`, on `ewhile`, or split; exactly one placement is required — **DOCUMENTED** (S33).

## 6. Records, tuples, enumeration

```
⟨record-decl⟩     ::= "record" ⟨identifier⟩ ";" { ⟨attribute-decl⟩ } "erecord" ";"
⟨tuple-decl⟩      ::= "tuple" ⟨identifier⟩ ";" { ⟨attribute-decl⟩ } "etuple" ";"
⟨create-stmt⟩     ::= "Create" ⟨identifier⟩ [ "," "(" ⟨named-value⟩ { "," ⟨named-value⟩ } ")" ] ";"
⟨named-value⟩     ::= ⟨identifier⟩ "=" ⟨expression⟩
```

Sources: S19 (record/tuple declarations, deferred evaluation), S37 (Create command/function, dot attribute access — admitted in R2). Enders `erecord`/`etuple` are **INFERRED** (no admitted source shows them).

## 7. Grammar status summary

- **Solid (DOCUMENTED):** program/module structure, `cmd`/`func` with options, `var`/`prm`/`atr`, `set`, `if`/`repeat`/`while`, `goto`/`loc`, `return`, prefix function calls, Configuration/Info.
- **Proposed/inferred (flagged in productions above):** `switch` syntax, `enum` ender, record/tuple enders, type-arithmetic operators, bare `Ref ⟨type⟩` form.
- **Excluded (no evidence):** block delimiters, line comments, compiler directives, `import`/`include`/`use` statements (library linkage is via `Import`/`Stub`/`Predefined` options and `Configuration` — see `13`).

## 8. Capitalised variant profile

The compiler-tree generation is the same grammar with keyword case replaced (`module`→`Module`, `cmd`→`Command`, `ecmd`→`EndCommand`, `prm`→`Parameter`, `var`→`Variable`, `set`→`Set`, …), `::` qualification instead of `.`, and `=#` assignment. This mapping is documented in `01` §3 and recorded as CR-02/CR-03/CR-01. It is **not** a second canonical grammar.
