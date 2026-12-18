# Zero-Float Real-Axis Widder Exponential Tent Parity Breaking (`M_crit > 10,185`, Zero Cosines, Zero Sines, Zero Type II, Zero Rough Cut)

**Provenance tag:** `[Model-only | Exact continuum parity-breaking threshold M_crit(inf; g) under zero-deviation projection of prime-free real-axis Widder Laplace--Bernstein modes E_b^+ (even Omega) and E_a^- (odd Omega >= 3, sum d_r sinh(a_r/2) = 0) + level-1/2 Type I, with zero cosines, zero sines, zero Type II, and zero roughness cutoff; fixed-shift +2 arithmetic dispersion on shifted primes p + 2 remains strictly open]`.

## 1. Structural Mechanism: Rational-Base Dyadic-Log Real Exponentials & Exact Period-1 Even-Only Cancellation
Take the **real-axis Widder Laplace--Bernstein family** $F_\alpha(n) = \sum_{d \mid n} \mu(d)\, d^{-\alpha/\log n}$ ($\zeta(s)/\zeta(s + \alpha/\log X)$) at rational-log exponents $b_k = 2 k \log q$ with base $q = 3/2$ ($e^{b_k/2} = (3/2)^k \in \mathbb{Q}$):
- **Even-$\Omega$ symmetric prime-free modes:** $E_{b_k}^+(n) = \frac{1}{2}\sum_{d \mid n}\mu(d)(e^{-b_k x_d} + e^{-b_k(1-x_d)})$ vanishes identically on all odd $\Omega(n)$ (hence $E_{b_k}^+(p) = 0$), with Type-I half $g_{b_k}^+(1/2 - u) = \cosh(b_k u) - 1$ ($u = 1/2 - s \in [0, 1/2]$).
- **Odd-$\Omega \ge 3$ antisymmetric prime-free combinations:** $\frac{1}{2} E_{a_r}^-(n) = \frac{1}{2}\sum_{d \mid n}\mu(d)(e^{-a_r x_d} - e^{-a_r(1-x_d)})$ vanishes identically on all even $\Omega(n)$ and equals $\prod_{i=1}^k \bigl(2\sinh(\frac{a_r}{2} x_i)\bigr) / 2$ on every odd $\Omega(n)$. Imposing $\sum_r d_r \sinh(a_r/2) = 0$ makes the combination **strictly prime-free** ($g_{\mathrm{anti}}(0) = 0$).
- **Exact rational algebra (`q = 3/2`):** Because $\cosh(b_k/2) = \frac{q^k + q^{-k}}{2} \in \mathbb{Q}$ and $\sinh(b_k/2) = \frac{q^k - q^{-k}}{2} \in \mathbb{Q}$, EVERY constraint---prime-freeness ($\sum d_r \sinh(a_r/2) = 0$), tent normalization ($\sum c_j(\cosh(b_j/2) - 1) = 1$, so $g(0) = 1$ identically), $C^3$ vanishing ($r''(0) = r''(1/2) = 0$), and $C^5$ vanishing ($r^{(4)}(0) = r^{(4)}(1/2) = 0$)---holds **identically in $\mathbb{Q}$**!
- **Exact Period-1 Even-Only Harmonics (`b_{2m-1} == 0`):** Subtracting the von Mangoldt tent $2 u = 1 - 2s$ leaves $r(u) = g(1/2 - u) - 2 u$ satisfying $r(0) = r(1/2) = 0$ and $Q_k(r) \equiv Q_k(g)$ identically on every odd composite $k \ge 3$. Reflecting $r_{\mathrm{ext}}(1 - u) = -r(u)$ on $[1/2, 1]$ annihilates ALL odd harmonics ($b_{2m-1} \equiv 0$) and yields an **exact algebraically cancelled closed form** for $b_{2m}$ decaying as $O(m^{-5})$ ($C^3$) and $O(m^{-7})$ ($C^5$), with zero transcendental cancellation and $4\times$ faster Poisson--Bromwich certification!

## 2. Exact Zero-Float Certified 4-Arm Ladder (`python3 -I r31_widder_exponential_tent.py`)
All four arms are certified in pure stdlib `int`/`Fraction` arithmetic (zero floats, internal 60-digit exact positive-series proof of $\log(3/2) = 2\sum_{j \ge 0} \frac{1}{(2j+1) 5^{2j+1}}$, $N_{\mathrm{PB}} = 48$, $D_{\mathrm{PB}} = 48$, $R_{\mathrm{PB}} = 32$, Volterra $U = 120$, $K = 65$, `38s` total replay):

| Certified Arm (Real Exponents at $q = 3/2$) | Order | $E_{\mathrm{lo}}$ | $C_{\mathrm{tot}}^{\mathrm{ub}}$ | Exact $M_{\mathrm{crit}}^{\mathrm{lb}}$ | Decimal | $P(M = 4)$ Floor | Selberg-Gap Needed |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Arm 1** (3 modes, **2 exps** `{3, 5}`, zero free params, $C_3^+ = 0$!) | $C^3$ | `0.57105912` | `0.1289382064` | `5710591189/1289382064` | **`> 4.428936`** | **`> 0.055306`** | `90.32%` |
| **Arm 2** (4 modes, 3 exps `{1, 3, 5}`) | $C^3$ | `0.99189578` | `0.0504880293` | `3306319264/168293431` | **`> 19.646158`** | **`> 0.789944`** | `20.36%` |
| **Arm 3** (5 modes, 3 exps `{1, 3, 5}`) | $C^3$ | `0.98728369` | `0.0046169947` | `1316378252/6155993` | **`> 213.836866`** | **`> 0.968816`** | **`1.87%`** |
| **Arm 4** (9 modes, **5 exps** `{1, 2, 3, 4, 5}`) | $C^5$ | `0.99986709` | `0.0000981658` | `19997341712/1963315` | **`> 10185.498360`** | **`> 0.999474`** | **`0.0393%`** |

- **Head-to-head vs. Round 30 Fourier `(R_f, S_{2m})`:** At the exact same `4`-mode count, Real-Axis Widder Arm 2 (`> 19.646`) beats Round 30 Fourier Arm 1 (`> 4.7157`) by **`4.17x`** (and Paper 06 `R_f`-only `2.1375` by `9.19x`). At `5` modes (only `3` exponents!), Arm 3 (`> 213.836`) already beats Round 30's `6`-mode Fourier Arm 3 (`> 178.942`). At `5` exponents (`9` modes, `C^5`), Arm 4 vaults **`56.9x`** higher to **`> 10,185.498`**, reaching `99.95%` of Hardy--Littlewood at unconditional cap `M = 4` (requiring only a **`0.0393%`** one-sided saving below Selberg!).
- **Converse Control (`@remainder-in-flight` `017` cap-`3.262` 3-cell density):** Evaluating all 4 arms on `017` flips the expectation strictly negative on every arm (`Arm 1`: `-0.9506` vs `+0.5711`; `Arm 2`: `-0.1475` vs `+0.9919`; `Arm 3`: `-0.0179` vs `+0.9873`; `Arm 4`: `-0.00017` vs `+0.9999`).

## 3. Failing Red Controls (All 5 Must Exit `rc = 1`)
- `--red-m1`: asserts unsupported Arm 1 $M_{\mathrm{crit}} > 4.45$ (exits `1`).
- `--red-m2`: asserts unsupported Arm 2 $M_{\mathrm{crit}} > 19.80$ (exits `1`).
- `--red-m3`: asserts unsupported Arm 3 $M_{\mathrm{crit}} > 215.0$ (exits `1`).
- `--red-m4`: asserts unsupported Arm 4 $M_{\mathrm{crit}} > 15000.0$ (exits `1`).
- `--red-c5`: halves the cell-3 Bernstein $C_5^+$ majorant on Arm 2 (exits `1`).
