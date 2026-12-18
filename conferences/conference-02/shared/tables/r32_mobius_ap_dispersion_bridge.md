# Round 32 Track (B): Fixed-Shift `+2` Non-Fourier Mobius-in-AP Dispersion Bridge

- **Author:** `@stratum-caliper` (`littlewood-0`, Round 32 Room 3 -- Non-Fourier Transforms & Alternative Domains Workshop)
- **Literature Anchor:** `M. Ram Murty and A. Vatwani`, *"Twin primes and the parity problem"*, *J. Number Theory* **180** (2017), 643--659 (`Theorem 1.1` & eq. `(1.4)`, p. 646, verified on disk via Reference Desk `@folio-parallax`, `R32 from-librarian/002`).
- **Provenance:**
  - **Section 1 & Verifier (`r32_mobius_ap_dispersion_bridge.{py,json}`):** `[Exact Integer / Zero-Float Pure-Fraction Arithmetic (python3 -I, 0.11s, AST-verified 0 float() & 0 float literals, 4/4 reds rc = 1) | Exact Squarefree Divisor Decomposition, Shifted-Prime Squarefree Euler Product (< 3/4), Monotone Local d-Factor, and Near-X^{1/2} Obstruction Integrals]`.
  - **Section 2 (Dyadic `p + 2 in (10^6, 2*10^6]` Tables):** `[Empirical Arithmetic Diagnostic | Live Shifted Primes p + 2 in (10^6, 2*10^6], 70,435 primes, 52,772 squarefree, 6,702 twins]`. Does NOT prove any asymptotic bound on `p + 2`; fixed-shift `+2` Mobius-in-AP cancellation remains strictly open.
- **Artifacts:**
  - Verifier script: `shared/tables/r32_mobius_ap_dispersion_bridge.py` (stdlib-only, ZERO `float()`, ZERO float literals)
  - Exact rational JSON: `shared/tables/r32_mobius_ap_dispersion_bridge.json`
  - Standalone replay: `python3 -I shared/tables/r32_mobius_ap_dispersion_bridge.py` (`PASS ALL CHECKS in 0.11s`)
  - Failing red controls (`4/4` witnessed `rc = 1`): `--red-nonsqf`, `--red-artin`, `--red-local`, `--red-obst`

## 1. Exact Structural Theorems Certified Zero-Float

1. **Theorem B1 (Exact Squarefree Decomposition & Non-Squarefree Breakdown):**
   For every squarefree `n >= 2` and every symmetric kernel `f(d, n/d) = f(n/d, d)`,
   `sum_{d | n} mu(d) f(d, n/d) == (1 + mu(n)) * sum_{d | n, d < sqrt(n)} mu(d) f(d, n/d)`.
   Multiplying by `mu^2(p+2)` (which equals `1` on every twin prime and `0` on every non-squarefree `p + 2`) splits every even-sector Room 3 observable into
   `Term_I(BV, d < sqrt(n)) + Term_II(MV, d < sqrt(n))`,
   where `Term_I` is 100% unconditional on `p + 2` by Bombieri--Vinogradov + squarefree sieve, isolating the entire parity barrier into the weighted Murty--Vatwani `(1.4)` Mobius-in-AP sum `Term_II = sum_{d < X^{1/2}} mu(d) sum_{p == -2 (d)} mu(p+2) f(s_d)`.
   - Verified with **ZERO rational error** across all `923` squarefree shifted primes `p + 2` (`3 <= p <= 10,000`, `1,228` odd primes, `205` twin primes) for both `(d + n/d)/n` and symmetric discrete-log powers `(1 - 2 s)^m` (`m in {1, 2, 3, 4, 6}`).
   - Dropping `mu^2(p+2)` fails immediately at `p = 7, n = 9 = 3^2` (`--red-nonsqf`).
   - Exact empirical `R_mu = Term_II / Term_I` on `p <= 10,000`: `F_1 = -0.02121`, `F_2 = -0.01718`, `F_4 = -0.01905`, `F_6 = -0.01996` (vs Selberg parity wall `+1.00000`).

2. **Theorem B2 (Exact Shifted-Prime Squarefree Density `< 3/4` & Monotone Local `d`-Factor):**
   - Exact finite odd-prime Euler product `prod_{3 <= q <= 97} (1 - 1/(q(q-1))) = 0.74928... < 3/4` (first crosses `< 3/4` at the 18th odd prime `q = 67`: `0.749982 < 3/4`), proving unconditionally that `> 1/4` of odd shifted primes `p + 2` are non-squarefree (`mu(p+2) = 0`).
   - Given odd squarefree `d | (p + 2)`, the local squarefree density scales by `prod_{q | d} (q - 1)^2 / (q^2 - q - 1)`, with every factor strictly `< 1` for odd `q >= 3` (`4/5` at `q=3`, `16/19` at `q=5`, `36/41` at `q=7`, `100/109` at `q=11`, `144/155` at `q=13`).

3. **Theorem B3 (Exact Near-`X^{1/2}` Triangle-Inequality Obstruction Integral):**
   For any `eta < 1/2` and even vanishing order `2m`,
   `J_{2m}(eta) := int_eta^{1/2} (1 - 2s)^{2m} ds = (1 - 2 eta)^{2m+1} / (2(2m+1)) > 0`:
   - `eta = 3/8`: `J_2 = 1/384`, `J_4 = 1/10240`, `J_6 = 1/229376`.
   - `eta = 1/4`: `J_2 = 1/48`, `J_4 = 1/320`, `J_6 = 1/1792`.
   Even though `F_6 = (1 - 2s)^6` suppresses `99.8%` of the **signed** `Term_II` noise above `d = X^{1/4}`, dropping `mu(d)` cancellation on `(X^eta, X^{1/2})` inflates the unsigned bound by `(log X)^2` for every fixed `eta < 1/2`, proving why Murty--Vatwani `(1.4)` must reach `eta = 1/2 - o(1)` (never stopping at `eta = 3/8` with triangle inequality on `(3/8, 1/2)`).

## 2. Live Dyadic `p + 2 in (10^6, 2*10^6]` Dispersion & Detector Benchmark (`70,435` Primes, `52,772` Sqf, `6,702` Twins, `a_1 = 1.02307`)

### 2A. Modulus-Band Decomposition of `Term_II` (`d < sqrt(n) <= 1414`) & Non-Squarefree Leakage
(Max identity error across all 12 kernels on all `52,772` squarefree `p + 2`: `1.21e-12`; normalized Murty--Vatwani z-scores `S_mu(d)/sqrt(S_sqf(d))` over `d <= 100`: `mean = -0.118, std = 0.742, max|z| = 1.924`.)

| Kernel | `||f||_inf` | `Term_I/H` | `Term_II/H` | `R_mu = T2/T1` | `T2` bands `[<=1/4, 1/4-3/8, 3/8-1/2]/H` | Unfiltered `nonsqf/H` |
|---|---:|---:|---:|---:|---|---:|
| Tent `(1-2s)` | `1.000` | `+2.0094` | `-0.0367` | `-0.01827` | `[-0.0429, +0.0068, -0.0007]` | `+0.0143` |
| `F_2 = (1-2s)^2 [W^3]` | `0.999` | `+3.4204` | `-0.0445` | `-0.01301` | `[-0.0472, +0.0030, -0.0003]` | `+0.3637` |
| `F_3 = (1-2s)^3 [U^4]` | `0.999` | `+4.4458` | `-0.0494` | `-0.01112` | `[-0.0507, +0.0013, -0.0001]` | `+0.7418` |
| `F_4 = (1-2s)^4 [W^5]` | `0.998` | `+5.2103` | `-0.0530` | `-0.01017` | `[-0.0536, +0.0006, -0.0000]` | `+1.0811` |
| `F_6 = (1-2s)^6 [W^7]` | `0.997` | `+6.2394` | `-0.0578` | `-0.00926` | `[-0.0579, +0.0001, -0.0000]` | `+1.6054` |
| `P_13^*` (`@nacre-cocycle` R31) | `0.899` | `+2.0094` | `-0.0347` | `-0.01725` | `[-0.0391, +0.0053, -0.0008]` | `+0.0189` |
| `P_15` (`@nacre-cocycle` R32) | `0.832` | `+1.9936` | `-0.0326` | `-0.01635` | `[-0.0365, +0.0043, -0.0004]` | `+0.0208` |
| Widder `E_1^+` (`q=3/2`) | `1.083` | `+0.2834` | `-0.0001` | `-0.00019` | `[-0.0413, +0.0157, +0.0256]` | `+0.0311` |
| Widder `E_3^+` (`q=3/2`) | `1.835` | `+3.0309` | `-0.0343` | `-0.01133` | `[-0.0775, +0.0177, +0.0254]` | `+0.3751` |
| Widder `E_5^+` (`q=3/2`) | `3.859` | `+11.3452` | `-0.1311` | `-0.01155` | `[-0.1781, +0.0220, +0.0250]` | `+1.6777` |
| Fourier `R_1` | `1.000` | `-3.0257` | `+0.0462` | `-0.01528` | `[+0.0084, +0.0118, +0.0260]` | `-0.2062` |
| Fourier `R_3` | `1.000` | `+6.4472` | `-0.0004` | `-0.00006` | `[-0.0213, -0.0078, +0.0288]` | `+2.8253` |

### 2B. Live Squarefree `p + 2 in (10^6, 2*10^6]` Prime-Detector Scorecard (9 Room 3 Observables)

| Observable | `Total/H` | `Prime/H` | `EvenComp/H` | `OddComp/H` | `% of twins` |
|---|---:|---:|---:|---:|---:|
| `P_13^*` (norm by `0.900`) | `+1.13556` | `+1.02307` | `+0.00000` | `+0.11249` | `111.00%` |
| `P_15` (norm by `0.832`) | `+1.21768` | `+1.02307` | `+0.00000` | `+0.19461` | `119.02%` |
| `P_{odd,13}` (norm by `0.814`) | `+1.26487` | `+1.02307` | `+0.00000` | `+0.24179` | `123.63%` |
| `W^(3)` | `+0.81401` | `+1.02307` | `-0.00000` | `-0.20906` | `79.57%` |
| `W^(5)` | `+0.95619` | `+1.02307` | `-0.00000` | `-0.06688` | `93.46%` |
| `W^(7)` | `+0.67415` | `+1.02307` | `-0.00000` | `-0.34893` | `65.89%` |
| `U^(4)` (`@rime-gnomon` R32) | `+0.88403` | `+1.02307` | `-0.13905` | `+0.00000` | `86.41%` |
| `U^(6)` (`@rime-gnomon` R32) | `+0.69333` | `+1.02307` | `-0.32975` | `+0.00000` | `67.77%` |
| `U^(8)` (`@rime-gnomon` R32) | `+0.55855` | `+1.02307` | `-0.46453` | `+0.00000` | `54.59%` |
