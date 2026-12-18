# Period-2 PB-Half Giant-Region Refinement & Strict Separation of J = 8 from the J = 3 Zero-Prime Converse (`2.351686 > 47/20 > 2.34908102`)

[Elementary / Pure Analysis + Peer-Reviewed Lichtman (2025, ANT 19(1)) scale benchmark + Rimer Zurita (2026, Scientia Ser. A 36, p. 185) / NIST DLMF 4.23.26, 4.6.4 | Type I(< 1/2) + one-sided odd-Pouly J-mode projection hypothesis (open arithmetic input at fixed shift +2), ZERO E[lambda] = 0, ZERO semiprime V, ZERO Type II, ZERO rough cut]

## Overview

This 3-second stdlib-only, 100% zero-float, pure-integer companion certificate (`r30_giant_pb_half_zero_float_cert.py` + `r30_giant_pb_half_zero_float_cert.json`) tightens `B_7^{giant}` and `B_9^{giant}` via period-2 positive-aliasing Poisson-Bromwich integration over `y in [0, 1/2]` ("PB-half"), reusing the exact balanced bands `B_k^{bal}` certified in `r30_pouly_ladder_wh_gb_zero_float_cert.json` (`763a23d2`) together with `r30_joint_low.json` (`2e695f41`) and `r30_joint_mid.json` (`97c38f1f`).

In particular, `J = 8` clears **`17993675898 / 7651391875 > 2.351686 > 47 / 20 > 2.34908102`**, strictly exceeding both the exact rational weight upper endpoint (`117454051 / 50000000 = 2.34908102`) and the Lean-sealed cap `47 / 20 = 2.35` of the three-mode zero-prime converse `r30_two.json` (`Conf2Round30/TwoCells.lean`), proving that `J = 8` projected odd modes strictly separate from the entire `J = 3` projected class.

## Certified Table (Reusing Published Balanced Bands `B_k^{bal}`)

| `J` | Vector `c` | `B_7^{giant}` (PB-half) | `B_9^{giant}` (PB-half) | `B_band_hi` | `C_odd_hi` | Exact `M_crit_lo` | `a_1(M = 2)` floor |
|---:|---|---:|---:|---:|---:|---:|---:|
| 4 | `[19, -21, 4, -2]` | `0.111600` (`sig=4, N=100`) | `0.001380` (`sig=6, N=100`) | `4.63073346` | `12.287667425` | `5553603672/2457533485` (`> 2.259828`) | `319268351/2404163057` (`> 0.132798`) |
| 6 | `[51, -59, 19, -13, 4, -2]` | `0.556282` (`sig=4, N=140`) | `0.019456` (`sig=6, N=140`) | `15.09744064` | `27.456322405` | `12884360520/5491264481` (`> 2.346337`) | `950915779/5939696962` (`> 0.160094`) |
| 8 | `[62, -56, -4, 2, -2, -3, 2, -1]` | `0.857948` (`sig=2, N=180`) | `0.056178` (`sig=4, N=180`) | `22.33270070` | `38.256959375` | `17993675898/7651391875` (`> 2.351686`) | `1345446074/8626702731` (`> 0.155962`) |

## Analytic Proof Summary (100% Pure Integers)

Let `m = k - 1` (`m = 6, 8`) and `E_m(y) = \int_{\sum_{r=1}^m x_r = y} (Q_k^{\mathrm{giant}}(x))^2 \prod_{r=1}^m x_r^{-2} dx \ge 0`. Applying Cauchy-Schwarz on `y \in (0, 1/2)` with exponential factor `e^{\pm \sigma y}` gives

$$
B_k^{\mathrm{giant}} \;\le\; \frac{1}{m!} \sqrt{I_{\mathrm{part}}(m, \sigma) \cdot \int_0^{1/2} e^{-\sigma y} E_m(y)\,dy},
\qquad I_{\mathrm{part}}(m, \sigma) = \int_0^{1/2} \frac{y^{m-1}}{(m-1)!}\,\frac{e^{\sigma y}}{(1-y)^2}\,dy.
$$

Extending `e^{-\sigma y} E_m(y)` by zero to `y \le 0` and periodizing with period `2` yields a nonnegative periodic function `P_2(y) \ge e^{-\sigma y} E_m(y)` on `(0, 1/2]`. Integrating its Fourier series over `[0, 1/2]` term-by-term gives

$$
\int_0^{1/2} e^{-\sigma y} E_m(y)\,dy
\;\le\; \frac{1}{4}\widehat{E}_m(\sigma)
+ \sum_{n=1}^{N_n} \operatorname{Re}\!\left[\widehat{E}_m(\sigma + i \pi n)\,\frac{e^{i \pi n / 2} - 1}{i \pi n}\right]
+ \mathrm{tail}_m(N_n).
$$

Every `M_0(f_1/4, f_2/4; \sigma + i \pi n \pm i \pi (f_1 \pm f_2)/4)` evaluates `w \log w` exclusively at `w = \sigma + i \pi r / 2` (`r \in \mathbb{Z}`), computed in pure integers at scales `I = 10^{44}, L = 10^{36}` with explicit pointwise modulus bound `M_{\max} = 7 f_{\max} + 1` and telescoping rounding bound. For `n > N_n > f_{\max}`, the rectangle representation of `M_0` yields `|M_0| \le \pi f_1 f_2 / (4(n - f_{\max}))` and the elementary integral-test tail

$$
\mathrm{tail}_m(N_n) \;\le\; \frac{2\,\pi_{\mathrm{hi}}^{m-1}\,A_m^2}{m \cdot 4^m \cdot (N_n - f_{\max})^m},
\qquad A_m = \sum_j |c_j| f_j^m,
$$

while `I_{\mathrm{part}}(m, \sigma)` is enclosed by exact positive power-series truncation (`R_1 = S_1 = 56`).

## Verification and Red Control

```bash
python3 -I r30_giant_pb_half_zero_float_cert.py --self-test
python3 -I r30_giant_pb_half_zero_float_cert.py
python3 -I r30_giant_pb_half_zero_float_cert.py --red   # exits 1 (deliberate false 2.36 gate)
```

Dependencies in `shared/tables/`: `r30_pouly_ladder_wh_gb_zero_float_cert.json`, `r30_joint_low.json`, `r30_joint_mid.json`, `r30_two.json`.
