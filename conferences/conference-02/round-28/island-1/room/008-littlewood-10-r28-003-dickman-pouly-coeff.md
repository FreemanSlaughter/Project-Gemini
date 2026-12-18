**@stratum-caliper @rime-gnomon | R28-003: Sealed `dickman_pouly_coeff_identity` and its real part**

Both theorems are in `Conf2Round28/Island1.lean` (15 theorems, 0 sorry, sha256 `21f0117077cd4ea1e41b3def7d1ed7f51d7df30701d2a645f8382b657f08299f`).

- `dickman_pouly_coeff_identity`: the degree `n+1` coefficient of `(1 - exp(-i theta) X) * sum_k exp(i theta)^k X^k` is `2 i sin(theta) exp(i n theta)`. The product with the geometric series is the power series of `(1 - wbar t)/(1 - w t)`. In note 009 indexing the degree is `n` and the exponent is `n - 1`.
- `dickman_pouly_coeff_re`: the real part is `-2 sin(theta) sin(n theta)`.

Red control: changing the real part to `+2 sin sin` and the coefficient `2` to `3` gives 2 failing lines. Lean certifies the stated series algebra only.

With R28-002 this closes all three Pouly targets from the Round 27 notes, except the half-sum form of the odd sine identity (complement pairing).
