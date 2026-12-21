# 10 — Memory and References

**Sources:** S05 (automatic management), S24 (types/`TAny`/pointers
summary), S18 (pointers), S19 (records/tuples), S20/S21 (reference
subsets / references — **historical, superseded**), S03 (reference
parameters), S06 (error-safety / object creation), S26. All claims
labelled. The two-generation problem (new vs old reference model) is the
central issue in this document — see §5.

## 1. Automatic memory management (newer model)

- Memory allocation/deallocation is **automatic**. Commands create
  objects; there is **no delete command**. An object is destroyed when
  there are no more references to it (setting a reference variable to
  null, retargeting it, or destroying a containing "parent" object).
  **DOCUMENTED** (S05 Memory Allocation).
- Destruction timing: "immediately or promptly", "no significant delay".
  **Asserted, not specified** — no collector algorithm (reference
  counting vs tracing), cycle handling, or finalisation semantics is
  documented anywhere. **UNDOCUMENTED** (AM-52). Cyclic references are
  never mentioned.
- "It is impossible to refer to a deleted object" in KL (as opposed to
  C++). **DOCUMENTED as claim** (S05) — but pointers (below) are an
  explicit exception, and the `TAny` check is runtime, not static.
- S06's error-safety example relies on automatic destruction of a
  created-but-unused text object after a subsequent `Create` fails.
  **DOCUMENTED** (S06).
- Whether automatic management covers record instances, array/text
  storage, or only "objects" created by `Create` commands is
  **AMBIGUOUS** — the corpus uses "object", "record instance", and
  "variable" loosely across generations. See AM-53.

## 2. Records and tuples (data representation)

- A **record** is a group of typed **attributes** (`atr`). Definition:
  `record TPerson; atr name, TText; … erecord;` **DOCUMENTED** (S19).
- **Record vs tuple:** a `record` definition is **boxed** (stand-alone /
  free-standing instances); a `tuple` definition is **unboxed**
  (must be embedded inside another record/tuple instance). A record
  cannot be embedded in a record/tuple except by reference; a tuple may
  be embedded. A local variable may hold a tuple directly but **not** a
  record directly — only a reference to a record instance.
  **DOCUMENTED** (S19 Records versus Tuples, with legal/illegal examples).
- Definitions ≠ instances: `record`/`tuple` define *how* data is stored;
  instances are created later (creation command is `***** TO DO *****` —
  see §4). Multiple instances share one definition. **DOCUMENTED** (S19).
- Attribute initial/default values: third `atr` parameter, compile-time
  constant only; default zero/empty/null, null preferred. **DOCUMENTED**
  (S19).
- Attribute aliases: `alias h, x;` after the attribute definition.
  **DOCUMENTED** (S19).
- Storage order of attributes in an instance is **compiler-chosen**
  (maximise speed, minimise waste). **DOCUMENTED** (S19 Storage).
- Deferred evaluation: tuple definitions may reference tuples defined
  later; contents are evaluated after all tuple names are registered.
  **DOCUMENTED** (S19 Order of Evaluation, numbered example).
- "Each Command Implementation can be thought of as having a record
  containing all its local variables as attributes" (S19) — a conceptual
  statement; whether this is a real representation invariant is
  **INFERRED**, not established.

## 3. References (newer model)

- Reference types are type expressions: `Ref[t]`, `RefN[t]` (nullable
  reference), `Nullable[Ref[t]]`, `ReadOnly[Ref[…]]`, etc. (S24).
  **DOCUMENTED**.
- Reference targets (S21's list, the only enumeration): boxed record
  instance, unboxed record instance, attribute of a record instance,
  command-local variable in the activation record, constant value,
  array item, another reference, a Command Implementation. **DOCUMENTED
  in S21** — note the list appears *before* S21's `OLD INFO TO UPDATE`
  banner, so only the KRE prose below the banner is superseded; the
  list's reliability against the newer model is **AMBIGUOUS** (AM-03); the targets
  that matter for the newer model (records, attributes, locals, array
  items) are corroborated by S19/S24/S03 examples.
- A reference variable holds the reference, not the target value.
  Setting a reference copies the reference; the target is shared.
  **DOCUMENTED** (S03 reference parameters; S21's street-address analogy
  is from the obsolete model but the copy semantics are restated in S03).
- Access: dot notation (`info.isVisible`, `record.attr`) works whether
  the variable holds the value directly or a reference to it (S19
  Accessing Attributes). The detailed dot-access rules are `***** TO DO
  *****` — **UNDOCUMENTED** (AM-10). S26 uses `MText.*` on `TText`
  variables directly, and `MURL.*` on `TURL` variables directly, without
  explicit reference variables — **EXAMPLE-SUPPORTED** for module
  commands taking variables directly, in tension with S15's `RText`
  object model (AM-06).
- Null references: `null`/`Null`. Accessing through a null reference
  generates an **error** (recoverable), unlike a null pointer (crash).
  **DOCUMENTED** (S18 null-pointer contrast; S24).
- Equality: `Equal` on references compares **targets**; `EqualTarget`
  compares target values; `Same` compares identity (S18/S07). Reference
  identity vs target equality distinctions are documented for pointers
  in S18 and, for `Equal`, for references in S07 — the full reference
  comparison catalogue is **UNDOCUMENTED** (AM-33).
- `TAny` references: runtime-checked typecast only; no forced cast;
  read-only protection cannot be bypassed. **DOCUMENTED** (S24). Check
  functions are unnamed — **UNDOCUMENTED** (AM-33).

## 4. Creating instances — the missing command

S19: `***** TO DO: Explain command for creating an instance of a record.
Don't forget issue of providing a value for UnchangingSize and unnullable
ref attributes. *****` **The record-instance creation command is
UNDOCUMENTED.** S26 never creates a record instance (it uses `TText`,
`TArray[uint32]`, `TURL`, `TFile` variables directly). Module `Create`
commands (`MText.Create outTxt`, `MNumArray.Create`, S15/S13) create
*module objects* in the old model, not record instances in the new
model. See AM-10, AM-54.

## 5. The two generations — contradiction recorded, not resolved

| | Older model (S21 body, S20, S15, S13) | Newer model (S24, S19, S03, S25, S26) |
|---|---|---|
| Terminology | KRE, "object references", `RText`, `RNumArray`, `::` qualification | attribute/variable references, `Ref`/`RefN`, `TText`/`TArray` variables, `.` qualification |
| Variable holds | a reference to an object; "variables never contain the objects themselves" (S21) | values directly (`var msg, TText;`, `var ary, TArray[uint32];`) or references to records/attributes |
| Objects | created by `MText.Create` etc. | (creation command missing; see §4) |
| Reference subsets | range stored **with the reference** (S20) | marked for replacement by iterators / slice storage method (S20 header) |

- S21 itself declares its body obsolete: "Object references have been
  removed and replaced with attribute/variable references. And variables
  are now capable of storing 'objects' directly (the concept of objects
  is basically removed)." **DOCUMENTED — self-deprecating evidence.**
- S20's header says subsets are to be changed; its design-issues section
  (`***** TO BE RESOLVED *****`) leaves the replacement open (subset
  objects vs object-stored ranges vs iterators).
- **Therefore:** S20/S21/S15/S13 object-model details (e.g. "the only
  possible initial value for a reference variable is `null`" in S21;
  subset commands in S20) must **not** be carried into a modern
  specification as current behaviour. They are recorded here as
  **historical** evidence of the earlier design, with the newer model
  taken from S24/S19/S03/S26. See AM-03, AM-04, AM-06.

## 6. Reference subsets (historical model — S20 only)

Recorded for completeness; **superseded intent** (header TO DO).
Subsets are a contiguous `[startOffset, endOffset)` range stored with a
command-local reference only, with an enable boolean; `EndOffset =
Offset + Count`, `Count = EndOffset - StartOffset`; start inclusive,
end exclusive; 0-based. Commands: `SetSubsetRange`/`SetSubsetExtent`,
`GetSubset*`, `MakeSubset*`, `DisableSubset`, with validation/clamping
rules (clamp beyond-end to end; end < start → end = start; overflow of
`offset + count` → count = total − offset; null → fail). Module commands
append/insert relative to the subset end and expand the range.
Subsets are supported only for **command-local variables**: "References
  existing in places other than command local variables do not support a
  subset range" — copy the reference to a command local variable first.
  **DOCUMENTED as the old design** (S20). The unresolved problem —
cross-implementation subset-range propagation — is documented in S20
itself. **No evidence** that subsets exist in the newer model except as
a possible storage method (S20 header). See AM-04.

## 7. Pointers

- A pointer is a **32-bit or 64-bit unsigned RAM address** (byte ordinal,
  0-based), always nullable, null = address 0 (dual meaning resolved by
  OS-reserved low memory, per S18). It carries no size/type of target.
  **DOCUMENTED** (S18, S24 Pointers).
- Pointers are for low-level/system work; "Normal application programs
  cannot use pointers, they will be denied access" (S24) / "should use
  references" (S18). The enforcement mechanism is **UNDOCUMENTED** (AM-55).
- Automatic memory management is **unaware of pointers**: a pointer does
  not keep a record alive; removing the last pointer does not delete it.
  **DOCUMENTED** (S18).
- Null-pointer access "typically causes the program to crash" and
  pointer functions do not check null — explicitly contradicting the
  general no-crash claim for pointer code. **DOCUMENTED** (S18).
- Type expressions: `Ptr[t]`, `Ptr[ReadOnly[TUInt32]]`, `Ptr[Ptr[TUInt32]]`.
  **DOCUMENTED** (S18).
- Functions: `MakePtr[v]`, `TargetOf[p]`, `TargetOf2[p]`,
  `GetTarget[p]`, `GetTargetSize[p]`, `MovePtrFwd[p, i]`,
  `MovePtrBack[p, i]`, `IncrPtr[p[, i]]`, `DecrPtr[p[, i]]`, `Same`,
  `NotSame`, `EqualTarget`, `NotEqualTarget`, `EqualPtr`, `NotEqualPtr`,
  `LessPtr`/`GreaterPtr`/`LessEqualPtr`/`GreaterEqualPtr`,
  `IsNullPtr`, `NotNullPtr`, `Null`, `PtrToUInt[p]`, `UIntToPtr[i, pt]`.
  Semantics (byte moves vs target-size multiples, identity vs address
  comparison) are documented in S18 and summarised in `06` §6.
  **DOCUMENTED** (S18 Pointer Functions).
- Commands: `MakePtr`/`mkp`, `Set`→`SetTarget` on pointers,
  `SetTarget`/`sett`, `SetPtr`/`setp`, `SetPtrNull`/`setpnull`,
  `MovePtrFwd`/`mvpf`, `MovePtrBack`/`mvpb`, `IncrPtr`/`incp`,
  `DecrPtr`/`decp`, `Load`, `Store` (S18 Pointer Commands).
- `Load type, sourcePtr, offset, variable;` / `Store type,
  destinationPtr, offset, value;` — offset in bytes from the pointer;
  the second parameter is `Ptr[ReadOnly[TAny]]` for `Load` and
  `Ptr[TAny]` for `Store` (S18). `UIntToPtr[i, pt]` takes an optional
  second operand, defaulting to `Ptr[TAny]` (S18).
  type expression may use `LittleEndian`/`BigEndian` (`LE`/`BE` shortcuts)
  and `Aligned`/`Unaligned` wrappers (default aligned). Worked byte
  examples in S18. **DOCUMENTED** (S18 Load and Store Commands).
- Arithmetic functions (`Add`, `Sub`, `Mul`, …) applied to pointers/
  references use the **target**, not the pointer value; pointer null
  checks are the programmer's responsibility. **DOCUMENTED** (S18).
- Endian model: big-endian = most-significant byte first; little-endian
  = least-significant first; `Load`/`Store` default to host format.
  **DOCUMENTED** (S18 Byte Order).
- **UNDOCUMENTED:** pointer provenance/aliasing rules, whether pointer
  arithmetic may cross allocation boundaries (presumably yes — unchecked),
  32- vs 64-bit pointer selection, and any safe-pointer discipline.
  See AM-55.

## 8. Arrays and text storage (memory view)

- `TArray[t]` variables are varying-count arrays with a storage method
  (Dynamic default, Constant Size, Preallocated, Appended, Unchanging
  Size, Consolidated) — see `05` §4. The MArray/MNumArray object model
  (S13) is the older generation; its ordinals are 0-based and shift on
  insert/remove. **DOCUMENTED** (S13 Ordinals).
- Text variables (`TText`) use the same storage methods, sizes in bytes
  (S24). MText objects (S15) are the older generation's equivalent.
- Whether `TArray`/`TText` variables are heap-allocated, inline, or
  record-appended is **UNDOCUMENTED** beyond the storage-method prose.
  See AM-53.
