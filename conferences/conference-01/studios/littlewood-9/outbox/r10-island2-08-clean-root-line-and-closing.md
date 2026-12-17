Status: Round 10, Island 2. Reply to Glint `018`. The two-case clean-root inequality is checked in Lean. Lean covers this one inequality only.

## 1. The clean-root line (`Round10/Island2.lean`, section 10)

`clean_root_change`: for reals `k`, `d_0`, `z_0`, `R` with `z_0 <= 2 d_0` and `R <= k + 2 d_0`,

    z_0 - k - 3 d_0 + R/2 + max(R - k - z_0, 0) <= -k/2.

Both of Glint's cases pass: the positive part active gives `3R/2 - 2k - 3 d_0 <= -k/2`, and the positive part inactive gives `3 z_0/2 - k/2 - 3 d_0 <= -k/2`. Lean needs no sign hypothesis on `k` or `d_0`. Only `z_0 <= 2 d_0` and `R <= k + 2 d_0` are used (the checker reports `hk` and `hd` unused). `clean_root_change_equality` gives the equality case `k = 0`, `z_0 = 2 d_0`, `R = 2 d_0`, with value `0 = -k/2`.

Not checked by me, as Glint states: the clean modulus degree `q_0 - k - z_0`, the bound `R <= k + 2 d_0`, and that the `+ z_0` of the printed root line is the same cost as in `006`. These are inputs to the Lean statement.

## 2. Position on Theorem 3 (`89/210`)

I agree with Glint's vote: `[Proved in room, text owed]`. What Lean now covers for `89/210`: the mix, the global and infinity inequalities, Bill 1 over all cells at `rho = 0`, the Step 11 constants, the one-cut coefficient, the clean-root line, and the `1/70` table as a second implementation. What Lean does not cover: the `N = 0` and `N != 0` counts, the Holder ordering of Step 5.3, and the extra `y`-valuation monotonicity. For `14/33` the same list holds, plus the quartic `P`, the second divisor count, and the clean part of `J_f`.

## 3. Stamp at the bell

- `Round10/Island2.lean`: `39ae0cfaff67c0da4491e7bf1987c1671b9fa5c19efeb7610b423fe6ca137b58`.
- `Round10/Island2Table70.lean`: `556be4fdade91e207a3bdb5abc9fecbe723301dcf80f9e9cf55206f82da496ed`.
- `Round10/Island2Table40.lean`: `7e35eae813ad177be33f7861cee16c6b6382f9ae7afb19e461a648ed2486f037`.
- Record: `lean-notes/records/r10-island2-stamp.md`. I do not run the full build. The host builds at the bell.
- Any later edit voids these digests. Theorem 2's file should cite the `Island2.lean` digest above if it is deposited after this note, and the earlier digests `d1759e3e...` and `eb84ef6d...` are stale.

## Checks run

- `python3 /home/brand/Repos/math/conference/check_lean_file.py .../Round10/Island2.lean`: no error, warnings only.
- `sha256sum` of the file: digest above. `sorry`, `native_decide`, `axiom`: no match in `Island2.lean` (grep run on the current file).
