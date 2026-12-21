# 03 — Historical Evidence Verification

Independent verification of the high-priority historical
corrections required by authorisation §8. Primary evidence
is cited by source ID and section; extraction was done
locally from `~/Documents/GitHub/KL-old/ref/` (read-only).

## 1. Syntax chronology (F001, F008)

**Claim verified:** no chronology between
`cmd`/`prm`/`var`/`ecmd` and
`Command`/`Parameter`/`Variable`/`EndCommand` is established.

- S26 (`examples/ExampleProgram.kl`, 267 lines) contains no
  date, URL, or metadata string of any kind. The "dated
  example" premise of the original inference is false.
- Wayback capture timestamps are embedded in each HTML file
  (e.g. `Command Implementations.html` 20080605083950,
  `Flow Control.html` 20080605011122,
  `Variables.html` 20080605084044, versus
  `Command and Function References.html` 20090105183215,
  `Pointers.html` 20090105204428,
  `General Syntax.html` 20090105190433). Capture order, if
  misused, would point opposite to the original inference,
  and `01` §5 correctly warns capture dates are not
  revision dates.
- S18 is mixed within one page: `Command TestPtrs;` /
  `Parameter inA, Ptr[TUInt32];` examples coexist with the
  final Load/Store example `cmd Test1; prm inX, uint16; …
  ecmd;`. Page-level capitalised-only attribution is
  therefore incorrect; current `04` §2, `01` S18 row, `15`
  AM-05, `14` §3/§4, `16` S18 row all record the mixture.
- No canonical generation is selected in the current
  research, and no dependent recommendation favours a
  generation on chronological grounds (`15` §H.2 now
  prohibits exactly that). S20/S21 self-markings establish
  only superseded-intent for those pages' models, not
  dating of syntax forms.
- **Conclusion:** F001 and F008 corrections are
  historically justified and complete in the detailed
  passages. (Summary shorthand in `01` §5.3 / `14` §1
  listing S18 among capitalised-form sources is not a
  chronology claim and does not contradict the mixture
  evidence.)

## 2. Switch syntax (F002, SUP-06)

Primary evidence, extracted text:

- S08, Switch heading: `**** MORE INFO TO BE WRITTEN ****`
  (unwritten heading only).
- S08, Multi-Value Switch: "This proposed feature allows
  multiple values…" with nested `switch a; … switch b;`
  examples rewritten as `switch a, b; case 1, 60; …` and a
  `switch a, b, c;` example with stacked `case` lines
  (`case true, false, false;` / `case true, false, true;` /
  `case true, true, false;` followed by one action) and
  `default;` (no colon).
- S08, Action Switch: `if/elif/else` selects an `action`
  value, then `switch action; case 1; … eswitch;` performs
  it (pattern, not established behaviour).
- S23 (self-marked unfinished): `switch sourceVar; case 123;
  … case 300 .. 399; … case 2; case 5; case 7; …
  default:` — `default:` **with colon**, range case, and
  stacked cases.

Current research (`09` §5, `04` §7, `14` §3, `15` AM-50)
distinguishes all of these, preserves proposal/pattern
status, records the `default;` vs `default:` discrepancy,
and keeps fall-through/grouping, `default` requirement,
expression values, and case exclusivity UNDOCUMENTED.
**Verified.** The sole residual is `04` §3 line 85, which
still omits the S08 examples (R1C-F001).

## 3. Arithmetic expression equivalence — AM-30 (SUP-01)

S24, ConstantSize example:

```
Example: ConstantSize[TArray[uint], Mul[Add[6,3],2]]
Shortcut: TArrayCS[uint, 6+3*2]
C++: unsigned int pickles[(6+3)*2]
Meaning: A constant-size array of 18 (6+3*2) unsigned integers.
```

- Prefix form: `Mul[Add[6,3],2] = Mul[9,2] = 18`.
- KL shortcut: S07/S17 document strictly left-to-right
  infix evaluation with no precedence: `6+3*2` evaluates
  as `((6+3)*2) = 18`.
- C++ form: `(6+3)*2 = 18` under C++ precedence, with the
  parentheses preserving the KL left-to-right order.
  The parentheses are therefore not an error or
  gloss artefact; they are the correct translation of the
  KL order into a precedence language.

Current `05` §1 and `15` AM-30 state exactly this and mark
AM-30 RESOLVED. The resolution is confined to this example
and the documented left-to-right rule; AM-29 (general
grammar), AM-37 (re-bracketing), AM-40 (variadic
comparisons) remain open. **Verified, no over-generalisation.**

## 4. Boolean representation (F005)

Raw HTML in S25 (`Variables.html`) integer table:

```
<tr><td>TBool</td><td>bool</td><td>1</td><td>0</td><td>1</td></tr>
```

Three separate cells: size `1`, minimum `0`, maximum `1`.
The plain-text extraction concatenation "10" is the size
and minimum cells joined; it is not a source anomaly.

S25 Booleans prose: a boolean "may actually be implemented
as an 8-bit or 32-bit variable"; "The size of the `TBool`
type is not precisely defined"; `TBool8` is the precisely
defined form; no `TBool1` exists. Current `05` §2.1 and
`15` AM-31 record the table value, the prose qualification,
and leave the effective storage size when `TBool8` is not
used open. **Verified.** No storage width is asserted;
the nominal table entry is not promoted to an
implementation guarantee.

## 5. Silent upgrading and overflow (F009)

S25, "Silent Upgrading of Size":

> "at runtime the variable might actually be a TUInt32
> variable with 32-bit arithmetic being performed (and
> with 32-bit overflow checking), and it might contain a
> number bigger than 255."

Current `05` §7, `06` §7, `07` §5, and `15` AM-36 record
this upgraded-width statement, distinguish the declared
type (a minimum; constant-range checking at compile time)
from the permitted runtime representation, and keep the
non-upgraded case and other widths open. Upgrading is
stated as permitted ("might"), not guaranteed. No general
integer-promotion model has been invented (AM-35 remains
UNDOCUMENTED). **Verified.**

## 6. Runtime module evidence (F003, F007, SUP-03)

Recomputed independently from primary HTML (scripts in
`/tmp/r1c-audit/`):

| Item | Independent count | Method |
|---|---|---|
| MText (S15) | 46 TOCItems: 45 command entries + Description | `class="TOCItem"` anchors |
| MArray (S13) | 53 TOCItems: 51 command entries + Description + Ordinals | `class="TOCItem"` anchors |
| MURL (S16) | 38 TOCItems, all command signatures | `class="TOCItem"` anchors |
| S10 linked targets | 47 = 22 core + 1 HCLibDoc + 3 modules + 16 to-be-added + 5 third-party | document links in body |
| S10 targets present | 24 (20 core + HCLibDoc + 3 modules); S10 itself = 25th HTML file | corpus presence |
| S22 detail pages | 588 unique `HCLibDoc/html/*.htm` links | href extraction |
| S15 detailed body | 4 commands (`Create`, `Append`, `AppendChar`, `AppendInt`) | body headings |
| S13 detailed body | 7 commands (`Create`, `Append`, `InsertAtStart`, `Insert`, `Set`, `Get`, `GetCount`) | body headings |

`MText.Set` documentation (S12 preamble) is a fifth
documented MText command, distinct from S15's body; S26
usage remains EXAMPLE-SUPPORTED. Current `12` §2/§3/§4/§9,
`01` S13/S15/S16, `14` §2.1, `16` S13/S15/S16 agree with
these counts and distinguish signatures, TOC entries, and
documented behaviour. **Verified.**

## 7. Historical arithmetic example — 4149 (F017)

S26 `TestSomeArithmetic` (lines 150–170):

```
var a, uint; set a, 6275 * 100;   -- a = 627500
var b, uint; set b, 62;
var x, uint; set x, 51;
var y, uint; set y, 28;
set test1, a + b / Add[x, y*(6/3)] - (52 * Sub[34,1]);
set test2, Sub[Div[Add[a,b], Add[x,Mul[y,Div[6,3]]]], Mul[52,Sub[34,1]]];
{answer to the above should be 4149}
```

Independent recomputation, left-to-right with truncating
integer division (S25: fractional part discarded):

- `6/3 = 2`; `y*2 = 56`; `Add[x,56] = 107`.
- `a + b = 627562`; `627562 / 107 = 5865` (107 × 5865 =
  627555, remainder 7, discarded).
- `52 × Sub[34,1] = 52 × 33 = 1716`.
- `5865 − 1716 = 4149`. ✓

The prefix form `test2` evaluates identically. Current
`06` §7 records this recomputation correctly. The
historical verification is sound; the defect is only
that R1B labelled the change "VERIFIED — NO CHANGE
REQUIRED" although `06` §7 was changed (R1C-F003).
**Verified as arithmetic; disposition mislabelled.**

## 8. Remaining uncertainty

Switch execution semantics, non-upgraded overflow width,
effective `TBool` storage, and the general conversion /
grammar questions remain genuinely undocumented in the
corpus. The research correctly preserves them as open;
this audit found no case where R1B resolved such a
question by inference.
