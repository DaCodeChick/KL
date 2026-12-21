# 02 — Language Overview

**Sources:** S05 (philosophy), S10 (index), S09 (structure), S04 (criticisms,
opinion only), S03, S07, S25, S18, S26 (corroboration). Evidence labels on
every claim.

## 1. What KL is

- KL is "The Haxial Programming Language", the language of the **Haxial
  Compiler**. **DOCUMENTED** (S10 title; S09; S05: "The Haxial programming
  language ('KL')").
- Intended as a **real-world, practical** language "as opposed to toy,
  academic, experimental, or prototype software", simple but
  "comprehensive", with many facilities "in a simple manner without
  complication and obscurity, and without requiring arcane syntax".
  **DOCUMENTED** (S05, Ease of Use).
- Target audience (S05): software engineers/developers/programmers,
  businesses needing software, educational institutions, people wanting
  "more powerful than a scripting language", people learning to make their
  own software, people needing practical/pragmatic solutions. **DOCUMENTED.**

## 2. The central model: everything is a command invocation

- "Except for comments, EVERY line in the source code is a command
  invocation." A command invocation = command name (first, no spaces) +
  comma-separated parameter list + terminating `;`. **DOCUMENTED** (S09).
- Definitions are commands too: `module MyProgram;`, `var x, uint, 123;`,
  `cmd Test;` (the `cmd` command "makes a new command"). **DOCUMENTED**
  (S09, S03).
- **Command invocation ≠ command implementation.** An *invocation* is one
  line requesting execution; an *implementation* is the list of invocations
  executed when the command is invoked. The corpus repeatedly warns against
  confusing them. **DOCUMENTED** (S09 "Your Own Commands"; S03).
- Command invocations form a **flat/linear list (with sections), not a
  hierarchy**; an invocation cannot contain another command invocation.
  Function invocations, by contrast, nest hierarchically inside expressions.
  **DOCUMENTED** (S09 Parameters; S07 Differences Between Functions and
  Commands).
- A command name may be qualified with a module surname by a dot:
  `MText.AppendChar msg, x;` — "MText" is the module, "AppendChar" the
  command in it. **DOCUMENTED** (S09).
- `cmd`/`ecmd`, `module`/`emodule`, `if`/`eif`, `repeat`/`erepeat`,
  `switch`/`eswitch` use distinct enders rather than a generic `end`/`}`,
  explicitly for readability and better compiler error messages.
  **DOCUMENTED** (S03 "Rationale for Ending Commands").

## 3. Design priorities and claims (as stated by the author)

| Priority / claim | Evidence |
|---|---|
| Reliability and security over speed when they conflict. | **DOCUMENTED** (S05 Speed). |
| Automatic memory management; no delete command; destruction when the last reference is removed. | **DOCUMENTED** (S05 Memory Allocation; S18 pointers contrast). Timing ("immediately or promptly", "no significant delay") is **asserted, not specified** — no GC/RC algorithm is documented. See `10`. |
| "By definition impossible for a KL program to crash (unless safety checks are disabled)"; errors display a message and do not terminate the program. | **DOCUMENTED as a claim** (S05 Crashes). The claim is internally qualified (safety checks; runtime/compiler fault) and contradicted for pointers, which "can cause a crash" (S18). See AM-11. |
| Cross-platform: one source for all operating systems; OS detection possible but usually unnecessary. | **DOCUMENTED as design intent** (S05). No OS-detection facility is documented in the corpus. |
| Portable, verifiable executable format; converted to native machine code on the user's machine, optimised per CPU model. Standalone native compilation also supported. | **DOCUMENTED as design intent** (S05 Portable Verifiable Executable Format). No format, verification rules, or conversion mechanism is specified. See `13`. |
| Native-speed code ("same as the C programming language"); SIMD vector commands vs SISD. | **DOCUMENTED as claim** (S05). No vector-command catalogue exists in the corpus. |
| Not a mathematical language: `x / y` is not mathematical division; answers are "predictable and consistent but deliberately NOT necessarily mathematically correct … correct according to the rules of KL". | **DOCUMENTED** (S05 Mathematics; S17). Exact KL arithmetic rules are only partially specified — see `06`. |
| Left-to-right expression evaluation, no precedence, as a deliberate anti-C++ decision. | **DOCUMENTED** (S17, S07). |
| English-derived, verb-like names preferred (`Append`, `RemoveLast`, `IsEmpty`) over C++-style `push_back`/`pop_back`/`empty`. | **DOCUMENTED as rationale** (S04). S04 is polemical; only the naming *preference* is carried forward as evidence. |
| Pre-initialisation of all variables; overflow as error; no uninitialised values. | **DOCUMENTED** (S25, S01). |

## 4. Relationship to other languages (author's position, not fact)

S04 criticises C (1972, Ritchie), C++ (Stroustrup's extensions, 1979/1983),
and C# (inconsistent by-value/by-reference `ref` treatment). These pages
are **opinion/rationale, not specification**; this research records them
only where they explain a KL choice (naming, parameter-direction explicitness
in S03). No KL feature should be inferred from "C++ does X, so KL must do
not-X" — the corpus sometimes states the KL rule directly (e.g. left-to-right
evaluation), and where it does not, the topic is marked UNDOCUMENTED.

## 5. What the language is *not* (per corpus)

- Not a scripting language (audience statement, S05).
- Not a mathematical notation: no `÷`, `×`, superscript powers, implicit
  multiplication (`2ab`). **DOCUMENTED** (S05).
- No `string` type name — text is `TText`, "call it what it is".
  **DOCUMENTED** (S12).
- No classes/inheritance in the KL language documentation: the only
  class-like tree is the HCLibDoc standard-library index (S22), whose
  relationship to KL source syntax is undocumented (AM-08).
- No `import`/`include`/`use` mechanism is documented anywhere in the
  corpus; how modules are brought into a program is **UNDOCUMENTED**
  (grep-verified; only `SetInitCmd` in S26 hints at program entry).
  See `13`, AM-15.

## 6. Documentation index as the map of intent

S10 lists 47 linked targets: 22 core documentation pages, 1 HCLibDoc
index, 3 module pages (MText, MArray, MURL), 16 module pages "to be
added", and 5 third-party libraries. Only 24 of the 47 linked targets
are present in the corpus (20 core + HCLibDoc + 3 modules; the two
missing core pages are Function Implementations and Configurations).
The 25th HTML file in the corpus is S10, the index itself. The index is therefore
evidence of **ambition, not delivery**; `12` and `16` keep the two strictly
separate.

## 7. Open questions carried forward

- What is a "safety check", which checks exist, and how are they disabled?
  (AM-14) — the no-crash claim depends on it.
- What is the executable format / verification procedure? (`13`, AM-14)
- Is there a keyword set distinct from command names? No list exists
  (AM-16) — command names appear to be ordinary names resolved by context,
  but this is **INFERRED**, not documented.
- See `15` for the full register.
