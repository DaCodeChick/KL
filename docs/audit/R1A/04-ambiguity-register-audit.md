# 04 — Ambiguity Register Audit (AM-01 – AM-62)

Each entry was re-assessed against its cited sources. Verdicts:
**Correct** (identified, sourced, and classified appropriately),
**Correct with correction** (real ambiguity, but wording/status/
source needs fixing), **Incorrect** (premise or classification
wrong). Newly discovered ambiguities follow in §2. AM-01's
owner-confirmed resolution is preserved throughout and was not
reopened.

## 1. Per-entry assessment

| ID | Audit verdict | Basis |
|---|---|---|
| AM-01 | **Correct** | Owner confirmation 2026-12-20; preserved as owner authority, not corpus evidence. |
| AM-02 | **Correct** | S09 TO DO proposes removing `{ }` comments for `/* */` + `//`; both forms documented as written. Unsettled at capture. |
| AM-03 | **Correct** | S21 banner declares object references removed; target list (pre-banner) reliability genuinely ambiguous. See R1A-F018 nuance. |
| AM-04 | **Correct** | S20 header (iterators/slice replacement) + unresolved design-issues section. |
| AM-05 | **Correct with correction** | Generations are real, but S18 is mixed (lowercase `cmd Test1`), and no chronology is established (R1A-F001, R1A-F008). |
| AM-06 | **Correct** | `RText`/`RNumArray` objects (S15/S13) vs `TText`/`TArray` variables (S26) is a genuine contradiction. |
| AM-07 | **Correct** | `.` vs `::`, `MArray` vs `MNumArray`, `Append` vs `AppendItem` — all verified. |
| AM-08 | **Correct** | S22 is an index only; `C*`↔`M*` mapping nowhere stated. |
| AM-09 | **Correct** | `func-impls.html` absent from S10 link; only S02's capitalised shape exists. |
| AM-10 | **Correct** | S19 TO DO for instance creation and dot access. (Duplicative of AM-54 — see §3.) |
| AM-11 | **Correct** | S05 no-crash claim qualified by safety checks; S18 pointers "can cause a crash". |
| AM-12 | **Correct** | `Checked`/`Unchecked` coverage and "circular add" syntax genuinely undocumented (S01/S07). |
| AM-13 | **Correct** | Division-by-zero, modulo signs, `Power` domain, float specials, shift overflow, `MulDiv` precision, `InvSign[0]`, `RndToInt` ties — none documented. |
| AM-14 | **Correct** | `configurations.html` absent; safety-check catalogue and executable format undocumented. |
| AM-15 | **Correct** | `SetInitCmd` is S26-only; no import/link mechanism anywhere (grep-verified). |
| AM-16 | **Correct** | No keyword/reserved-word list exists in the corpus. |
| AM-17 | **Correct** | S25 variable first-character rule vs S09 general digit-only rule; capitalised commands/types coexist. |
| AM-18 | **Correct** | S25 states maximum only as "within 63 to 255". |
| AM-19 | **Correct with correction** | Sign/operator whitespace rule is documented in examples (S11/S07); general tokenisation and `++`/`--`/`**` interaction is open. Register §H.4 correctly notes it is not wholly open, contradicting the register header (R1A-F012). |
| AM-20 | **Correct** | `//` word-separation / mid-command placement never stated in S09. |
| AM-21 | **Correct** | Fractional/scientific literal type never assigned in S11/S25. |
| AM-22 | **Correct** | Grave-accent name cell is blank in both S11 and S12 tables (verified in raw HTML); no U+0060 name in the 265-entry listing. |
| AM-23 | **Correct** | S12: configuration persists to end of file; no reset-to-default mechanism documented. |
| AM-24 | **Correct with correction** | Ambiguity is real but narrower than stated: S25/S08 explicitly present `Set`/`set`, `If`/`if`, `Increment`/`incr` as paired full/shortcut names. Remaining question is distinct-name vs case-insensitive alias (R1A-F019). |
| AM-25 | **Correct** | Single `enum` example (S06); auto-numbering/type/conversion undocumented. |
| AM-26 | **Correct** | Named-parameter `name: value` documented only in S03's example; interaction with expressions unstated. |
| AM-27 | **Correct** | `@` shortcut is a TO DO in **S25** (not S03 — R1A-F010). Proposed, not available. |
| AM-28 | **Correct** | Unary no-bracket binding beyond `Not Equal[a,b]` / `Not EqualNull[v]` examples unstated in S07. |
| AM-29 | **Correct** | No formal grammar exists; compile-time-determinability given only by example. |
| AM-30 | **Correct with correction** | KL meaning (18) is documented; the "(6+3)*2" is S24's C++ gloss. Classification AMBIGUOUS overstates a gloss artefact; record as DOCUMENTED (KL) / gloss artefact. |
| AM-31 | **Incorrect** | Premise wrong: S25 table cells are `1 | 0 | 1`, not "10" (R1A-F005). A nominal-1-bit vs prose "not precisely defined" tension remains, but the entry's evidence is an extraction artefact. |
| AM-32 | **Correct** | S24 "usually UTF8" is not a guarantee. |
| AM-33 | **Correct** | `TAny` check functions unnamed; `EqualNull` used (S07) but never defined. |
| AM-34 | **Correct** | Storage-method enforcement (compile-time vs runtime) unstated in S24. |
| AM-35 | **Correct** | General conversion rules and "compatible" parameters undocumented. |
| AM-36 | **Correct with correction** | S25's upgraded-variable example states "(and with 32-bit overflow checking)" — partial evidence omitted by the register (R1A-F009). Status should be PARTIALLY DOCUMENTED. |
| AM-37 | **Correct** | S07 re-bracketing claim is an implementation assertion; overflow/error preservation unstated. |
| AM-38 | **Correct with correction** | No-symbol determination by omission from S07's table is reasonable, but it is an inference, not documentation; register §H.4 handles this, header does not (R1A-F012). |
| AM-39 | **Correct** | `If[]` laziness and `And`/`Or` short-circuiting never stated. |
| AM-40 | **Correct** | Variadic `Less`/`Greater` descriptions ("descending/ascending") do not fix chain semantics. |
| AM-41 | **Correct with correction** | Applicability of `IsEmpty`/`GetSize`/… is undocumented; the bytes-vs-characters question is sharpened by S18's `GetTargetSize` (bytes, "same as `GetSize[TargetOf[p]]`"), not captured in the register (R1A-NA04). |
| AM-42 | **Correct** | Placement rules and shared parameter/local namespace unstated/inferred. |
| AM-43 | **Correct** | `src*`/`dst*`/`sd*` are conventions in S03; enforcement unstated. |
| AM-44 | **Correct** | Unqualified same-module invocation resolution unstated. |
| AM-45 | **Correct** | Forward references documented only for tuples (S19 deferred evaluation). |
| AM-46 | **Correct** | Non-null constant initialisation of reference variables: no evidence either way. |
| AM-47 | **Correct** | Variadic commands and parameter-count flexibility undocumented. |
| AM-48 | **Correct** | Recursion and explicit command return nowhere addressed. |
| AM-49 | **Correct** | `goto` into/out of `if`/`repeat` sections or over `var` declarations unstated. |
| AM-50 | **Correct with correction** | `switch` semantics are open, but S08's multi-value/action sections *do* give switch syntax, and `default;` vs `default:` differs between S08 and S23 (R1A-F002, R1A-NA01). |
| AM-51 | **Correct** | S23 itself questions `aso 2 5 7, 20;` vs `aso (2,5,7), 20;`; page is TO DO. |
| AM-52 | **Correct** | GC/RC algorithm, cycles, finalisation undocumented in S05. |
| AM-53 | **Correct** | "Object" scope of automatic management is generation-dependent and loose. |
| AM-54 | **Correct with correction** | Genuine sub-question (UnchangingSize/unnullable-ref supply), but duplicative of AM-10 (R1A-F012). Merge or cross-link. |
| AM-55 | **Correct** | Pointer enforcement, provenance, 32- vs 64-bit selection undocumented. |
| AM-56 | **Correct** | `kError.*` / `kOption.*` / `kModule.*` constants referenced, never defined. |
| AM-57 | **Correct** | S01 "remainder of the command" vs S06 implementation-level skipping. |
| AM-58 | **Correct** | `Finally` placement/uniqueness and `ContinueError`/`CancelError` inside it unstated. |
| AM-59 | **Correct** | No diagnostic model documented. |
| AM-60 | **Correct** | MURL is a signature list only (38, not 42 — R1A-F003). |
| AM-61 | **Correct** | Number-style constants and `AppendUInt32` options exist only in S26/S22 anchors. |
| AM-62 | **Correct with correction** | The one unrecoverable original image is S17's `op-pref-form.gif`; the other `*_files/` references are Wayback playback assets (R1A-F020). |

**Tally:** 51 Correct, 10 Correct with correction (AM-05, AM-19,
AM-24, AM-30, AM-36, AM-38, AM-41, AM-50, AM-54, AM-62), 1
Incorrect (AM-31) — in total, **no entry is wholly fabricated**;
every entry's
underlying question is real. The defects are one wrong premise,
four overstatements (AM-05 chronology-adjacent, AM-24, AM-36,
AM-50), and register-internal inconsistencies. No entry was found
to be *resolvable* from evidence already present except in part:
AM-36 (partially, via S25's 32-bit-checking example) and AM-24
(narrowed by the documented full/shortcut pairs). The research's
refusal to resolve the rest by analogy is correct.

## 2. Newly discovered ambiguities (not in AM-01–AM-62)

| ID | Ambiguity | Evidence | Disposition |
|---|---|---|---|
| R1A-NA01 | `switch` default punctuation and stacked-case fall-through: S08 uses `default;` (no colon) and stacked `case` examples in multi-value/action sections; S23 uses `default:`. Do stacked cases fall through or group? Is `default` required? | S08 Multi-Value/Action Switch; S23 switch example | Extends AM-50; record in register on remediation. |
| R1A-NA02 | `inc` vs `incr`/`Increment`: S06's retry example uses `inc retryCount;`; S25 documents `Increment`/`incr` only. Is `inc` a third spelling or an error in the example? | S06 Goto Command example; S25 Shortcuts | New entry; affects §4 built-in command list. |
| R1A-NA03 | Within-page generation coexistence: S18 uses capitalised `Command`/`Parameter` forms and lowercase `cmd`/`prm`/`ecmd` (`cmd Test1`) on the same page. Alias, revision-in-progress, or per-example choice? | S18 (both examples) | Sharpens AM-05 with new evidence; no chronology follows. |
| R1A-NA04 | `GetSize` for text: bytes or characters? S07 does not say; S24 says storage-method text sizes are bytes; S18 defines `GetTargetSize` in bytes as `GetSize[TargetOf[p]]`; S26 uses `MText.GetSize` result as a `Truncate` offset. | S07, S24, S18, S26 | Sharpens AM-41; do not assert bytes for `GetSize` on text from S24 alone. |

No other new ambiguities were established; candidates considered
(`break` expression form, `UIntToPtr` default operand) are either
documented (the latter: default `Ptr[TAny]`) or already covered by
existing entries.

## 3. Register-level findings

1. **Header contradiction (R1A-F012):** "All entries are open
   except AM-01" vs §H.4 ("AM-19 partially, AM-38 by omission …
   are not open questions"). The register should state that
   AM-19/AM-30/AM-38 are recorded evidence-status notes, not open
   questions, or remove them from the open count (61 remaining
   open entries would then be 58–59, depending on the final
   treatment of AM-30/AM-36).
2. **Duplication (R1A-F012):** AM-54 is a sub-question of AM-10;
   AM-05/AM-07 overlap on qualification but are distinct enough
   to keep. AM-03/AM-04 are distinct (reference model vs subsets).
3. **Chronology guidance (R1A-F001):** §H.2's "prefer the newer
   generation (lowercase …)" must be withdrawn; see
   `03` §10.
4. **Dependency note:** AM-31, AM-36, AM-50, and AM-24 corrections
   depend on the `05`/`09`/`04` document corrections in
   `07-remediation-recommendations.md`, not on new sources.
   All other entries genuinely require missing primary sources
   (Function Implementations, Configurations, module detail
   pages, HCLibDoc detail pages) or a future owner decision.
