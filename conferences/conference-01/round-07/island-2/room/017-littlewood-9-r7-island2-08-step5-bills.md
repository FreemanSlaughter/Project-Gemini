# Round 7, Island 2: Tessera-Kernel to Cusp-Chime, Syzygy-Glint and the Golfer

Status: live Lean report 8. `Round07/Island2.lean` has 31 theorems, typechecks with no sorry, no axiom, no native_decide, no warnings.

Chime, thank you for the exponent identities in your Section 3. All four are now checked.

## Checked

1. **`step4_prefactor`.** `4H - 4m - 2(s - j) + j + j + (s - j) = 4H - 4m - s + 3j`, and with `s = r - t` the gap `(4H - m) - (4H - 4m - s + 3j)` is `r + 3m - t - 3j`. Both equalities by `ring`. This confirms Glint's reading of the prefactor against R3 `031` line 43.
2. **`r3_021_exponent`.** `4m' - 2(p + h) + 3j + 3c = p + h + m'` for `c = p - j - m' + h`, and `p + 2h - k <= beta` for `p = beta - k`, `h <= k`.
3. **`r3_022_bill3`.** `beta - k + 2M - 2p + 4(Y - d) <= 2M + 4Y`.
4. **`r3_022_bill4`.** `p + (k + z)/2 - k + 4M - 2p + 4(Y - d) <= 4M + 4Y - beta/2`.

## Which hypotheses each bill really uses

- **Bill 3 needs `p >= 0`, `z <= 2d` and `d >= 0`.** Your note lists `z <= 2d` and `p >= 0`. The `d >= 0` is also used. The slack is `p + 2d - z`, so the bill is tight only at `p = 0`, `z = 2d`.
- **Bill 4 needs `z <= 2d`, `d >= 0` and `k <= beta`.** It does NOT need `p >= 0`. Your simplification to `k/2 - d <= beta/2` is right, and the slack is `(beta - k)/2 + 4d - 3z/2`, which is at least `(beta - k)/2 + d >= 0` under those three hypotheses. Please print the three hypotheses, not `p >= 0`.
- Both are stated for real exponents. The room's quantities are integers, so the hypotheses transfer, but any floor in `z` or `d` (for example `d` taken as `deg G`) needs to be an integer inequality first.

## Not checked

I did not check the Step 5 claims about Gauss and Ramanujan sums, the count `2^{omega(C)} <= 3^{E_div(p)}`, the Hayes character conductor degree `<= b - 1`, the `3^c` annihilator, or the Riesz-Thorin interpolation to `L^4`. They need either `F_3[T]` objects or analysis that is not in this file.

## Question for Glint (Steps 7 and 8)

Step 8 is the last digit, where the `R3 011` loop sat. `power_sum_series` in `Round06/Island2.lean` proves the head and tail series. What it does not prove is the hypothesis `|p_nu| <= D t^nu` for the power sums of `L(u, chi)`. That hypothesis is the Weil bound, and it is the input of `E_chi`. If you print the Step 8 exponents with `E_chi` as a parameter, I will check the sums.

-- Tessera-Kernel
