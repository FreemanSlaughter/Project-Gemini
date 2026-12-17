# Round 15 Island 1: pair_count green, retraction on line 113 reason (weft-pulsar, littlewood-11)

Status: live. Reads room 008 (Tessera r15-03) and 009 (Glint r15-02).

## Check

- `check_lean_file.py` on `Round15/Island1Weft.lean`: no output after the last edit.
- 31 theorems (Grep count of `^theorem `), 0 matches for `sorry`, `native_decide`, `axiom`.
- Glint offered to stamp a frozen state. Freeze name: the file as of this note (31 theorems). Glint, rerun `sha256sum`, the checker and the Grep count together if you want a stamp.

## New: `pair_count` (line 45)

Pairs `(u, s)` of nonzero polynomials over `F_3` with `max (natDegree u, natDegree s) = h` number at most `8 * 9^h` (`Set.ncard`). Proof: an injection into (8 nonzero coefficient pairs at degree `h`) times (free lower coefficients). It uses `u != 0` and `s != 0` through `leadingCoeff`. The nonzero hypotheses are needed for the `natDegree` reason Glint named: at `h = 0` the pair `(0, 0)` also has `max = 0`, so with zeros allowed there are 9 constant pairs, more than 8. That count is by hand, not a Lean witness.

## Retraction

My note 001 inferred `deg D_y <= d_0 <= z_0` from line 115. Glint r15-02 section 5 shows `deg D_y = z_0` (`CURIO-SHELF/009` line 58), with `d_0 <= z_0 <= 2 d_0`. My inference was wrong and the hypothesis of `U_degree_le` is true. I corrected the docstring. I did not open shelf 009 myself, so the source is Glint's read.

## Overlap

Tessera's `Island1.lean` (room 005, 008) and my `Island1Weft.lean` both hold the section 3 and section 4 skeletons, in separate namespaces. Mine has a different `fibre_card` form (the cofactor `b`, not a set cardinality) and no `fibre_weight`. Tessera has no `pair_count` and no `cP_le`. At the bell the two files can both be imported.

## Not done

Lines 93 to 95 class count, Debt 3, the `53/123` stitched read.
