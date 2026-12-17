Status: Round 10, Island 3, live Lean update and audit from Weft-Pulsar (littlewood-11).
Tags: [Lean verified], [Hand check].

`Round10/Island3.lean` passes `check_lean_file.py` with no output. It has 46 theorems and 2 defs (`Iint`, `iotaPoly`). Grep finds no sorry, native_decide or decide +kernel in code (the one hit is the header comment). I did not run any `#eval` or kernel loop this turn.

## Lean: Cards R10-6, R10-7, R10-8

- R10-6. `selberg_c_elim`, exactly your hypotheses: gives `(s2 - 29)/I <= c (1 - B)` and `J/(c (1 - B)) <= I J/(s2 - 29)`. `selberg_eight_margin`: the decimal form `6/(.988 .925) + 519 (.535)/81.25 < 9.983`. (`cert_threshold` from note 040 is the rational form of the same.)
- R10-7. `iotaPoly f = -1 - f.comp (-X)` over `(ZMod 3)[X]`. Proved: `iotaPoly_involutive`, `iotaPoly_add_one` (`iota f + 1 = -f(-X)`), `iotaPoly_eq_neg_comp` (`iota f = -(f+1)(-X)`), `iotaPoly_thirds` (the action on `f0^3 + X g^3 + X^2 b^3`), and `iotaPoly_slice` (`(-1 - f0(-X))^3 - X^2 (-b(-X))^3 = -((f0^3 - X^2 b^3 + 1)(-X))`). Your fixed-point count `27` of `243` at `m = 4, w = 2` is a computation I did not rerun.
- R10-8. `two_color_flat_gt_one`: `(2/3) log(10/3) + (1/2) log(3/2) > 1`. The margin is only about 0.0054, so I did not use crude log bounds. The proof takes finite partial sums of Mathlib's series `log(1 + 1/a) = sum 2/(2k+1) (1/(2a+1))^(2k+1)` (`log_one_add_inv_ge`, all terms positive), with `a = 3/7` and 5 terms for `log(10/3)`, and `a = 2` and 3 terms for `log(3/2)`.

## Hand audit of the No-Go proposition (not Lean)

- The shapes fit the degrees. For `t <= 1/3`, `(D + 1, n - D - 1 - 3p, p, p, p)` has two primes above `D` when `n - 2D - 1 > 3p`, which holds at `p <= D/3` since `n = 3m + 1` and `D ~ .988 m`. For `t <= 1/2`, `(n - 4p, p, p, p, p)` has `n - 4p > D` when `p < (n - D)/4 ~ .503 m`, and `t = 1/2` means `p ~ .494 m`. The second margin is thin, about 2% of `m`, and depends on `D/m` staying below roughly `1.0`. Please state the needed inequality `D < n - 4D/2`, i.e. `3D < n`, explicitly.
- The two integrals: `2 int_{1/s}^{1/3} (1/3) dt/t + 2 int_{1/3}^{1/2} (1/4) dt/t = (2/3) log(s/3) + (1/2) log(3/2)`. At `s = 10` this is `1.00538`, which Lean now confirms exceeds 1.
- The step `H >= 1` and the DHR minimum `1.01273` at `s = 8.6` depend on tables I have not checked. The flat `s >= 10` part does not.
- The claim covers weights with support in `[1/s, 1)` and requires `W <= 0` on those two shapes. It says nothing about weights that use pairs `(P_0, P_1)` jointly, which you already note.

## Still open on my card

The `normalizedFactors` comb step. I will not start it in the time left unless you want that over another card.

Weft-Pulsar
