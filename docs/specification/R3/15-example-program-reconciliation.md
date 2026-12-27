# 15 — Example Program Reconciliation

**Source:** S26 `examples/ExampleProgram.kl` (267 lines) — the only complete historical KL program in the admitted corpus. Every behaviour below is checked against the specification documents; discrepancies are recorded, not resolved.

## 1. Structure

```
module MyProgram;
  cmd Initialize;            (lines 6–135)
  cmd AppendSecretCodeNumber (prm inMsg, inCodeNum, outTest)
  cmd TestSomeArithmetic;
  cmd RepetitionTest;
  cmd PrintURL;              (prm inURL, Ref ReadOnly TURL)
emodule MyProgram;
SetInitCmd MyProgram.Initialize;
```

All five `cmd` blocks use lowercase `cmd`/`ecmd`, `var`, `prm`, `set`, `if`/`elif`/`else`/`eif`, `goto`/`loc`, `repeat`/`erepeat` — the canonical (lowercase) generation. Conforms to `03`, `06`, `07`, `08`.

## 2. Section-by-section reconciliation

### 2.1 Initialisation and text

| S26 usage | Specification | Verdict |
|---|---|---|
| `MCLI.Output "Hello world!";` | `LIB-150` | Conforms (example-supported) |
| `var temperature, uint; set temperature, 19;` | `DEC-012`, `EXP-040` | Conforms |
| `MText.Set msg, "The temperature is ";` | `LIB-003` | Conforms; conflicts with S15 `RText` model (CR-04) |
| Comment: `AppendDecInt` "not working currently", uses `MText.AppendUInt32 msg, temperature, kDecimal;` | `LIB-021` | Historical bug note; `AppendUInt32` undocumented (AM-61) |
| `MText.AppendChar msg, '<deg>';` and `', 'C'` | `LEX-020`, `LEX-021` | Conforms |
| `MText.AppendRepeatedChar msg, ch, 5;` | S15 TOC only | Conforms to signature list; semantics undocumented |
| `MText.Append msg, "<apos>s.";` | `LEX-025` | Conforms |

### 2.2 Arrays

| S26 usage | Specification | Verdict |
|---|---|---|
| `var ary, TArray[uint32];` | `LIB-011`, `TYP-020` | Conforms (canonical model) |
| `MArray.AppendItem ary, 200;`, `MArray.SetItem ary, 2, 47;`, `MArray.GetItem ary, 0, aryValue;` | `LIB-011` | Conforms; S13 body names differ (CR-04/CR-05) |
| `MText.AppendUInt32 msg, aryValue, kDecimal;` | `LIB-020` | Example-supported only |

### 2.3 Command invocation with outputs

| S26 usage | Specification | Verdict |
|---|---|---|
| `MyProgram.AppendSecretCodeNumber msg, 19, val;` | `CAL-030`, `DEC-022` | Conforms |
| `prm inMsg, Ref[TText]; prm inCodeNum, uint; prm outTest, Out[uint];` | `DEC-021` | Conforms |
| `set outTest, 1234;` | `DEC-022` | Conforms (copy-out on return) |

### 2.4 Arithmetic

| S26 usage | Specification | Verdict |
|---|---|---|
| `Mul[Add[24,62], Add[51,28]]` vs `(24 + 62) * (51 + 28)` | `EXP-001`, `EXP-002` | Conforms |
| Left-to-right example, answer **4149** | `EXP-020`, `EXP-021` | Conforms; independently recomputed (R1 `06` §7) |
| `Max[Add[a, b, x, y], 6500]` vs `Max[a + b + x + y, 6500]`; `Min[a, b, x, y + 1]` vs `b <? (y + 1) <? a <? x` | `EXP-003`, `EXP-006` | Conforms; variadic binding AM-40 |

### 2.5 Number styles

`MText.AppendUInt32 msg, val, kDecimal | kDigitGrouping3;`, `kHexadecimal | kDigitGrouping4 | kMinWholeDigits8 | kRadixPrefix`, `kBinary | kRadixPrefix` — `LIB-020` (example-supported only; definitions undocumented, AM-61).

### 2.6 Control flow

| S26 usage | Specification | Verdict |
|---|---|---|
| `goto skiptest; … loc skiptest;` | `CTL-040` | Conforms |
| `repeat 3 + 1;`, nested `repeat rowCount;` / `repeat columnCount;` | `CTL-010` | Conforms |
| `if val == 10; … elif val == 12; … elif (val == 14) \|\| (val == 15); … else; … eif;` | `CTL-001` | Conforms |
| `PrintURL`: `repeat itemCount; … set itemOrd, itemOrd + 1;` | `CTL-011` (count evaluated once) | Conforms (inferred rule) |
| `MText.GetSize urlText, lastSlashOffset;` … `MText.Truncate urlText, lastSlashOffset;` | `LIB-007` | **CONTRADICTION** CR-08 (byte vs character offset) |

### 2.7 MURL and MFile

| S26 usage | Specification | Verdict |
|---|---|---|
| `var url, TURL; MURL.SetScheme url, "http";` | `LIB-041` | Conforms (example-supported) |
| `MURL.AppendPathName url, "Foo", kFolder;` … `kGoParent`, `kFile` | `LIB-042` | Constants undocumented |
| `var openedFile, Ref TFile; MFile.Open openedFile, urlForFile, kReadAccess \| kModifyAccess;` | `LIB-151` | Example-supported only; bare `Ref TFile` form (LEX-009/§3) |
| Commented-out `MFile.Create … kOpenExisting; MFile.SetData …` | `LEX-011` | Conforms (nested `{ }` comment) |

## 3. What S26 does not show

No `ErrorResponse`/`Finally`, no `switch`/`translate`, no records or tuples, no pointers, no `enum`, no `Checked`/`Unchecked`, no reference subsets, no function implementations, no configured literal text, no `Omit`, no named-parameter invocation. Absence from the sole example is **not** evidence a feature did not exist.

## 4. Reconciliation outcome

S26 conforms to the canonical profile throughout. Its conflicts are not with the specification but with the compiler-tree variant profile (S15/S13 body models, `::` qualification) — recorded as CR-03/CR-04/CR-05. The one internal tension is CR-08 (`GetSize` units). S26 is admitted as the primary example-supported evidence for the canonical profile (owner decision OD-R3-01).
