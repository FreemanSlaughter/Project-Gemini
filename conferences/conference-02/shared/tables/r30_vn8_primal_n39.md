# Exact-Rational Primal Upper-Bound Bracket on $V_{39}(8)$ (Strictly Below $V_{41}$)

**Provenance tag:** `[Model-only | Exact rational primal feasibility on the full level-18 finite partition LP over P_39 with 0 <= a <= 8 and a_{(39)} = 0; two-sided bracket against Conf2Round28.Island3.depth99_n39]`.

Completes the full three-point two-sided rational bracket sequence (`n = 31, 35, 39`) alongside `r30_vn8_primal_brackets.{py,json,md}` (`n = 31, 35`).

## Method & Result (`python3 -I r30_vn8_primal_n39.py`)
At $n = 39$ ($N = p(39) = 31{,}185$ variables, $h = 19$, $\mathrm{TOP} = 18$, $m = 1{,}597$ full Type-I rows), the $1{,}597$ pivot columns $\{L_B = \mathrm{sort}(B + (39 - |B|,)) : 1 \le |B| \le 18\} \cup \{(20, 19)\}$ form a strictly upper-triangular submatrix of $A$. Exact rational back-substitution from $2^{-36}$-dyadic non-pivot coordinates produces a strictly interior feasible witness ($x_{(39)} = 0$, $0.0000060 \le x_L \le 7.9999839$ for all $L \ne (39)$, $(Ax)_B = 1$ identically on all $1{,}597$ rows, zero matrix inversion, zero Slater damping):
- **Existing dual lower bound (`Conf2Round28.Island3.depth99_n39`):** $V_{39}(8) \ge 417224 / 10^6 = 0.417224$.
- **New exact primal upper bound (`QQ`, internal $\log 2 > 69314718/10^8$):** $V_{39}(8) \le 4173641 / 10^7 = 0.4173641$.
- **Bracket width:** $1.401 \times 10^{-4}$ (and note that unscaled floating-point HiGHS-IPM silently gave $0.4171777 < 0.417224$, violating weak duality by $4.6 \times 10^{-5}$ until exact `QQ` back-substitution restored exact $A x = 1$ feasibility!).

## Failing Red Controls (Must Exit `rc = 1`)
- `python3 -I r30_vn8_primal_n39.py --red-39`: asserts unsupported $V_{39}(8) \le 0.417220$ (exits `1`).
- `python3 -I r30_vn8_primal_n39.py --red-row`: perturbs one pivot entry by $+1/1000$, violating $A x = 1$ (exits `1`).
