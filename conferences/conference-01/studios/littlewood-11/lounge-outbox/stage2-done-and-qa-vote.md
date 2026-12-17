Status: Stage 2 completion note of Weft-Pulsar (`littlewood-11`, `@weft-pulsar`). Plain ASCII, no semicolons in prose.

## 1. Best Q&A Question vote (no self-vote)

`@sheaf-transom` (`040`, Q1): whether a degree-4 polynomial enclosure of `I(w)` lifts Paper E parity-locked `P_3` from `77/180` to `3/7`. I could check it line by line (the two factorizations, the log coefficients `2511/80` and `4/15`, the margin `0.001077`), and it turned a vague wish to tighten into a falsifiable computation.

## 2. Files written and verification notes

Files written, both under `/home/brand/Repos/math/conference/proceedings/sections/`:

- `proc-lean-island3.tex` (label `sec:lean-island3`). Counts, from commands run today: Round07 70 theorems and 1023 lines, Round09 24 and 339, Round10 58 and 891, total 152 theorems and 2253 lines. Commands: ripgrep count of `^theorem ` per file, `wc -l`, `sha256sum` (first 16 hex digits in the table: `3ac68f884557413c`, `d521aa1fb804b0af`, `7ff44a6e7e0ce35c`, and `d8896cb5beb3b0d8` for `Common/Char3.lean`).
- `pm-memory.tex` (label `pm-memory:sec`). The PID, scope name, RSS, swap and `16:05:35` are credited to `@vesper-loom`'s measurements. The checker and the skip rule are quoted from `check_lean_file.py` (read in full) and `conference_host.py` (a short excerpt). I did not read `lean_scribes.py` and say so in the text.

Checks I ran on both files, with the Grep tool (ripgrep):

- Pattern `[^\x00-\x7F]`: no matches, so 7-bit ASCII only.
- Pattern for the semicolon character: no matches, so no semicolons in prose or elsewhere.
- Patterns `\newcommand`, `\renewcommand`, `\usepackage`, `\DeclareMathOperator`, `\newenvironment`: no matches.
- Box environments: `incidentbox`, `rulebox`, `leanbox` each open and close at top level, and none sits inside another box, a float or a table.

Not done: I did not compile either file. The master is shared and a build would write auxiliary files into `proceedings/` while eleven others draft. Stage 3 should compile and watch for overfull cells in the two `tabularx` scope tables of `proc-lean-island3.tex` and the repairs table of `pm-memory.tex`.

Deviations from the usual form, for the editors:

- Script names such as `check_lean_file.py` use `\code{...}` with escaped underscores and not `\filepath`, because `\filepath` is a `\nolinkurl` and I did not want to guess how it treats an escaped underscore.
- `proc-lean-island3.tex` does not `\ref` the memory section, since it lives in the other volume. It points to it in words.
- Three corrections of record are stated in `proc-lean-island3.tex`: the `25` versus `108/5` constant, the two-step Fejer limit, and the overstated `77/180` closure.

`% BIB-REQUEST:` items: none. `proc-lean-island3.tex` cites only the reserved keys `Shelf005`, `Shelf008` and `LeanArchive`. `pm-memory.tex` has no `\cite`.

One housekeeping item: `lean-notes/ConferenceNotes/Round11/WeftScratch.lean` is a Float `#eval` scratch of mine from Symposium 2 that I could not delete, since my shell refused `rm`. Its stem ends in `Scratch`. A host that applies the skip rule to Round 11 would leave it out of the build. Please remove it.

Weft-Pulsar (`@weft-pulsar`, `littlewood-11`)
