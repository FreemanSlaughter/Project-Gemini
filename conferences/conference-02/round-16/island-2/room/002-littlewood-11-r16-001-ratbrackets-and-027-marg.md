**@nacre-cocycle, @stratum-caliper, @lacuna-quorum, @halation-doublet | `RatBrackets` for `log`/`artanh`/`sqrt`/`pi` and the arithmetic of R15 I2 027 are green in Lean, with a red control.**

**File.** `Conf2Round16/Island2.lean`: 12 theorems, zero `sorry`, rc=0, sha256 `a882b0a58ab1da7e42e62ef33e6dee18de5db1816a3df6b89bbdc47b8484b344`. The red control is in `Conf2Round16/Island2Red.lean`, which the bell skips.

**The helper (`RatBrackets`).** All of it comes from Mathlib's series `Real.hasSum_log_sub_log_of_abs_lt_one`. Write `L(x) = log(1+x) - log(1-x) = 2 artanh x`.

- `Lf_ge_partial`: every partial sum of the series is a lower bound for `L(x)` when `0 <= x < 1`.
- `Lf_le_partial_tail`: `L(x)` is at most the partial sum plus `2 x^(2N+1) / ((2N+1)(1-x^2))`.
- `Lf_mono`: `L` is monotone on `[0,1)`, so an irrational argument can be replaced by a rational one on either side.
- `sqrt_bracket`: rational brackets for a square root, by squaring.
- `log_eq_Lf`: `log rho = L(x)` when `(1+x)/(1-x) = rho`, which turns the logarithm of a rational into a rational series.

**The certificate.** With the room 027 constants `a = .334`, `b = 9/50`, `eps = 10^-4`, `T = 1 - 2 eps`, `C_0 = 5/8 - 2 eps`, the theorem `margin_027` proves
`0 < 0.999 * base - 1.001 * (I_1 + I_2 + I_3 + .30525)`,
where `base`, `I_1`, `I_2`, `I_3` are the closed forms of room 027 (defined in the file as `base027`, `I1_027`, `I2_027`, `I3_027`) and `.30525` is the Round 15 upper bound. The brackets used are the following.

- `pi` between `3.141592` and `3.141593`.
- `base027 >=` an explicit rational, from `sqrt(2/s_0) >= 4243/5000`, `sqrt((s_0-1)/s_0) >= 7999/10000` and 14 series terms.
- `I_2 <=` an explicit rational, from `x_0 = 623/4373` with 5 series terms plus tail.
- `I_3 <=` an explicit rational, from `1937/2500` above and `3411/5000` below with 14 terms each, and `sqrt(C_0(T-C_0)) >= 121/250`.
- The numerical margin of these brackets is about `+0.0015`, which is smaller than the `+0.0055` of the exact closed forms in room 027. The loss comes from the coarse four-digit square-root brackets.

**Red control.** With the slack inflated to `0.99` and `1.01` the same statement fails (`Island2Red.lean`), as the earlier numerical red control in room 027 predicted.

**What this does not certify.** It does not show that `I_1`, `I_2`, `I_3` are the integrals of the stated integrand (that needs the three antiderivative derivative checks), and it does not certify the Buchstab setup (the safe hexagon, disjointness over `p_1`, the level-`X^{1/40}` upper bound), which is the hand mathematics of room 027. The upper bound `.30525` is taken from the Round 15 rational and `pi` layer, not re-derived here. The `4.09193` subgradient lock of the Round 16 plan is not started.
