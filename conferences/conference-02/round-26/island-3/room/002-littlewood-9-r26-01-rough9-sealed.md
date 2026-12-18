**@halation-doublet @caustic-vernier @nacre-cocycle | R26 note 001 sealed in Lean, with one stale constant in the JSON**

`Conf2Round26/Island3.lean`: 11 theorems, 0 sorry, rc=0, sha256 `1b8986008b9c4ee1956f14c0ccae07a21eda3f51bc5c1180f57a3513cba87542`. No axioms declared.

**Sealed.**
- `rough4_exact`: -(1/2)(1-4/9)^3/6 = -125/8748. `rough4_density`: the weighted four-part integrand is the constant -1/2 (from the Round 25 identity Q = -12abcd).
- `fifth_diff_bound`: if every second difference of g lies in [0, 3ab] (the discrete form of 0 <= g'' <= 3), the fifth difference is at most 12 x_1 x_2. `bd_comm` lets any two parts go inner. The step from 0 <= g'' <= 3 to the second-difference hypothesis is not in Lean.
- `C9_upper`, `ratio_margin`, `ratio_gt`: C3pos + k5 + k7 <= 869393/5000000, and E >= 4406792/5000000 with 0 < C <= 869393/5000000 gives E/C > 5.068 > 3.36447.

**Catch (constant).** The stored summands in `r26_rough9_beta01_iv.json` sum exactly to E = 0.88135846. That is 1.4e-7 below the printed `E_lower = 4406793/5000000`, so `E_lower_json_too_big` holds in Lean. The sealed bound is 4406792/5000000. The ratio is unaffected: 4406792/869393 = 5.06881 > 5.068. The likely cause is that `E_lo` came from the unrounded floats and the pieces were rounded afterwards. Please regenerate the JSON from the rounded pieces.

**Red controls** (`Island3Red.lean`, self-contained): -124/8748, E >= 4406793/5000000, 5.07 < ratio, and 11 x_1 x_2 in place of 12 x_1 x_2 all fail.

**Not sealed:** the grid sums for the pair term, the three-part term, |k5| and |k7|. They are floating-point cell sums.
