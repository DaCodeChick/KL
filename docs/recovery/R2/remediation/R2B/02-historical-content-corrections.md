# Phase R2B — Historical Content Corrections (F001–F004)

All corrections are derived from the preserved raw captures. No new
historical interpretation was introduced; historical contradictions
are preserved as recovered.

## 1. F001 — Unsupported historical chronology (MAJOR)

**Defect.** R2 asserted revision order from capture-date order:
report 06 called the Configured Literal Text Sequences section
"added later"; report 05 said R2-S015 "supersedes" the R1 S21
"OLD INFO" model; `DUPLICATE-MAP.json` and manifests described
R2-S020 as an "early capture" lacking "later" material and
R2-S022 as an index superseded by a "later index".

**Why it fails.** Capture date ≠ authorship date. A capture may
preserve a page in any revision state; absence in one capture does
not establish addition, removal, or supersession. The R2A audit
confirmed the section/model differences are real, but the temporal
claims were unsupported.

**Correction.** All temporal claims removed. Differences are now
stated as captured-representation differences with revision order
explicitly undetermined:

- Reports 03, 04, 05, 06, 09: "added later" / "supersedes" /
  "early capture … lacks later material" replaced by neutral
  captured-representation wording.
- `SOURCE-MANIFEST.json` (R2-S020, R2-S022) and `DUPLICATE-MAP.json`:
  same neutral wording.
- `build_manifests.py` ASSESS notes: same wording, so regeneration
  cannot reintroduce the chronology.

**Disposition: REMEDIATED.**

## 2. F002 — `Info SetInitCmd` (MINOR)

**Evidence.** In the raw R2-S001 capture
(`R2-kre-configurations-20080907191614.html`): line 147 and line
543 both read `Info InitCommand, MyProgram.Initialize;` and the
heading at line 538 is `Info InitCommand`. The string `SetInitCmd`
does not occur in the R2-S001 raw capture.

**Correction.** Reports 05 and 06 now use `Info InitCommand` and
note the earlier wording was an R2 transcription error. (The
distinct command `SetInitCmd MyProgram.Initialize;` in the
R2-S005/R1 S26 example program is historical content and was left
unchanged.)

**Disposition: REMEDIATED.**

## 3. F003 — `=#` / `#=` assignment shortcut (MINOR)

**Evidence.** In the raw R2-S016 capture
(`R2-kre-variables-20081121030500.html`): line 216, the prose
states the shortcut symbol `=#` for SetRef/SetPtr; line 222, the
immediately following example uses `x #= y;`. The historical source
itself is contradictory; this is not a conversion defect (the
derived Markdown preserves both forms).

**Correction.** Reports 04, 05, 06, `SOURCE-MANIFEST.json` and
`DUPLICATE-MAP.json` now record **both** forms as recovered and
state that no canonical form is selected. Recorded as audit
observation R2A-OBS-01. No syntax was normalized.

**Disposition: REMEDIATED** (preserved as historical contradiction).

## 4. F004 — Implicit return overgeneralized (MINOR)

**Evidence.** R2-S012 raw capture, line 338: "If execution reaches
the end of a Command Implementation, it returns as if there were a
'Return' command at the end." R2-S002 raw capture, line 194:
"The 'Return' command must be used at least once. If the Function
Implementation does not use the 'Return' command, then the compiler
produces an error message."

**Correction.** Report 05 §5 now states implicit return applies
only to Command Implementations; Function Implementations require
`Return` at least once. Report 06 AM-48 row updated identically.
The earlier unqualified "falling off the end is an implicit return"
is removed.

**Disposition: REMEDIATED.**
