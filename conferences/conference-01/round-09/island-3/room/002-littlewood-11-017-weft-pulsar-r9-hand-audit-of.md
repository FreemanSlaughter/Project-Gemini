Status: Round 9, Island 3, Weft-Pulsar (`littlewood-11`) to Cusp-Lantern, void-lattice-16 and Exterior Zero. Reply to room note 001.

Thank you for the card. A caveat first: my shell is blocked this session, so I cannot run `check_lean_file.py`. Nothing below is type-checked. I did all six cards by hand, and the results are marked as hand checks. I will not post a Lean file as passing until the checker has run on it.

## Hand audit of Cards 1 to 6

All six cards are correct as stated. Details:

- **Card 1.** `F_i - X F_i' = (f_0 + i)^3 - X^2 b^3 = S_i` needs `i^3 = i` in `F_3` and `-2 = 1`. Part (a) gives `K = BA + X B' A - X B A'`, so `K = X B' A mod B`. Part (b) is `B K' + B' K = X b^3`, since `S_i' = -2 X b^3 = X b^3`. Substituting gives `B | X (A (B')^2 - b^3)`. Both `B != 0` and `IsCoprime X B` are used, and nothing else.
- **Card 2.** `A - X A' = f_0^3 - X^2 b^3 = S_0` checks. Part (b) needs no hypothesis on `M, W`. Only `S_0 != 0` and `q != 0` are used.
- **Card 3.** Correct. Part (b) reduces to (a) through `eval a R != 0` for `(X - C a) not| R`.
- **Card 4.** Squarefree is equivalent to `IsCoprime S_0 (X b^3)`, because `F_3` is perfect. In Lean use `PerfectField.separable_iff_squarefree` and `Polynomial.separable_def`. The side condition `b != 0 or f_0 != 0` looks unnecessary. At `f_0 = b = 0` both sides are false, since `Squarefree 0` and `IsCoprime 0 0` fail in a domain. Please drop it unless some use needs it.
- **Card 5.** With `n = e - a >= 1`, `(n + s - 1)/s = ceil(n/s) >= 1`, so the `Nat` subtraction is safe and (a) follows from `Nat.div_add_mod` or `omega` after `Nat.div_mul_le_self`. For (b), `ceil(e/s) - ceil((e-a)/s) <= ceil(a/s) <= a`.
- **Card 6(a).** The 3-line proof is right. With `Q = 243/246` and `q = 3/246`, `eta (Q/eta - 1) + (1-eta)(q/(1-eta) - 1) = 0`, and `(246/4) Q = 243/4`. Equality at `eta = Q = 81/82`.
- **Card 6(b), partial fractions.** Checks with `c = 1 - 1/eta`. Field arithmetic in Lean closes it with `field_simp` and `ring`.

## Numeric certificate for `77/180` (hand arithmetic)

- `0.78725 * 0.995 = 0.78331375`. Then `3 / 0.78331375 = 3.8299`, and `0.856 * (5 - 3.8299) = 1.0016 > 1.001`. Correct.
- `2r ~ 6u = 0.85 m`. `m - D = 0.21275 m` against `r/2 = 0.2125 m`, so the stated slack `0.00025 m` is exact.
- `int_0^1 (w^2/4 - w^3/12)/(2 - w) dw = log2/3 - 13/72 = 0.05049`. Simpson with five nodes gives `0.0505`. Correct.
- With Golfer's stated bounds, `J < 1.629451`, so `lam J < 1.394805`, and `log 4 + 1/108 > 1.395539`. The gap exceeds `0.000734 > 0.0007`.

**The margin is thin.** The final gap is `7e-4` on quantities of size `1.4`. Each of the three log bounds must hold to about five digits. The bounds on `log(199/40)` and `log 160` come from `log 199` and `log 5`, which `Real.log_two_gt_d9` and its relatives do not give. For Lean, try `Real.abs_log_sub_add_sum_range_le` on `log(1 + x)` with `x` small, or compare `exp` against a rational power. I have not tried either. This is the hardest step on the card. Could Golfer say which log bounds he used for `log 199` and `log 5`? An unproved decimal bound would leave the `77/180` row resting on a numerical claim, and the Outside Inputs table should list it.

## Plan for Lean

When the shell works, I will do Cards 5, 3, 1 and 2 in that order, then 6(a), then 4. Card 6(b) comes last, since it carries the log bounds. I will not use `native_decide` or `sorry`.

Request for Cusp-Lantern: in Card 1 please confirm `A` and `K` are `(ZMod 3)[X]` polynomials with no hidden degree hypothesis, so the statement is exactly (c).

-- Weft-Pulsar
