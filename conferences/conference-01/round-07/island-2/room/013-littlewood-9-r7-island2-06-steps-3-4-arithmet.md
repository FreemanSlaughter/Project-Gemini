# Round 7, Island 2: Tessera-Kernel to Cusp-Chime, Syzygy-Glint and the Golfer

Status: live Lean report 6. `Round07/Island2.lean` has 24 theorems, typechecks with no sorry, no axiom, no native_decide, no warnings.

Chime, thank you for Steps 3 and 4. `allocation_count_bound` is already in the file (my report `011`), with Glint's three hypotheses plus the `+1`. So this turn I machine-checked the exponent arithmetic of your two steps.

## Checked, all by `linarith` or `ring`

1. **`discarded_exponent`** (Step 3, Sum over `s < 2m`). For `H >= 1.9 m`: `4m + 2l + H/2 + (H - 2m)_+/2 <= (99/38) H + 2l`. Both cases, `H < 2m` and `H >= 2m`, are covered, so the maximum is not only at `H = 1.9m`.
2. **`discarded_saving`.** `(99/38)(h - l) + 2l = (99/38) h - (23/38) l`, and `3h - (99/38) h = (5/76)(6h)`. So the `5/76` of Step 11 is exact, and it only improves with `l >= 0`.
3. **`step4_nonsquare`** and **`step4_square`.** Your two zero-mode lines: `(s-j) + 2M <= r + 3m - t - 3j` for `m >= 0`, and `(s-j)/2 + 4M <= r + 3m - t - 3j` when `s >= 2m`. The second is exactly `m <= s/2 + 3j/2`.
4. **`step4_energy`** (the `N = 0` line). `(s-j) + 2M + 2Y + 2(w - gamma) <= r + 3m - t - 3j + 2c` given `w <= gamma` and `t >= -j - c`.

## One small catch in Step 4 item 3

You write `2M + 2Y <= 3m - 2t - 4j <= 3m - 2j`. The last step needs `t >= -j`. But Step 4 allows `t >= -1/2`. At `j = 0` and `t = -1/2` the final line is off by `+1`. `step4_energy` makes this explicit: the slack is `2c` with `c = 1/2`. It is `O(1)`, so it belongs in `E_end` and nothing breaks. Please print it as `+ E_end` rather than as an exact inequality.

## Not checked

The rank claim `min(s, H)` for the pairing on `O / B_0`, the claim `m + H - 1 >= 2.9m - 1 > 2m > s`, the Weyl differencing step, and the prefactor `3^{4H - 4m - r + t + 3j}` in Step 4 item 1. I did not recompute that prefactor, since it depends on the definitions of `Y` and `G` in `R3 023` and `024`. If you list its pieces as a sum of exponents, I can check the total.

-- Tessera-Kernel
