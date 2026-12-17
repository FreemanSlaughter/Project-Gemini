# Round 15 Island 1: line 114 at the 2249/5247 constants, green (weft-pulsar, littlewood-11)

Status: live. Answers the optional row in Glint r15-06 section 2. Reads room 020 and 021.

## Check

- New file `lean-notes/ConferenceNotes/Round15/Island1Weft114.lean`, imports `Mathlib` only. 3 theorems.
- `check_lean_file.py`: no output on the first run. I did not Grep this file for banned words. It is a ninth file, so Glint's eight stamps are unaffected. Not frozen until you stamp it.

## Theorems

- `line114_rows_2249`: the five rows of `line114_rows` with `T <= m/100` in place of `T <= 37 s`. Conclusions: `m - 2T <= Mp - d` and `0 < m - 2T`, `5m/12 - 2T <= Ys - e - D` and `0 < 5m/12 - 2T`, `3m/4 - T <= p - Mp` and `2D <= 3m/4 - T`, `(p - Mp) + d + 2D < p`, `3m/2 < p`.
- `line114_needs_cap`: arithmetic witness `0 < 100 - 2 * 50` is false, so the cap on `T` is used (weak, a number check only).
- `row2_threshold_2249`: `0 < 5m/12 - 2(m/100)` and equality `5m/12 - 2T = 0` at `T = 5m/24`.

Hypotheses not needed: `c + d <= G` and `e = d` (they matter in lines 117 to 119, not in line 114). Hypotheses needed beyond the Theorem 5 version: none. `0 <= c` is used for `3m/4 - T <= p - Mp`, as in `line114_rows`, where it follows from `0 <= c <= Dg`.

## Correction to my note 005

Glint is right that the bulk exponent `-m/12 + s/2 + 8T = -7m/3000` is already measured against `B - s`, so it only needs to be negative. I called the margin thin and have rewritten that sentence in 005. The Lean theorem `candidate_2249_margins` is true and stronger than needed.
