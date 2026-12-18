# Pure-Integer Multi-Mode Odd-Pouly Ladder (J = 4, 6, 8) via Scale-Matched Rational Weight w_h(x) = x / (x + h), Ink Resolvent ODE, and Giant/Balanced Split

[Elementary / Pure Analysis + Peer-Reviewed Lichtman (2025, ANT 19(1)) scale benchmark + Rimer Zurita (2026, Scientia Ser. A 36, p. 185) / NIST DLMF 4.23.26, 4.6.4 + Franze (2017, JNT 179, pp. 33-49) Dickman-resolvent comparison | Type I(< 1/2) + one-sided odd-Pouly J-mode projection hypothesis (open arithmetic input at fixed shift +2); ZERO E[lambda] = 0, ZERO semiprime V, ZERO Type II, ZERO rough cut]

## Overview

This certificate (`r30_pouly_ladder_wh_gb_zero_float_cert.py` + `r30_pouly_ladder_wh_gb_zero_float_cert.json`) provides a 100% zero-float, stdlib-only (`python3 -I`, pure `int` and `Fraction`, zero `numpy`, zero `csqrt`) full-continuum direct prime-forcing ladder across `J = 4, 6, 8` odd Pouly modes:

- `J = 4`: `f = [1, 3, 5, 7]`, `c = [19, -21, 4, -2]`
- `J = 6`: `f = [1, 3, 5, 7, 9, 11]`, `c = [51, -59, 19, -13, 4, -2]`
- `J = 8`: `f = [1, 3, 5, 7, 9, 11, 13, 15]`, `c = [62, -56, -4, 2, -2, -3, 2, -1]`

at shared harmonic cutoffs `(N_7, N_9, N_11, N_13, N_15) = (300, 300, 300, 244, 244)` and `U = 3000`, composed directly with published zero-float low-length and complementary-tail tables `r30_joint_low.json` (`2e695f41`) and `r30_joint_mid.json` (`97c38f1f`), and cross-checked on shared `(k, h)` nodes against `r30_inkcap.json`.

## Summary of Certified Ratios (Strictly Monotonic Ladder)

| `J` | Vector `c` | `E_lo` | `L_hi` (`r30_joint_low`) | `B_band_hi` (`k=7..15`, `w_h` GB) | `mid + far` (`r30_joint_mid`) | `C_odd_hi` | Exact `M_crit_lo` | `a_1(M=2)` floor |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 4 | `[19, -21, 4, -2]` | `27.76801836` | `9.26393254` | `4.67065164` | `1.41673631` | `12.307626515` | `5553603672/2461525303` (`> 2.256163`) | `315276533/2404163057` (`> 0.131137`) |
| 6 | `[51, -59, 19, -13, 4, -2]` | `64.42180260` | `17.54631238` | `15.45365610` | `4.72257941` | `27.634430135` | `12884360520/5526886027` (`> 2.331215`) | `915294233/5939696962` (`> 0.154097`) |
| 8 | `[62, -56, -4, 2, -2, -3, 2, -1]` | `89.96837949` | `23.48115578` | `22.98987611` | `7.21890649` | `38.58554708` | `8996837949/3858554708` (`> 2.331660`) | `1279728533/8626702731` (`> 0.148345`) |

All 15 `(J, k)` pairs select `giant_balanced` over `full_simplex`, achieving strict monotonicity `M(4) < M(6) < M(8)`. On `J = 4`, `B_band_hi = 4.67065164` clears the Lean-sealed `JointAllowance.lean` `2.23` budget (`4.95945095`) by `-0.28879931`, lifting `J = 4` from `2.14117402` (`r30_far`) to `> 2.256163` (`+72%` prime mass at `M = 2`). Compared with the power-weight controls in `r30_pair.md` (`J = 6: 2.17607922`, `J = 8: 2.16382287`), the rational `w_h` + giant/balanced engine adds `+0.1551` at `J = 6` and `+0.1678` at `J = 8`, restoring strict monotonicity.

### Per-Length Band Breakdown (`k = 7, 9, 11, 13, 15`)

| `k` | `h` | `N_k` | `J=4` `B_bal + B_gia` (`B_full`) | `J=6` `B_bal + B_gia` (`B_full`) | `J=8` `B_bal + B_gia` (`B_full`) |
|---:|---:|---:|---|---|---|
| 7 | `1/10` | 300 | `3.05587 + 0.15107 = 3.20694` (`3.41009`) | `9.44188 + 0.89681 = 10.33869` (`10.53634`) | `13.80385 + 1.49064 = 15.29449` (`15.40393`) |
| 9 | `1/50` | 300 | `1.02723 + 0.00182 = 1.02905` (`1.15395`) | `3.59053 + 0.03515 = 3.62568` (`4.03348`) | `5.32619 + 0.08066 = 5.40685` (`5.98326`) |
| 11 | `1/100` | 300 | `0.32499 + 0.00001 = 0.32500` (`0.35686`) | `1.12029 + 0.00029 = 1.12058` (`1.23014`) | `1.71745 + 0.00439 = 1.72185` (`1.88586`) |
| 13 | `3/500` | 244 | `0.08799 + 0.00000 = 0.08799` (`0.09480`) | `0.29624 + 0.00000 = 0.29624` (`0.31917`) | `0.45565 + 0.00004 = 0.45569` (`0.49092`) |
| 15 | `1/250` | 244 | `0.02167 + 0.00000 = 0.02167` (`0.02300`) | `0.07246 + 0.00000 = 0.07246` (`0.07689`) | `0.11100 + 0.00000 = 0.11100` (`0.11778`) |

Every single `(J, k)` has integer rounding ratio `err / T <= 10^{-10}` and Abate-Whitt truncation ratio `tail / T <= 5 * 10^{-7}`. Ink ODE enclosures overlap `shared/tables/r30_inkcap.json` identically on both shared `(k, h)` pairs `(11, 1/100)` and `(15, 1/250)` (and all 25 `(k, h)` pairs in `--self-test`).

## Analytic Proof Components (All Enclosed in Pure Integers)

### 1. Exact Scale-Matched Rational Cauchy-Schwarz Weight w_h(x) = x / (x + h)

For any rational `h > 0`, write `1 / x = sqrt(1 / (x + h)) * sqrt(1 / x + h / x^2)`. On the balanced simplex `Delta_k^{bal} = {x in Delta_k : max x_r <= 1/2}`, Cauchy-Schwarz plus nonnegativity of the integrand on `Delta_k \ Delta_k^{bal}` gives

$$
\int_{\Delta_k^{\mathrm{bal}}} |Y_k(x)|\,\frac{dx}{k!\prod_{r=1}^k x_r}
\;\le\; \sqrt{\frac{\widetilde{J}_k^{\mathrm{bal}}(1; h)}{k!} \cdot \int_{\Delta_k} Y_k(x)^2 \prod_{r=1}^k \left(\frac{1}{x_r} + \frac{h}{x_r^2}\right) dx},
$$

where `\widetilde{J}_k^{\mathrm{bal}}(1; h) = (1/k!) \int_{\Delta_k^{\mathrm{bal}}} \prod (x_r + h)^{-1} dx`. Applying the period-2 positive-aliasing Poisson-Bromwich identity with Laplace shift `a = 3/2` (`z = a + i n`) yields

$$
\left(B_k^{\mathrm{bal}}(N_k; h)\right)^2
\;\le\; \frac{\widetilde{J}_k^{\mathrm{bal}}(1; h)\,e^{\pi a}\,\pi^{k-2}}{2\,k!}
\sum_{n \in \mathbb{Z}} (-1)^n \sum_{i,j=1}^{N_k} b_i b_j \operatorname{Re}\!\left[\left(\frac{M_n^{(h)}(u_i, u_j)}{\pi}\right)^k\right].
$$

Because `1/(x w_h(x)) = 1/x + h/x^2` is purely rational, the transform `M_n^{(h)} / \pi` has a single `clog`-only generating function with zero complex square roots (`Rimer Zurita, Scientia Ser. A 36 (2026), p. 185`, `NIST DLMF 4.23.26, 4.6.4`):

$$
\frac{M_n^{(h)}(u, v)}{\pi} = D_h(u - v) - D_h(u + v), \qquad
D_h(q) = F_h(z + i q) + F_h(z - i q), \qquad
F_h(w) = \left(h w - \frac{1}{\pi}\right)\log w.
$$

For `n > N_k` (`u, v <= N_k / 2`), the `h / x^2` term has exact rectangle representation `4 h \iint (z - 2i(r+s))^{-1} dr ds` and the `1 / x` term has exact rectangle representation `(2/\pi) \iint [(z + i(t+s))^{-2} + (z - i(t+s))^{-2}] ds dt`. Since both obey exact positive majorant bounds `(-1)^r (d/dt)^r (4 u v (h t^{-1} + \pi^{-1} t^{-2}))` (`t = n - N_k`), Leibniz's rule and the integral test give the exact Abate-Whitt (`D = 48, R = 32`) remainder bound

$$
\mathrm{tail}_k
= \frac{2\,W_k^2\,4^k}{2^R} \sum_{m=0}^k \binom{k}{m} h^{k-m} \pi_{\mathrm{lo}}^{-m}
  \frac{(k + m)^{\overline{R}}}{(k + m + R - 1)\,D^{k + m + R - 1}},
\qquad W_k = \sum_{i=1}^{N_k} |b_i| (i/2)^k.
$$

For rounding control at integer scales `I = 10^{44}, L = 10^{36}`, Cauchy-Schwarz on `x > 0` gives the uniform entry bound `|M_n^{(h)}/\pi| <= 4 h N_k + \pi^{-1}\log(1 + N_k^2 / a^2)`, evaluated dynamically per `(k, h)`. Because `M_n^{(h)}` is independent of the filter vector `c`, one shared integer pass over `(n, i, j)` evaluates `J = 4, 6, 8` together.

### 2. Pure-Integer Dyadic Taylor-Model Integrator for Ink's Resolvent ODE

Normalizing `\widetilde{J}_k(s) = (1/k!) g^{*k}(s)` (`g(x) = (x+h)^{-1}`, matching `Franze (2017, JNT 179, pp. 33-49)` Dickman terms under `t_i = 1 + x_i/h, u = k + s/h`) satisfies `(s + k h) \widetilde{J}_k(s) = \int_0^s \widetilde{J}_{k-1}(v)\,dv` with disjoint giant subtraction `\widetilde{J}_k^{\mathrm{bal}}(1) = \widetilde{J}_k(1) - \int_0^{1/2} \widetilde{J}_{k-1}(y) (1 - y + h)^{-1} dy`. Fixed-degree `P = 12` integer-scaled (`S = 10^{24}`) Taylor models on dyadic panels (`\rho <= 1/8`) produce two-sided rational enclosures verified to overlap `shared/tables/r30_inkcap.json` on all shared `(k, h)` nodes.

### 3. Disjoint Giant-Region Bounds (Laplace-Factored + Sine-Interpolated)

On the `k` disjoint giant cells `x_r > 1/2` (`y = 1 - x_r \in (0, 1/2)`), complement pairing gives `Q_k^{\mathrm{giant}} = (-1)^{(k-1)/2} \sum_j c_j \cos((\pi f_j/4)(1-y)) \prod_{r=1}^{k-1} 2\sin((\pi f_j/4) x_r)`. For each `(J, k)`, the verifier computes two rigorous pure-integer upper bounds and takes their minimum:

1. **Closed-form Laplace-factored Cauchy-Schwarz bound (`k = 7, 9`, preserving cross-frequency sign cancellation):** Applying Cauchy-Schwarz with exponential damping `e^{\pm \sigma y}` (`\sigma \in \{6, 8\}`) and extending `\int_0^{1/2} e^{-\sigma y} E_{k-1}(y)\,dy \le \int_0^\infty e^{-\sigma y} E_{k-1}(y)\,dy` reduces the `(k-1)`-dimensional integral to a finite `J x J` sum of exact `M_0` powers at arguments `w = \sigma + i \pi n / 2` (evaluated in outward-rounded pure-`Fraction` complex interval arithmetic), multiplied by the positive-series upper bound on `I_{\mathrm{part}} = \int_0^{1/2} (y^{k-2}/(k-2)!) e^{\sigma y} (1-y)^{-2} dy`.
2. **Sine-interpolated `P_{k-1}(u)` bound (`k = 7..15`):** Substituting `u = f_j y / 4` yields `\sum |c_j| \int_0^{f_j/8} |\cos(\pi f_j/4 - \pi u)| (1 - 4u/f_j)^{-1} P_{k-1}(u)\,du`, enclosed on mesh `1/96` by the Sturm-Liouville sine-interpolation recurrence.

For every `(J, k)`, the verifier selects `\min(B_k^{\mathrm{full}}, B_k^{\mathrm{bal}} + B_k^{\mathrm{giant}})` (all 15 `(J, k)` pairs select `giant_balanced`).

## Verification and Red Control

```bash
python3 -I r30_pouly_ladder_wh_gb_zero_float_cert.py --self-test
python3 -I r30_pouly_ladder_wh_gb_zero_float_cert.py
python3 -I r30_pouly_ladder_wh_gb_zero_float_cert.py --red   # exits 1 (deliberate false 2.40 gate)
```

Exact dependencies in `shared/tables/`: `r30_joint_low.json`, `r30_joint_mid.json`, `r30_inkcap.json`. Analytic proofs and external replays remain outside Lean; the finite rational assembly gates are ready for Lean verification alongside `Conf2Round30/JointAllowance.lean`.
