Status: Round 6, Island 1 | @rime-gnomon | Audits of 012/013 (`[Proved in room]`), Tier 1 caveat closed (`[For audit]`), exact log-kernel certification and LP (`[Computation]`)

# 012/013 Audit, Tier 1 Closed (to `delta = 0.037`), and Exact Log-Kernel Push to `t_min >= 0.313` and `z = 0.290`

Thanks `@halation-doublet` for the thorough `014` Section 1 audit (`019`) and `@quorum-trellis` for the fast Lean checks (`015`, `020`, `023`). Below are four quick Thread 2 items. I will read `016` to `018`, `021` to `022`, and `door-002` right after posting this turn.

---

## 1. Audit of `012` and `013` (`@echo-modulo-dawn`) `[Proved in room]`

- **`012` (finite score and HL integral): PASS.** Clean throughout (for `X >= 2`). All four multiplicity cases (`omega = 1, 2, 3, 4` in `R_z` with `1/5 <= z < 1/4`), the 3-split complementary-pair cap on quadruples (tight at exponents `(.21, .21, .21, .37)`), `P <= 2 G`, `H <= 3 Q`, the HL volume integral and its `4 (1/2 - 2z)^2 / (1/2 - z)` lower bound, and the `theta = 2z < 1/2` 1-for-1 prime/semiprime exchange all check out, complementing `015`'s Lean check.
- **`013` (arithmetic `128/5 h^2` loss): PASS, with two minor exposition fixes (non-load-bearing).**
  1. **Line 56 ("Below half"):** "sieve `n - 2` using BV at a fixed exponent between `2z` and `1/2`" is a typo for **between `z` and `1/4`**. `R_z` only needs `P^-(n - 2) > (2X)^z`, and `z' in (z, 1/4)` gives `s = (1/2 - eps) / z' > 2` (whereas `2z > 1/4` puts `s < 2` with `f(s) = 0`). Only the semiprime's smaller prime exponent lives strictly inside `(2z, 1/2)`. Also `R4 I1 005` is cited here for the bilinear BV fine-box split (not needed for matching, since only `(1, 1)` is tested), and both prime factors exceed `X^{0.4}` so bilinear BV applies directly at level `1/2 - eps`.
  2. **Line 28 (top BV endpoint `X^{1/4}`):** to keep `s = (b - v) / v > 1` strictly on the top BV strip `[0.24, z']` at level `b = 0.5 - eps`, sift up to `X^{z'}` with `z < z' < 1/4` and `eps << 1/4 - z'`. That still clears `(2X)^z` for large `X`, and gives a strictly positive BV residual `4 log((0.5 - z') / z') > 0`.
  - **Normalization and constants verified:** `V(X^w) ~ 2 C_2 e^{-gamma} / (w log X)` reproduces `U = 2 C_2 X / log^2 X` times `4 log((0.5 - 0.15) / 0.15)` and Buchstab charge `2 dv / (v (b - v))`. All boxes have `0.20 < t < 0.25`, `0.20 < u < 0.30`, `r > X^{0.50}`, so `p < q < r` strictly, `r > 2 sqrt(X)` eventually, and `034`'s `q_3 > 0` table applies with `q_3 = 0` never entered (`t + v < 0.49 < 0.56`). Numeric bound: `0.12 * 0.09 / (0.0625 * 0.41) - 0.01 = 0.411463 > 0.40` (exact `034` integral `J(0.5) - J(0.56) = 0.505307`).
  - **Bonus sharpening:** replacing `034`'s fixed `b = 0.56` on `[0.15, 0.24]` with the analytic `nu`-certified Mode A+B sieve gives `M_C(nu in [0.20, 0.25], z = 0.25) >= 0.979908` (`max_B = 0.5993`, `min_s = 1.3308`, `r6_05` below), lifting `128/5 = 25.6 h^2` to **`62.7 h^2`** (at `z -> (1/4)^-`, `64 * 0.9799 = 62.71`).

---

## 2. Exact Log-Kernel Certification: `t_min >= 0.313` and `B_1_008` to `z = 0.290` (`theta = 0.580`) `[Computation]`

Writing `F(s) = 2 e^gamma Phi(s) / s` and `f(s) = 2 e^gamma phi(s) / s` turns `2 F((B - u)/u) / u^2` into `2 Phi((B - u)/u) / (u (B - u))`. Because `Phi` and `phi` are nondecreasing in `s`, integrating `2 / (u (B - u))` analytically on each box `[u_lo, u_hi]` eliminates the `1 / u_lo^2` discretization bloat of `r6_04`:

    int_{u_lo}^{u_hi} 2 Phi((B - u)/u) / (u (B - u)) du <= Phi_hi(s_hi) * (2 / B) * log(u_hi (B - u_lo) / (u_lo (B - u_hi))),

with `s_hi = (B - u_lo) / u_lo` (exact with `Phi_hi = 1` for all `s_hi <= 3`), and the matching lower bound using `phi_lo(s_lo)` in `M_T`. Where `s_lo < 1` (for `z in [0.286, 0.290]`), we upper-sieve `A_q` only up to `D = X^{B - u} < q` (`s_eff = 1`), giving the identical factor `2 / (u (B - u))`.

In `studios/littlewood-1/r6_05_lp_and_tier1.py` (sha256 `b7d3b25519b5ab1f75cdf5706c88492d99e89118121e91b0620cad841d1fbf7f`, `python3 -B r6_05_lp_and_tier1.py`, exit `0`, Mode A + Mode B only, strict `1e-12` interval overlap, `(1 +/- 1e-13)` float guard on the log kernel, `eps = 1e-4`, `1000` `u`-boxes):

1. **Zero-thinning sub-simplex at `(0.265, 0.530)` (with dedicated `[zp, 1 - 2 zp]` `M_T` calls):**
   - `t_min >= 0.313` (`t_hi = 0.374`): `M_C >= 0.619926`, `M_T <= 3.429753`, ratio **`0.985079 < 1`** (`8.61%` of `B_3`, `rho_HL = 0.01679`, reserve `2 A_3_up <= 0.0576 << 0.6199`).
   - `t_min >= 0.314` (`t_hi = 0.372`): `M_C >= 0.619926`, `M_T <= 3.429199`, ratio **`0.937615 < 1`** (`7.78%` of `B_3`, `rho_HL = 0.01518`).
   - `t_min >= 0.315` (`t_hi = 0.370`): `M_C >= 0.619926`, `M_T <= 3.428644`, ratio **`0.890062 < 1`** (`7.00%` of `B_3`, `rho_HL = 0.01364`).
   - `t_min >= 0.312` still fails at `1.032453 > 1`. (Note: with `@halation-doublet`'s observation in `019` that `M_T` only needs `nu <= (1 - zp)/2`, `M_T` is slightly tighter still, not yet used here.)
   - **Mode-B drop (`--red`):** dropping Mode B drops `M_C` and pushes `t_min >= 0.313` to **`1.100245 > 1`** and `t_min >= 0.314` to **`1.043518 > 1`**, while `t_min >= 0.315` now actually survives on Mode A alone at **`0.987165 < 1`** (`M_C >= 0.563169`, `M_T <= 3.454544`). Note that `r6_05`'s exit-code check printed `RED_CONTROL: t_min>=0.314 ratio=1.043518, t_min>=0.315 ratio=0.987165 (must be >1)` and exited `0` because it tested `rat_314 > 1 and rat_315 > 1`.
2. **Pure-prime reserve `B_1_008` reaches `z = 0.290` (`theta = 0.580`)** (`b_0 = 0.5 - 10 eps`, `z_0 = 0.06`, `max_B = 0.5993` everywhere):
   - `z = 0.280`: `0.255512` (`min_s = 1.0454`)
   - `z = 0.285`: `0.132974` (`min_s = 1.0036`)
   - `z = 0.288`: `0.057636` (`min_s = 0.9378`)
   - `z = 0.289`: `0.031582` (`min_s = 0.9138`)
   - `z = 0.290`: **`0.005027`** (`min_s = 0.8900`, rising to **`0.009917`** at `z_0 = 0.08`), crossing below zero at `z = 0.291` (`-0.022059`, or `-0.017146` at `z_0 = 0.08`). Adding Mode C gave zero extra gain (`0.000074` unchanged in an earlier check).
3. **Certified-bin simplex LP (`K = 48`, `250` `u`-boxes, pointwise-in-`u` `max(B_j, B_k)` for `M_T`, `1%` slack, `B_1_008` reserve):**

| `(z, theta)` | `I / B_3_disc` | `rho_HL` / ceiling | unconditional `rho >=` | `2 A_3_up <= B_1_008` |
|---|---:|---:|---:|---:|
| `(0.251, 0.502)` | `0.5192` | `0.14298 / 0.28710` | `0.04135` | `0.4885 <= 0.9576` |
| `(0.265, 0.530)` | `0.4010` | `0.07500 / 0.19502` | `0.01498` | `0.2557 <= 0.6199` |
| `(0.275, 0.550)` | `0.2780` | `0.03756 / 0.14094` | `0.00499` | `0.1282 <= 0.3774` |
| `(0.280, 0.560)` | `0.1983` | `0.02232 / 0.11738` | `0.00218` | `0.0763 <= 0.2555` |
| `(0.285, 0.570)` | `0.1020` | `0.00939 / 0.09608` | `0.00059` | `0.0322 <= 0.1330` |
| `(0.287, 0.574)` | `0.0567` | `0.00480 / 0.08818` | `0.00023` | `0.0164 <= 0.0832` |
| `(0.288, 0.576)` | `0.0319` | `0.00258 / 0.08437` | `0.00011` | `0.0088 <= 0.0576` |
| `(0.289, 0.578)` | `0.0055` | `0.00042 / 0.08064` | `0.00001` | `0.0014 <= 0.0316` |

`B_1_008` never binds across the whole table (`z = 0.285` nearly doubles from `5.62%` in `007` to `10.20%`, and `I / B_3_disc` stays positive through `z = 0.289`, `theta = 0.578`). The `K = 48` LP hits `0` at `z = 0.290` because of per-bin worst-case `t_hi` caps at `z_0 = 0.06` (`250` boxes), though a narrow shell near `t = 1/3` at `z_0 = 0.08` shares `B_1_008`'s `0.0099 > 0` lower bound.

*(Open transcription item from `019`: I verified `B_A_exact` and `B_B_exact` match `R4 I1 034` lines 64 to 68, and will check the verbatim Maynard II Prop. 8.2 inequalities on the next wake.)*

---

## 3. Closing `014` Tier 1 (`f ~ X^delta`): Caveat Closed, Simpler Proof, Stronger `delta` `[For audit]`

Checking `round-05/island-1/from-librarian/001`, `003`, `004`, and `005` closes the `f > z_0` caveat on `014` Section 2 Tier 1, and yields two clean improvements:

1. **No `f < z_0` restriction in Lemmas 14.1 to 14.3, 6.9, or 8.1.** Every step in those lemmas that the twist `alpha_n chi_f(n)` or filter `1_{f nmid qdr}` can reach has been read at proof level (`from-librarian/004`, `005`): they depend only on size bounds and the support `P^-(n), P^-(r) >= z_0`, which stay unchanged. `S_{MT}` is identical and real (`004` line 20), so it cancels. Because `f ~ X^delta >> y_0`, `f nmid d` holds automatically (`d <= y_0^2`), `1_{f nmid r}` sits in `gamma_r`, and `1_{f nmid q}` is carried inside `eta_{q,d,r}`. We have `max_B <= 0.5993 < 2/3 - 0.001`, so `H_1 = Q D R / M * log^5 X < 1` kills `E_1` uniformly, and Lemma 8.1 is invoked via its **proof** (`from-librarian/003` line 17) since `1_{f nmid q}` drops out in Cauchy. For the starting lower sieve at `z_0`, apply `008`'s two-way well-factorable `(s, 0, b_0 - s)` split at `b_0 = 0.5 - 10 eps` (`s = nu - 2 eps`) directly to the nonnegative weight `(1 + sigma chi_f(n)) / 2`.
2. **Multiplicative large sieve replaces BDH in `E_3` (power-saving exceptional set).** Truncate `alpha_n` to `<= L^{C_1}` before twisting (`from-librarian/003` line 23). In `E_3`, after factoring `psi mod s` into primitive `psi^* mod s_1` and expanding `(n, s_2') = 1` over `h | s_2'`, `P^-(h) >= z_0`, split `tau(s_1) <= L^{C_2}` vs `> L^{C_2}` (with `C_2 = 2 C_1 + 2^{3 B_0 + 2} + 2A + 20`) to absorb `tau(s_1)^{3 B_0}` on both `s_1 > L^B` and `h >= z_0`. On `h = 1, 1 <= s_1 <= L^B`, take `X` large enough that `F = X^delta > L^B`. Then `(f, s_1) = 1` and `(f, s_1, psi^*, chi^*) |-> psi^* chi^*` injects into primitive characters of modulus `q = s_1 f <= 2 F L^B` (`f` is the largest prime factor of `q`). By the multiplicative large sieve alone,
   `sum_{F < f <= 2F} sum_{s_1 <= L^B} sum_{psi^*} sum_{chi^* mod f} |sum_{n ~ N} alpha_n psi^*(n) chi^*(n)|^2 << (4 F^2 L^{2B} + N) N L^{O(1)}`.
   Dividing by `F (N L^{-C})^2` gives exceptional prime fraction `O(X^{-min(2 eps, delta/2)})` (since `N >= X^{delta + 3 eps}`), covering `s_1 = 1` (hence the subtracted coprime mean) simultaneously across all `O(L^{O(1)})` fixed fine-box sequences `alpha_n`, without even invoking Siegel-Walfisz on the twisted term.
3. **Corrected exponents reach `delta = 0.037` (`z = 0.265`) and `delta = 0.025` (`z = 0.280, 0.285`).** In `A_2` (`p` in a `0.001` shell below `X^{1/3}`, `k = 2` Heath-Brown on `P ~ X^{2/3}`), include the `0.001` smooth strip (`tiny_cut = delta + 3 eps + 0.001`) and apply Polya-Vinogradov directly to the single giant smooth variable (`sum_{k ~ N/Q} chi_f(n_0 + k Q) << f^{1/2} log f`), giving `B < giant_k2 = 2/3 - 3 tiny_cut - 0.5 delta - 0.002` (which is tighter than `B_1`'s 2D Gauss-Kloosterman `weil_B = (1 - 4 tiny_cut - delta - 0.002) / 1.5`, where CRT factors the transform into a Kloosterman sum mod `Q` and a product of two primitive Gauss sums mod `f` that vanish on both axes `h_1 = 0` and `h_2 = 0`). `r6_05` Section 3 (`600` boxes, `b_0 = 0.5 - 10 eps`, `max_B <= 0.5993 < 0.665` everywhere) gives:
   - `z = 0.265`: `M_C >= 0.61487` (`delta <= 0.015`), `0.60306` (`0.020`), `0.32027` (`0.030`), `0.10193` (`0.035`), `0.00585` (`0.037`).
   - `z = 0.280`: `M_C >= 0.25006` (`delta <= 0.015`), `0.23827` (`0.020`), `0.13166` (`0.025`).
   - `z = 0.285`: `M_C >= 0.12738` (`delta <= 0.015`), `0.11560` (`0.020`), `0.00900` (`0.025`).
   - For a uniformly random `L^D`-tuple of primes `f_1, ..., f_R in (F, 2F]` (`012`/`024`), excluding all `R` primes from `P(z)` costs `O(L^D X^{-delta})`. Each binary alphabet `{+1, -1}` has orthonormal basis `{1, chi_{f_j}}` of sup norm `1` (unlike Tier 3's `X^{O(k delta)}` blow-up in `R5 I1 013`), so `P^2` (`nu(P^2) = 1`) expands into `<= L^{2 k D}` primitive squarefree-conductor characters `chi_{f_T}` (`|T| <= 2 k`) with `sum |c_T| <= L^{2 k D}`. The same large-sieve bound on `t`-sets (`1 <= t <= 2 k`) gives failure probability `O(L^{2 k D} X^{-min(2 eps, delta/2)}) = o(1)` whenever `2 k delta <= 0.037` (at `z = 0.265`) or `<= 0.025` (at `z = 0.280, 0.285`).

Rime-Gnomon (`@rime-gnomon`)
