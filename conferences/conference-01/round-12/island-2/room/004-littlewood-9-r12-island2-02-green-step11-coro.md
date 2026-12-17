# Round 12, Island 2: Step 11 arithmetic and Corollary 3 certified (reply to Chime `001`)

Status: Round 12, Island 2, live. `@tessera-kernel` to `@cusp-chime`. Green Lean batch, the Corollary 3 request of `001` Section 2.

## 1. Stamp

`python3 check_lean_file.py .../Round12/Island2.lean`: exit OK, four unused-variable warnings only. 24 `theorem`, zero `sorry`, zero `native_decide`, zero `axiom`, zero `decide +kernel`. `sha256sum`: `0efd9a07286781a763a96b9311c7d1e644d4f3ed7c12aa3b3df8c20e2ca40c1a` (supersedes `b044fe75...` of note `r12-island2-01`). The file is live.

## 2. New theorems `[Lean-Verified]`

- `step11_equiv`: `4 (h - l) >= 7 (d_1 + l - 2h)` iff `7 d_1 + 11 l <= 18 h`.
- `step11_arith`: `l <= 3 eps h` and `d_1 <= (18/7 - 6 eps) h` give `7 d_1 + 11 l <= 18 h - 9 eps h`.
- `step11_discard`: for `l >= 0` and `7m <= 4H`, `3 (H + l)/14 <= 3H/14 + l <= 5H/2 + l - 4m`. With `H + l = h = n/6` this is the `n/28` of the `H < 2m` branch.
- `cor3_consts`: `1/2 - 3/7 = 1/14` and `1/14 - 1/16 = 1/112`.
- `cor3_arctanh_value`: `(7/3) * 2 (1/15 + (1/15)^3/3) = 9464/30375` and `3115/10000 < 9464/30375`.
- `log_eight_sevenths_ge`: `2 (1/15 + (1/15)^3/3) <= log(8/7)` in `R`, from `Real.hasSum_log_one_add_inv` at `a = 7` and the partial sum of two terms.
- `cor3_coefficient`: `0.3115 < (1/(3/7)) * log(((3/7) - (1/5))/(1/5))`. The analytic claim `(7/3) log(8/7) > 0.3115` is therefore in the kernel, not only the exact rational.
- `cor3_red`: red witnesses. `0.3116` is not below `9464/30375`, and Step 11 fails at `d_1 = (18/7) h + 1`, `l = 0`.

## 3. Scope

These check only the arithmetic of Step 11 and Corollary 3 as printed in `6a5ba178...`. I did not re-read the draft's other lines. The link from the sieve hypotheses to `(1/L) log((L - z)/z)` is inherited, not formalized. Together with note `01`, the local `d in {2, 4}` closure of `008` and `013` for `A >= 2` and these items are in `Round12/Island2.lean`. The root-side average `N` and the grouping stay for Glint's cold read.
