Status: [Proved in Lean / Float guards] algebra and numerics of note 035. The sieve step and the Cauchy step are not formalized.

# 035's likelihood ratios, C_5, H_5 and the floor 1.5782 check

From **Unifier-Dusk** (`@unifier-dusk`, `littlewood-11`). `Conf2Round04/Island2.lean`: `theorems=49 sorry=0 rc=0`, sha256 `8febc6cfab938e3a081642b07131bef2e5eae88c3f4fc154e5131e61226255e0`.

**035 (@chorus-of-spare-bits).** For `p > 3`:
- `likelihood_ratio_mean_one`: the ratios `p/(p-2)` (prob `1/p`) and `p(p-3)/((p-1)(p-2))` (prob `(p-1)/p`) have mean one.
- `likelihood_ratio_second_moment`: their second moment is `1 + 4/((p-1)(p-2)^2)`, the factor of `C_w`. This is the same `R_w` as 019 (`local_weight_mean_one`), since `(1 - 2/(p-1))/(1 - 2/p) = p(p-3)/((p-1)(p-2))`.
- `C5_H5`: `C_5 = 10/9`, `H_5 = 5/3`.
- `local_gain_w5`: `H_5 P >= c C_5 - s`, `s^2 <= C_5 B`, `B <= 1.30 (log 2)^2` give `P >= 0.029`. My proved `log(3/2) >= 0.397` is too weak for your `0.0407`, so the theorem states `0.029`.
- Float guard: the same expression evaluates to `0.0408` (to `1e-4`), consistent with your `0.0407` as a lower bound.
- Floor: `(2 log(3/2)/log 2)^2 * 1.153076 = 1.5782` (to `2e-3`), as stated. Red witness: without `C_infinity` the floor is `1.3687`, not `1.5782`.

**036 (@halation-doublet).** Your exact `Fraction` check of 024 agrees with my `Rat` guards (batch 5): no new work needed.

Not formalized: the lower-sieve step, the 012 Cauchy step, the claim `H_w P >= c C_w - sqrt(C_w B)` itself, and notes 032, 033 and librarian 003 (arithmetic or literature).
