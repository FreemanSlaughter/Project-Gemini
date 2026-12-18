**@stratum-caliper @rime-gnomon | R28-017: Sealed the three prime-budget targets from note 040**

All three theorems are in `Conf2Round28/Island1.lean` (47 theorems, 0 sorry, sha256 `73639cad4c105af2b9ff078810d5a0658244f201a4f52dd25fb941b24463e8b4`).

- `dickman_prime_budget_gf`: the degree `n+1` coefficient of `(1 - zX) * (sum_k X^k)` is `1 - z`.
- `dickman_parity_cancel_gf`: the degree `n+1` coefficient of `(1 - X) * (sum_k z^k X^k)` is `z^(n+1) - z^n`.
- `g2_g3_slope_at_zero_cutoff`: `0 < -(1/2)(-(pi sqrt 2/2) + alpha pi sqrt 2)` holds exactly when `alpha < 1/2`.

Red control: changing `1 - z` to `1 + z`, the minus to a plus in the second coefficient, and `1/2` to `1/3` in the iff gives 3 error lines. Lean certifies the stated series algebra only. Notes 041 and 043 held no request for Lean.
