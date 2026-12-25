# 14 — Historical Examples

**Sources:** S26 `examples/ExampleProgram.kl` (the only `.kl` file in
the corpus, 267 lines), plus inline examples in S03, S06, S07, S08,
S09, S19, S23, S25, S02, S18. Evidence class for S26 and inline
examples is **EXAMPLE-SUPPORTED** unless the same behaviour is also
stated as a rule in a topical document (then DOCUMENTED there and
cross-referenced).

## 1. S26 `ExampleProgram.kl` — structure

```
{Example program for Haxial Compiler}
module MyProgram;
  cmd Initialize;      (lines 6–135: main demonstration)
  cmd AppendSecretCodeNumber;  (prm inMsg, inCodeNum, outTest)
  cmd TestSomeArithmetic;
  cmd RepetitionTest;
  cmd PrintURL;        (prm inURL, Ref ReadOnly TURL)
emodule MyProgram;
SetInitCmd MyProgram.Initialize;
```

All five `cmd` blocks use lowercase `cmd`/`ecmd`, `var`, `prm`, `set`,
`if`/`elif`/`else`/`eif`, `goto`/`loc`, `repeat`/`erepeat` — the
lowercase generation (S03/S09/S25), **not** the capitalised generation
of S02/S18. **EXAMPLE-SUPPORTED** (S26).

## 2. S26 findings, section by section

### 2.1 Initialisation and text (Initialize, top)

- `MCLI.Output "Hello world!";` — entry command's first action.
  **EXAMPLE-SUPPORTED** (MCLI undocumented, `12` §7).
- `var temperature, uint; set temperature, 19;` — `var` without initial
  value, then `set`. **EXAMPLE-SUPPORTED** (rule in S25).
- `MText.Set msg, "The temperature is ";` — `MText.Set` on a `TText`
  variable (not an `RText` object). The command itself is **DOCUMENTED
  in S12** (destination/source text variables; second parameter
  `Ref[ReadOnly[TText]]`); this S26 usage is **EXAMPLE-SUPPORTED** and
  conflicts with S15's `RText` object model (AM-06).
- Comment admits `MText.AppendDecInt` "is not working currently, so
  instead we are using AppendUInt32": `MText.AppendUInt32 msg,
  temperature, kDecimal;`. **EXAMPLE-SUPPORTED** — a historical bug
  note, and evidence that `AppendUInt32` and the `kDecimal` number-style
  constant existed but are **undocumented** (AM-61).
- `MText.AppendChar msg, '<deg>';` and `', 'C'` — character-by-name in
  a single-quoted character literal, and a literal character.
  **EXAMPLE-SUPPORTED** (rules in S11/S12).
- `MText.AppendRepeatedChar msg, ch, 5;` with `var ch, char; set ch,
  'z';` — `char` type + `AppendRepeatedChar`. **EXAMPLE-SUPPORTED**.
- `MText.Set msg, "I need some more "; … MText.Append msg, "<apos>s.";`
  — concatenation by command, `<apos>` in quoted text.
  **EXAMPLE-SUPPORTED**.

### 2.2 Arrays

- `var ary, TArray[uint32];` then `MArray.AppendItem ary, 200;`,
  `MArray.SetItem ary, 2, 47;`, `MArray.GetItem ary, 0, aryValue;`.
  **EXAMPLE-SUPPORTED** — variable-based `TArray` model; S13's body
  (`MNumArray::Create`, `Append`, `Set`, `Get`) does **not** match
  these call shapes (AM-06, AM-07).
- `MText.AppendUInt32 msg, aryValue, kDecimal;` — number-style
  constant as third parameter. **EXAMPLE-SUPPORTED** (AM-61).

### 2.3 Command invocation with outputs

- `MyProgram.AppendSecretCodeNumber msg, 19, val;` where the callee
  declares `prm inMsg, Ref[TText]; prm inCodeNum, uint; prm outTest,
  Out[uint];` and does `set outTest, 1234;`.
  **EXAMPLE-SUPPORTED** for qualified invocation, `Ref[TText]` input,
  and `Out[uint]` output copying on return (rule in S03).
  Note: `inMsg` is passed the `TText` variable `msg` directly, not a
  reference variable — consistent with the newer model (AM-06).

### 2.4 Arithmetic (TestSomeArithmetic)

- Prefix and infix asserted equal:
  `Mul[Add[24,62], Add[51,28]]` vs `(24 + 62) * (51 + 28)`.
  **EXAMPLE-SUPPORTED** (rule in S07).
- The left-to-right worked example (`a=6275*100`, `b=62`, `x=51`,
  `y=28`, answer claimed **4149**, annotated "divide and multiply are
  NOT given higher precedence") — **EXAMPLE-SUPPORTED**; see `06` §7
  for the independently recomputed verification (4149).
- `Max[Add[a, b, x, y], 6500]` vs `Max[a + b + x + y, 6500]`; `Min[a,
  b, x, y + 1]` vs `b <? (y + 1) <? a <? x` — variadic `Max`/`Min`
  and `<?` chaining. **EXAMPLE-SUPPORTED** (rule in S07; variadic
  binding ambiguity AM-40).

### 2.5 Number styles

- `MText.AppendUInt32 msg, val, kDecimal | kDigitGrouping3;`,
  `kHexadecimal | kDigitGrouping4 | kMinWholeDigits8 | kRadixPrefix`,
  `kBinary | kRadixPrefix` — bit-flag style constants combined with
  `|`. **EXAMPLE-SUPPORTED only.** No definition of these constants,
  their numeric values, or `AppendUInt32`'s options parameter exists
  in the corpus (S15's `AppendInt` TO DO admits this). See AM-61.

### 2.6 Control flow in the example

- `goto skiptest; … loc skiptest;` skipping one statement.
  **EXAMPLE-SUPPORTED** (S08).
- `repeat 3 + 1;` (expression count), nested `repeat rowCount;` /
  `repeat columnCount;` printing a `|******|` grid.
  **EXAMPLE-SUPPORTED** (S08).
- `if val == 10; … elif val == 12; … elif (val == 14) || (val == 15); …
  else; … eif;` **EXAMPLE-SUPPORTED** (S08).
- `PrintURL`: `repeat itemCount; … set itemOrd, itemOrd + 1; erepeat;`
  — manual index increment, relying on once-only count evaluation;
  `if Not[isEmpty];` guards; each iteration records
  `MText.GetSize urlText, lastSlashOffset;` before appending `'/'`, and
  the recorded value is later used as the offset in
  `MText.Truncate urlText, lastSlashOffset;` (S26 lines 250–257).
  **EXAMPLE-SUPPORTED** — module-command evidence only; it does not
  establish a unit for the intrinsic `GetSize` function (AM-41).
  (No `break`/`continue` used anywhere in S26.)

### 2.7 MURL and MFile

- `var url, TURL; MURL.SetScheme url, "http"; MURL.SetHostName url,
  "www.haxial.com"; MURL.AppendPathName url, "Foo", kFolder; … "" ,
  kGoParent; "TestFile.txt", kFile;` **EXAMPLE-SUPPORTED**; `kFolder`,
  `kGoParent`, `kFile`, `kProgramFolder` constants undocumented (AM-60).
- `var openedFile, Ref TFile; MFile.Open openedFile, urlForFile,
  kReadAccess | kModifyAccess; MFile.Load openedFile, 0, 100, msg;`
  **EXAMPLE-SUPPORTED only** (MFile undocumented).
- A commented-out file-creation block uses `{ … }` nesting and
  `MFile.Create … kOpenExisting; MFile.SetData …`. **EXAMPLE-SUPPORTED**
  (commented code is not executed behaviour, but it is historical
  syntax evidence).

### 2.8 Things S26 does *not* show

No `ErrorResponse`/`Finally`, no `switch`/`translate`, no records or
tuples, no pointers, no `enum`, no `Checked`/`Unchecked`, no reference
subsets, no function implementations, no configured literal text
(`~"…"~`), no `Omit`, no named-parameter invocation. Absence in the
sole example is **not** evidence that a feature is unused — it only
means the feature is not example-supported. The example is also
admittedly incomplete ("not working currently" comment, commented-out
block).

## 3. Inline examples in documentation pages (selected)

| Page | Example | Evidential value |
|---|---|---|
| S03 | `module MyProgram; cmd Test; MCLI.Output "Hello"; ecmd;` and parameter copy-in/copy-out, reference-parameter examples | DOCUMENTED rules with illustrative examples |
| S06 | `ErrorResponse`/`ContinueError`/`CancelError` chains; `enum kMyError` | The **only** `enum` evidence in the corpus |
| S07 | `Add[56, Mul[89,3]]`, infix/prefix equivalences, `set` examples | DOCUMENTED rules |
| S08 | `if` 5-branch trace; `repeat` grid; `break 2`; goto-equivalence of `repeat`; Multi-Value Switch and Action Switch examples (`switch a, b; case 1, 60;`, nested switches, stacked `case` lines, `default;` no colon) — proposal/pattern syntax, not established behaviour | DOCUMENTED rules; switch syntax as proposal/pattern (AM-50) |
| S09 | `module MyProgram;`, `var x, uint, 123;`, `MText.AppendChar` | DOCUMENTED rules |
| S19 | `record TPerson`, `tuple TRect`, deferred-evaluation numbering | DOCUMENTED rules; instance creation is TO DO |
| S23 | `translate` examples; `switch` example with `default:` (colon) and range case `300 .. 399` | Unfinished page — EXAMPLE-SUPPORTED only; switch syntax also in S08 (see above) |
| S25 | `module MyProgram; cmd BakeChippies; …` full-path example; `loc` variable/command name clash | DOCUMENTED rules |
| S02 | `Module`/`Command`/`Parameter`/`Function` examples | Capitalised generation — AM-05 |
| S18 | `Command TestPtrs; Parameter inA, Ptr[TUInt32]; …` **and** lowercase `cmd Test1; prm inX, uint16; … ecmd;` (`Load`/`Store` example) | Mixed generations within one page — AM-05 |

## 4. Cross-example contradictions (recorded, not resolved)

1. **Syntax generation:** S26 (lowercase) vs S02 (capitalised) vs
   S18 (mixed: capitalised and lowercase examples on one page) vs
   S15/S13 body (`::`). AM-05, AM-07.
2. **Text/array model:** S26's `TText`/`TArray[uint32]` variables vs
   S15/S13's `RText`/`RNumArray` objects. AM-06.
3. **MText command set:** S26's `AppendUInt32`, `ClearAndReuse`,
   `ToInteger`, `AppendRepeatedChar` vs S15's TOC (`AppendDecInt`,
   `ToInteger` with different signature discussion). S15's TOC lists
   `ClearAndReuse` and `ToInteger`, so overlap exists, but
   `AppendUInt32` appears **nowhere** in S15 (only in S22's `CText`).
   AM-61.
4. **Entry point:** `SetInitCmd` appears only in S26. AM-15.
