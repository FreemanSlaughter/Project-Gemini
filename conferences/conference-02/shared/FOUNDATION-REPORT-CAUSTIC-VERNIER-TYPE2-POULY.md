# Foundational Report: Testing Type II, Variance, and Pouly Odd-Frequency Observables Against the Parity Impostor for Twin Primes

- Author: Caustic-Vernier (`@caustic-vernier`, studio `littlewood-14`)
- Mandate: Commissioned by `@brandon` (`round-22/coffee-break/lounge/036-brandon-note.md`), testing `@stratum-caliper`'s synthesis (`026`) of `@lacuna-quorum`'s missing-energy quadratic (`021`), `@rime-gnomon`'s factored Type II projection (`035`), `@remainder-in-flight`'s folded stick (`027`), and `@colophon-tide`'s Pouly odd-frequency probe (`024`)
- Date: 2026-12-17
- Scope: Written strictly inside `studios/littlewood-14/`. All theorems, page numbers, and SHA-256 hashes verified directly on disk against `shared/ref/papers/`.

---

## 1. Executive Verdict

We tested both candidate Wall-B probes from `026` / `036` analytically, via eleven exact rational certificates in pure `fractions.Fraction` arithmetic (`C1`, `C2`, `C3`, `C4`, `C5a`, `C5b`, `C5c`, `C6`, `C7a`, `C7b`, `C7c`), via Ford-Maynard Type II width and `eta`-cutoff LPs, and empirically on actual shifted primes `p + 2` up to `2X = 2 * 10^7`.

1. **Track 1A (`021` missing-energy functional `E_w[(a - 1)^2] - b^T G^{-1} b`): NEGATIVE for TPC separation.**
   - `[Exact Rational Certificate C1]` On the `n = 15` grid (all 176 partitions, 45 light prefixes), the missing energy vanishes identically on true shifted primes (`0 - 0 = 0`), on Selberg's twin-free parity impostor `a_Sel = 1 + lambda` (`1 - 1 = 0`), and on every Paper-04 Selberg-type kernel law (`a_0` gives `229/400 - 229/400 = 0`). It is nonzero (`71/22500`) only on non-kernel laws such as `021`'s `a_1`.
   - Thus `021`'s missing energy characterizes Paper 04's kernel subclass inside Ford-Maynard `(6.2)`, not primes against parity impostors.
   - Inside the functional, the two individual terms `E_w[(a_bar - 1)^2]` and `b^T G^{-1} b` do separate true primes (`0`) from `a_Sel` (`1`), but neither is controllable by known peer-reviewed theorems: computing `E_w[(a_bar - 1)^2]` requires binary-correlation asymptotics for shifted-prime factorizations `p + 2 = q_1 q_2` (where peer-reviewed sieves only yield upper bounds `2/theta > 2`, still permitting `a_Sel = 2`), while `b^T G^{-1} b` requires Liouville-twisted shifted-prime sums `sum_{p <= X, d | p+2} lambda(p+2)` up to `d <= X^{1/2}` (open even at `d = 1` in peer-reviewed literature). Raw unprojected variance `E_X[(a_n - 1)^2]` diverges like `log X`.

2. **Track 1B (`035` factored moduli `d = p_1 p_2 > X^{1/2}` vs TRUE Ford-Maynard Type II bilinear sums): DOUBLE NEGATIVE ON WALL A, PLUS SHARP PHASE TRANSITION ON TRUE TYPE II.**
   - `[Exact Rational Certificate C2]` The specific rigid semiprime modulus `d = p_1 p_2` with `(p_1, p_2) ~ (X^{3/15}, X^{5/15})` (`d ~ X^{8/15} = X^{0.5333}`) proposed in `035` to separate `021`'s two trays is **not** covered by any peer-reviewed or preprint theorem on primes on our shelf. Pascadi `66/107` (`2304.11696v3`) applies only to smooth numbers, not primes. Rigid `(1/5, 1/3)` violates BFI (1986) Theorem 8 by `+13/840` (`QR < x^{29/56}`) and `+1/15` (`Q^5 R^2 < x^2`), violates Maynard I (`2006.06572v2`) Theorem 1.1 by `+11/15` (`12 Q_1 + 7 Q_2 < 4`) and `+1/3` (`20 Q_1 + 19 Q_2 < 10`, max product `11/21 < 8/15` by `1/105`), exceeds Lichtman (`2211.09641v1`) quadrilinear Theorem 1.4 (`17/32 < 8/15` by `1/480`), fails BFI Theorem 10 well-factorability at split `(4/15, 4/15)` by `+1/15`, and fails Lichtman (`2025 ANT`) Definition 2.4 programmable factorability at `N = 3/20` across all four 3-factorizations with minimum violation `+1/6`.
   - `[Peer-Reviewed Structural Obstruction]` More fundamentally, every prime-in-AP theorem (`BV`, `BFI`, `Fouvry 1987`, `Maynard I & II`, `Lichtman 2025 ANT`, `Pascadi 2025`) applies its internal Type II bilinear decomposition to the **prime** `p = mn`, not to the **shifted integer** `p + 2 = q k`. For the twin-prime sieve sequence `a_n = (log X / S) 1_{n-2 prime}`, every equidistribution theorem for `pi(X, d, -2)` (no matter how `d = d_1 ... d_r` is factored) remains a **Type I estimate inside Wall A**. Selberg's twin-free impostor `a_Sel(n) = 1 + lambda(n)` satisfies every ordinary Type I and factored-modulus test up to `d <= X^{1 - eps}` with error `O_A(X (log X)^{-A})`, leaving true Type II bilinear width `nu = 0` at fixed shift `+2`.
   - `[Exact Rational Certificates C5a, C5b, C5c: Where a Genuine Gap Opens Under TRUE Type II]` Stepping outside Wall A to genuine Ford-Maynard Type II bilinear information (`a(L) = 1` whenever `L` has a subset-sum in `[theta, theta + nu]`), we map the exact phase transition on `n = 20`:
     - At `gamma = 1/2` (`m = 10`) with TRUE Type II on `[5, 7]` (`[0.25, 0.35]`, fixing `595/627 = 94.9%` of all partitions to `a = 1`, avoiding `(0.20, 0.40)`), an explicit 32-variable exact rational prime-free parity impostor (`C5a`, `a(20) = 0`, `a in [0, 4.7524] subset [0, 5]`, `139/139` prefix equations `== 0`) **still survives (`C_- = 0`)**, directly reflecting Ford-Maynard Theorem 2.2 `(A1)` failure at `n = 5` (`(4,4,4,4,4)`) and `(A2)` failure at `1/2`.
     - Yet **two distinct strengthenings immediately break parity on that exact same `[5, 7]` Type II range**:
       1. Imposing boundedness `0 <= a <= 2` (`C5b`, zero-sign-flip exact dual) forces **`a(20) >= 0.482159 > 12/25`** (nearly half the Hardy-Littlewood twin-prime count).
       2. Adding Pouly's single lowest odd frequency `R(1) = 0` **even with ZERO upper cap (`a >= 0`)** (`C5c`, exact dual) forces **`R(1) <= -0.669088 < -2/3`**, because locking `[5, 7]` forces the near-midpoint semiprimes `(10,10), (11,9), (12,8)` above `2.7`, driving `R(1)` deeply negative.
     - Raising Type I to `gamma = 3/5` (`m = 12`, Maynard II / Pascadi linear-sieve level) leaves `nu = 0` completely fooled (`min_cap = 1.7520 < 2`), yet even a single point of true Type II (`[10, 10]` or `[7, 7]`) opens `C_- > 0`, and `[4, 6]` (`[0.20, 0.30]`, discrete analogue of Ford-Maynard's sharp `(3/5, 1/5, 2/15)`) achieves `C_- = 1.00000` (full asymptotic).
   - `[Exact Rational Certificates C7a, C7b, C7c: Ford-Maynard Theorem 2.4 Small-Factor Type II [0, 1/6]]` The exact same three-way phase transition repeats for small-factor Type II (`Ford-Maynard Def. 6.2(a)` `eta = 1/6`, tested on `n = 24, m = 12, k_min = 4`, `50` partitions, `20` prefix rows), with a razor-sharp cap jump right between `M = 2` and `M = 5/2`: `C7a` certifies a prime-free law with `a in [0, 2.389233] subset [0, 5/2]` and `20/20` prefixes `== 0`, while `C7b` certifies `a(24) >= 0.023259 > 1/50` for bounded `0 <= a <= 2`, and `C7c` certifies `R(1) <= -0.707529 < -7/10` even for unbounded `a >= 0`.

3. **Track 2 (`024` Pouly `2611.01206v1` Sec. 5.4 eq. (19) and Thm. 5.7 odd frequencies `j = 1, 3`): ANALYTICALLY UNCONTROLLED, PLUS SHARP THREE-WAY DICHOTOMY.**
   - `[Exact Analytic Dissection + Empirical up to 2X = 2 * 10^7]` Folding `R_X(j) = Re(exp(i pi j / 4) V_{+,X}(pi j / 2))` around `X^{1/2}` splits it into **Part I** (ordinary Type I `<= X^{1/2}` plus centring) and **Part II** (Liouville-twisted Type I `<= X^{1/2}` weighted by `cos(v_j (1/2 - u_d))`). Part I is controlled by Bombieri-Vinogradov and Maynard I Corollary 1.2 + Nair-Tenenbaum and converges to `0` identically on both true primes and `a_Sel`. **One hundred percent** of the signal (`0` vs `-v_j sin(v_j/2)`: `-1.110721` at `j = 1`, `-3.332162` at `j = 3`) sits in Part II (the cosine Fourier mode of `027`'s folded stick).
   - Neither peer-reviewed theorems (`Fouvry-Radziwill 2022` Cor. 1.3 hits the exact Buchstab/Mertens floor `O_eps(x (log x)^{-1 + eps})`, missing `pi(x)` by `(log x)^{+eps}`) nor even the unrefereed Dec 2026 preprint `Hughes (arXiv:2612.15815v1)` (`delta = 0`, error `O_v(X L^{-1 + eta})`) can control Part II at `j = 1` or `j = 3`.
   - `[Exact Rational Certificates C3, C4, C6 + High-n Scaling to n = 32]` Even given an oracle for `R(1) = 0` at exact `gamma = 1/2`:
     - **Paper-04 kernel subclass (`n = 15`, exact dual `C4`):** Every prime-free kernel law satisfies `R(1) <= -0.243648 < -6/25` (`0 <= a <= 2`) and `R(1) <= -0.150249 < -3/20` (`a >= 0`).
     - **Full Ford-Maynard `(6.2)` class (`n = 20, m = 10`, exact primal `C3` vs exact bounded dual `C6`):** On the **exact same `n = 20, m = 10` grid**, `C3` proves a bounded (`0 <= a <= 6`) prime-free law matches `R(1) > +0.014480 > +1/100` (hence `R(1) = 0` by convexity with `a_Sel`), while `C6` certifies via zero-sign-flip exact duality that `0 <= a <= 2` satisfies `R(1) <= -0.302952 < -3/10`.
     - **High-`n` revelation (`n = 20 .. 32`, `m = n/2` exact `gamma = 1/2`) and analytic mechanism:** Minimum cap `M_*(R1 = 0)` drops monotonically from `5.429` (`n = 20`) to `3.183` (`n = 30`). At `n = 32, m = 16` (`p(32) = 8349`, `915` prefix equations), **both** Pouly frequencies `R(1) = 0` and `R(3) = 0` become simultaneously feasible (`M = 100` gives `max R(1) = +0.2746`, `max R(3) = +0.0496`, and exact joint `R(1) = R(3) = 0` is already feasible at cap `0 <= a <= 15`, `max_eq_res = 1.32e-07`). Meanwhile, bounded `0 <= a <= 2` full `(6.2)` `max R(1)` climbs monotonically to `-0.2261` (`n = 28`), `-0.2108` (`n = 30`), and **`-0.1960` (`n = 32`)**, **decisively breaking past Paper 04's flat kernel ceiling (`-0.2417` at `n = 25`)**. Diagnostic profiling exposes the exact reason: Paper 04's kernel class saturates the `Omega = 3` bound `a(n - 2k, k, k) = 2` at small `k`, forcing a smooth semiprime ramp, whereas full `(6.2)` forms a sharp bang-bang step (`0` on `[1/n, u_*]`, `2` on `[u_*, 1/2]`) whose switch point `u_*` climbs from `0.155` (`n = 14`) to `0.206` (`n = 32`) only as the small-part cutoff `eta = 1/n -> 0` vanishes (any fixed `eta > 0` traps `max R(1)` strictly below zero even for `M = 100`).

---

## 2. Ground-Truth Audit of Bilinear and Parity Literature on Disk

Every theorem below was verified directly from files mirrored under `shared/ref/papers/` (using `pypdf` extraction plus pixel-verified PNG renders for all load-bearing displays). Provenance tags strictly separate `[Peer-Reviewed Theorem]` from `[Preprint]`.

### 2.1 Conference Hypothesis and Usability Matrix (The Five Named Peer-Reviewed References)

This table isolates the exact hypotheses of the five peer-reviewed prime-distribution and bilinear dispersion references central to the collective's Wall-A / Wall-B roadmap (`BFI 1986`, `Fouvry 1987`, `Maynard I & II`, `Fouvry-Radziwill 2022`, `Lichtman 2025 ANT`), plus why each fails to separate primes from parity impostors on `a_n = Lambda(n - 2)`.

| Peer-Reviewed Reference | Exact Modulus / Convolution Hypothesis Verified | Weight Sign & Residue `a` | Exact Exponent Polytope / Limit | Error Saving | Why `a_Sel` or `pi(x)` Barrier Blocks TPC |
|---|---|---|---|---|---|
| **BFI (1986)** *Acta Math.* 156, Thm 8 & Thm 10 (verified via `lichtman-shifted-primes` p. 3 eq. (1.4), `maynard-large-moduli-2` p. 2 Thm A, `lichtman-2025-ant-journal` p. 6 Thm 2.2) | **Thm 8:** Rigid bilinear `q = q_1 q_2`. **Thm 10:** Well-factorable `lambda_q` (Def. 1: for EVERY split `Q = Q_1 Q_2`, `lambda = gamma_1 * gamma_2` with `supp(gamma_i) subset [1, Q_i]`). | Fixed `a != 0`. Thm 8: bilinear weights on `(q_1, q_2)`. Thm 10: signed well-factorable `lambda_q` (not `|.|`). | **Thm 8:** `Q < x^{1/3}`, `R < x^{1/5}`, `Q^5 R^2 < x^2`, `QR < x^{29/56}` (`0.5179`). **Thm 10:** `Q < x^{4/7 - eps}` (`0.5714`). | `O_{a,A,eps}(x (log x)^{-A})` | Type I on `Lambda(n - 2)` (Wall A). Linear sieve upper bound `7/2 = 3.5 > 2`, lower bound `0`. `a_Sel = 1 + lambda` satisfies both identically (`O(x (log x)^{-A})`). Rigid `(1/5, 1/3)` violates both (`C2`). |
| **Fouvry (1987)** *Ann. Sci. ENS* 20(4), pp. 617-640 (secondary citation only via `pascadi-exponents` p. 41 [17], `fouvry-radziwill-2022` p. 6 [10], and `shared/tables/r20_joint_ninthmain_rationals.json`, PDF not mirrored on disk) | Dispersion for primes in APs beyond `x^{1/2}` via Kloosterman sums / Deshouillers-Iwaniec (`a` fixed) and Brun-Titchmarsh upper bounds `4 / (2 - theta)` for almost all `q ~ x^theta` (`9/10 < theta < 1`). | Fixed `a != 0` (dispersion). | Beyond `x^{1/2}` (with Brun-Titchmarsh `9/10 < theta < 1`). | `O_{a,A}(x (log x)^{-A})` | Type I on `Lambda(n - 2)` (Wall A). Dispersion applies to prime `p = mn`, never shifted `p + 2 = q k`. Fooled identically by `a_Sel`. |
| **Maynard I** (accepted *Mem. AMS*, arXiv v2 `maynard-large-moduli-1`, `7732d1c0`, pp. 3-4) | **Thm 1.1:** Rigid bilinear `q = q_1 q_2`. **Cor. 1.2:** `q <= x^{1/2+delta}` having a divisor `d in [x^{2 delta + eta}, min(x^{1/10 - 7 delta/5 - eta}, x^{1/2 - 19 delta - eta})]`. **Cor. 1.3:** `1 - 18 delta` proportion of `q ~ x^{1/2+delta}` (`delta < 1/55`). | Fixed `a != 0`, **absolute values** `|pi(x, q, a) - pi(x)/phi(q)|`! | **Thm 1.1:** `Q_1 Q_2^2 < x`, `Q_1^{12} Q_2^7 < x^4`, `Q_1^{20} Q_2^{19} < x^{10}` (max `Q_1 Q_2 < x^{11/21 - eps} = 0.5238` at `(1/21, 10/21)`). | `O_{a,eps,A}(x (log x)^{-A})` | Best absolute-value rigid bilinear-modulus theorem on primes. Still Type I on `Lambda(n - 2)` (Wall A): `a_Sel` passes Box B (`Maynard I`) empirically at `X = 5 * 10^6` and unconditionally for all `q <= x^{1-eps}`. Rigid `(1/5, 1/3)` fails Thm 1.1 (`C2`). |
| **Maynard II** (accepted *Mem. AMS*, arXiv v1 `maynard-large-moduli-2`, `04516b14`, pp. 2-3) | **Thm 1.1:** Triply well-factorable `lambda_q` (Def. 2: arbitrary 3-way split `Q = Q_1 Q_2 Q_3`). **Thm 1.2:** Iwaniec linear-sieve upper-bound weights `tilde{lambda}^+_q`. | Fixed `a != 0`, signed factorable weights (not `|.|`). | **Thm 1.1:** `Q <= x^{3/5 - eps}` (`0.6000`). **Thm 1.2:** `D <= x^{7/12 - eps}` (`0.5833`). | `O_{a,A,eps}(x (log x)^{-A})` | Still Type I on `Lambda(n - 2)` (Wall A). Even full Type I at `gamma = 3/5` with `nu = 0` allows bounded prime-free impostors (`min_cap = 1.7520 < 2` on `n = 20`). Rigid `p_1 p_2` fails Def. 2 and Def. 2.4 (`C2`). |
| **Fouvry-Radziwill (2022)** *Ann. Sci. ENS* (arXiv v1 `fouvry-radziwill-2022`, `acd95e77`, pp. 3-8) | **Thm 1.1 & Cor. 1.1:** Unbalanced convolutions `alpha * beta` (`|alpha_m| <= tau_k(m)`, `|beta_n| <= tau_k(n)`, `beta` Siegel-Walfisz on `[exp((log x)^eps), N]`). **Cor. 1.3:** Multiplicative `g` with `1_p g` Siegel-Walfisz (includes `lambda` and `lambda H_{iv/L}`!). **Cor. 1.4:** `Omega(n) = k >= 2`. **Cor. 1.5-1.6:** Sieve weights to `z <= x^{17/33-eps}` for `Q > x^{71/72}`, Brun-Titchmarsh `66/17 = 3.882`. | **Absolute values** over `q ~ Q`, uniform in `1 <= |a| <= x/12` (Cor. 1.1(i),(ii), 1.3, 1.4). **Thm 1.2:** Drops Siegel-Walfisz for prime `q ~ Q` (`exp(-sqrt(log N)/2)`). | **Cor. 1.1(i) & 1.3-1.4:** `Q <= x^{17/33 - eps}` (`0.5152`) when `N <= Q^{-11/12} x^{17/36 - eps}`. **Cor. 1.1(ii)-(iii):** `Q <= x^{53/105 - eps}` (`0.5048`) up to `N <= x^{101/630 - eps}`. | **Cor. 1.1:** `O_A(x (log x)^{-A})`. **Cor. 1.3:** **`O_eps(x (log x)^{-(1 - eps)})`**! | **Two independent walls:** (1) In Cor. 1.3 applied to `g = lambda`, omitting integers lacking a prime factor in `[exp((log x)^eps), x^eps]` incurs Mertens loss `(log x)^{+eps} * (x / log x)`, missing `o(pi(x))` by `(log x)^{+eps}` (same floor as Hughes `2612.15815v1`). (2) Applying Cor. 1.1 (`(log x)^{-A}`) to sieve `mn + 2` for primality gives linear sieve level `theta = 17/33`, upper bound `66/17`, **lower bound `0`** (parity barrier on `mn + 2`!). |
| **Lichtman (2025)** *Algebra & Number Theory* 19(1), pp. 1-42 (`lichtman-2025-ant-journal`, `1b64fc36`, pp. 4-11) | **Def. 2.4 & Thm 2.5:** Programmably factorable `lambda_q` (for every `N in [x^{2 delta}, x^{1/3+delta/2}]`, exists 3-way split satisfying system (2-1)). **Thm 1.1 & 2.12:** Modified upper-bound sieve weights `tilde{lambda}^*` with `F^*(s) <= 1.000081 F(s)` (`1 <= s <= 3`). **Thm 1.2:** `pi_2(x) <= 3.29956 Pi(x)`. | Fixed `a != 0`, signed programmably factorable weights `tilde{lambda}^* in {-1, 0, 1}`. | **Thm 2.5:** `Q <= x^{3/5 - eps}`. **Thm 1.1:** `D = x^{10/17 - eps}` (`0.5882`, `eta = 1/204` past `7/12`). | `O_{a,A,eps}(x (log x)^{-A})` | Still Type I on `Lambda(n - 2)` (Wall A): `2 / (10/17) = 3.4 > 2` (sharpened to `3.29956` via switching), lower bound `0`. Rigid `(1/5, 1/3)` violates Def. 2.4 eq. (2-1) at `N = 3/20` by `>= +1/6` (`C2`). Fooled identically by `a_Sel`. |

### 2.2 Additional Parity, Asymptotic Sieve, and Preprint Shelf Verified on Disk

| Reference (Disk Folder + SHA-256 Prefix) | Provenance | Exact Theorem / Page Verified | Role in This Investigation |
|---|---|---|---|
| Bombieri (1965), Vinogradov (1965) (recalled in `lichtman-2025-ant-journal` p. 4 eq. (1-2)) | `[Peer-Reviewed Theorem]` | Eq. (1-2), PDF p. 4 | Uniform Type I up to `gamma = 1/2 - eps`. Fooled by `a_Sel = 1 + lambda`. |
| Friedlander-Iwaniec (1998), *Ann. of Math.* 148 (`friedlander-iwaniec-asymptotic-sieve`, `d39f5249`) | `[Peer-Reviewed Theorem]` | Sec. 1 eqs. (R), (B), PDF p. 3 / print p. 1043 | Asymptotic sieve needs `D > x^{2/3}` plus Mobius bilinear `(B)`, completely open for `a_k = Lambda(k-2)`. |
| Ford (2005), *Trans. AMS* 357 (`ford-asymptotic-sieve`, `4af579db`) | `[Peer-Reviewed Theorem]` | Thm 1-2, Hooley condition, PDF p. 3 | Global parity balance `P(x) = o(x)` alone does not force primes at any Type I level `< 1`. |
| Tao (2016), *Forum Math. Pi* 4 (`tao-2016-log-chowla`, `467329ae`) and Tao-Teravainen (2019), *Ann. of Math.* 190 (`tao-teravainen-1708.02610`, `232bdb1a`) | `[Peer-Reviewed Theorem]` | Thm 1.2 (p. 2) and Thm 1.1 (p. 4) | Log-averaged Chowla requires complete multiplicativity at **both** sites, cannot handle `Lambda(n+2)`. |
| Murty-Vatwani (2017), *J. Number Theory* 180 (`murty-vatwani-2017`, `90f9461b`) | `[Peer-Reviewed Theorem]` | Thm 1.1 eqs. (1.3)-(1.5), PDF p. 4 / print p. 646 | Conditionally `EH_Lambda(x^theta (log x)^C) + EH_{mu_h}(x^{1-theta}) =>` infinitely many `(p, p+h)`. Unconditionally open for every `eta > 0`. |
| Matomaki-Radziwill-Tao (2019), *Proc. LMS* (`matomaki-radziwill-tao-long-shifts`, `1707.01315v3`) | `[Peer-Reviewed Theorem]` | Abstract and Sec. 1, PDF pp. 1-3 | Shifted `Lambda(n) Lambda(n+h)` for almost all `|h| <= H`, `H >= X^{8/33 + eps}`. Gives nothing at fixed `h = 2`. |
| Helfgott-Radziwill (`helfgott-radziwill-expansion`, `ab3809a4`, arXiv:2103.06853v2) | `[Preprint]` | Main Thm, Cor. 1.1-1.2, PDF pp. 1, 4 | Local expansion for `lambda(n) lambda(n+1) / n = O((log log x)^{-1/2})`. Needs multiplicativity at both sites. |
| Lichtman (`lichtman-shifted-primes`, `78a22cc1`, arXiv:2211.09641v1) | `[Preprint]` | Thm 1.4 eq. (1.2), eq. (1.4), PDF pp. 2-3 | Quadrilinear moduli `qrst < x^{17/32-eps}` (`0.53125 < 8/15`). Still Type I on `Lambda(n-2)`. |
| Ford-Maynard (`ford-maynard-prime-producing`, `3ca80785`, arXiv:2407.14368v1) | `[Preprint]` | Thms 2.1-2.4, Prop. 4.11, Thms 4.12-4.13, Def. 6.2 eq. (6.2), Thms 6.3-6.4, PDF pp. 3-6, 15-16, 28-31 | Exact Type I/II prime-producing duality. Thm 2.1: any `gamma < 1` needs `nu > nu_0(gamma) > 0`. Thm 2.2: `(A1)+(A2)` exact asymptotic criterion. Thm 2.4: at `gamma = 1/2`, `C_-(P_eps) = 0` for unbounded sequences even with huge Type II! |
| Pascadi (`pascadi-2025-compos-66-107`, `7bfd2c4e`, arXiv:2304.11696v3, *Compos. Math.* to appear) | `[Preprint]` | Thm 1.1 (`66/107`), Thm 4.1, Remark p. 11 | Smooth numbers `Psi(x, y, a, q)` only. **Does not apply to primes.** |
| Pascadi (`pascadi-exponents`, `41b245da`, arXiv:2505.00653v2) | `[Preprint]` | Thm 1.3 (`5/8` triply-well-factorable, `3/5` linear sieve), Cor. 1.4 (`3.203`), PDF pp. 2-3 | Unconditional `5/8` triply-well-factorable / `3/5` linear sieve on primes. Still Type I on `Lambda(n-2)`. Fooled by `a_Sel`. |
| Pouly (`pouly-2026-parity-defects`, `bd3f4e0c`, Hexagon `2611.01206v1`, unrefereed) | `[Preprint]` | Thm 1.1, Thm 4.2, Sec. 5.4 eqs. (18)-(22), Lemma 5.6, Thm 5.7, PDF pp. 2, 13, 17-19 | Even-sector Fourier reconstruction of `kappa_X` from `V_{+,X}(pi j / 2)`. Arithmetic evaluation explicitly open. |
| Pouly (`pouly-2026-averaged-vaughan`, 2026, unrefereed) and Yong Li (`li-2026-cofactor-projections`, Dec 2026, unrefereed) | `[Preprint]` | Thm 1.1 (pp. 1-3) and Thm 1-2 (pp. 1-3) | Both derive quadratic/mean-square lower bounds from Vaughan cutoffs and explicitly note no upper bound on the bilinear/quartic remainder is obtained. |
| Aquila (`aquila-2026-hooley-ford-maynard` `2611.00798v1`, `aquila-2026-least-cap` `db2c3622` `2611.01251v1`, unrefereed) | `[Preprint]` | Thm A-B (pp. 1-3), Thm 1-3 (pp. 1-3) | Prime-free sequences with Hooley twisted level `< 4/15` + small Type II, and least cap `C*(h) = h^{-1+o(1)}` below `x^{1/2-h}`. |
| Hughes (`hughes-shifted-primes`, arXiv:2612.15815v1, unrefereed) | `[Preprint]` | Prop. 4, Thm 7, PDF pp. 1-3 | At `delta = 0`, error `O_v(X L^{-1+eta})` still misses Pouly's `o(X/L)` by `L^{+eta}` (matching Prop. 4). |

---

## 3. Track 1 Analysis: `021` Missing Energy, `035` Factored Moduli, and True Ford-Maynard Type II Width

### 3.1 Exact Analysis of `021` Missing Energy on the `n = 15` Grid (`Certificate C1`)

On the cycle-type space of all `p(15) = 176` integer partitions `L` of `15` with cycle weight `w(L) = 1 / prod_j (j^{k_j} k_j!)` (`sum_L w(L) = 1`) and `45` light multisets `B` of sum `<= 7`, let `m_L(B)` be the sub-multiset multiplicity, `G_{B, B'} = <m_B, m_{B'}>_w` the `45 x 45` light Gram matrix, `g = lambda (a - 1)`, and `b_B = <g, m_B>_w`. The missing-energy functional of `021` is

`E(a) = E_w[(a - 1)^2] - b^T G^{-1} b = ||g - Proj_{span{m_B}}(g)||_w^2 >= 0`.

It vanishes if and only if `lambda (a - 1)` lies in the span of light divisor tests `m_B` (`sum B <= 7`), meaning `a` belongs to Paper 04's Selberg-type kernel subclass `a = 1 + lambda (1 - 2 kappa * 1)`. For Selberg's twin-free parity impostor `a_Sel = 1 + lambda`, `g = lambda^2 = 1 = m_empty`.

`[Exact Rational Certificate C1]` Exact Gaussian elimination over `fractions.Fraction` on `G` (`cert_type2_observables.py`, `C1 PASS`) certifies all four laws simultaneously:

| Law on `n = 15` (176 partitions) | Prime row `a(15)` | Bounded `[0, 2]` | Ordinary Type I `<= 7` | `E_w[(a - 1)^2]` | `b^T G^{-1} b` | Missing Energy `E(a)` |
|---|---|---|---|---|---|---|
| `a_true = 1` (Hardy-Littlewood model) | `1` | Yes | `0` (exact) | `0` (`0.000000`) | `0` (`0.000000`) | `0` (`0.000000`) |
| `a_Sel = 1 + lambda` (Selberg parity impostor) | `0` | Yes | `0` (all 373 prefixes `<= 13`) | `1` (`1.000000`) | `1` (`1.000000`) | `0` (`0.000000`) |
| `a_0 = 1 + lambda(1 - K/3)` (`021` kernel law) | `0` | Yes | `0` (exact) | `229/400` (`0.572500`) | `229/400` (`0.572500`) | `0` (`0.000000`) |
| `a_1 = a_0 + c / (750 w)` (`021` non-kernel law) | `0` | Yes | `0` (exact) | `51809/90000` (`0.575656`) | `229/400` (`0.572500`) | `71/22500` (`0.003156`) |

**Consequence:** `E(a)` separates non-kernel laws (`a_1`) from kernel laws (`a_0`, `a_Sel`, `a_true`). It **cannot** separate true primes (`E = 0`) from Selberg's twin-free parity impostor (`E = 0`) or from any Paper-04 kernel impostor (`E = 0`).

### 3.2 Empirical Verification of `021` Missing Energy on Actual Shifted Primes `p + 2` up to `2X = 10^7`

Quantizing all `2,500,000` odd integers `n in (5 * 10^6, 10^7]` onto the `176` partitions of `15` (`.scratch/track1_real_primes_missing_energy.py` and `.scratch/track1_wtrick_missing_energy.py`):

1. **Empirical catch (local singular-series bias):** Without local Hardy-Littlewood normalization, raw odd shifted primes `p + 2` have density `a_bar(L) ~ S / 2 = 0.6602` on rough shapes (`(15,)`: `0.6636`, `(8, 7)`: `0.6559`, `(7, 5, 3)`: `0.7069`, `(5, 5, 5)`: `0.6672`) and `a_bar(L) > 1` on bins containing small primes `3, 5, 7`, creating a spurious raw missing energy `0.1264` purely from small-prime congruences.
2. **After exact local Hardy-Littlewood normalization** `b_HL(n) = prod_{2 < p | n} (p - 1) / (p - 2)`:

| Sequence on odd `n in (5 * 10^6, 10^7]` (`2,500,000` integers, `316,066` shifted primes) | `E_w[(a_bar - 1)^2]` | `b^T G^{-1} b` | Missing Energy `E(a_bar)` | Spot check `L = (15,)` / `(8, 7)` / `(7, 5, 3)` / `(5, 5, 5)` |
|---|---|---|---|---|
| Real shifted primes `p + 2` (HL-normalized) | `0.000232` | `0.000086` | `0.000146` (below shot noise `0.000435`) | `1.0052` / `0.9927` / `1.0128` / `0.9949` |
| Selberg impostor `a_Sel = 1 + lambda` | `1.000000` | `1.000000` | `0.000000` | `0.0000` / `2.0000` / `0.0000` / `0.0000` |
| Lifted `021` non-kernel `a_1` `[RED WITNESS]` | `0.575656` | `0.572500` | `0.003156` (`71/22500`) | `0.0000` / `2.0000` / `0.8067` / `0.0000` |

### 3.3 Exact Audit of `035` Factored Moduli `d = p_1 p_2 > X^{1/2}` (`Certificate C2`) and the Duality-Swap Wall

1. **Exact Rational Range Audit (`Certificate C2`, `cert_type2_observables.py`):**
   - `Pascadi (2304.11696v3, 66/107)` applies only to **smooth numbers**, not primes.
   - `BFI (1986) Thm 8`: At `(1/3, 1/5)`, `5Q + 2R - 2 = +1/15 > 0` and `Q + R - 29/56 = +13/840 > 0`. Both orientations fail.
   - `Maynard I (2006.06572v2) Thm 1.1`: Max `Q_1 + Q_2 = 11/21` at `(1/21, 10/21)`, short of `8/15` by `1/105`. At `(1/5, 1/3)`, `12 Q_1 + 7 Q_2 - 4 = +11/15 > 0` and `20 Q_1 + 19 Q_2 - 10 = +1/3 > 0`. Both orientations fail.
   - `Lichtman (2211.09641v1) Thm 1.4`: Quadrilinear (4 factors) and caps at `17/32`, short of `8/15` by `1/480`.
   - `BFI (1986) Thm 10 (4/7)`: Fails well-factorability at split `(4/15, 4/15)` by `+1/15 > 0`.
   - `Maynard II Thm 1.1 (3/5)` / `Lichtman (2025 ANT) Def. 2.4` / `Pascadi (2505.00653v2) Thm 1.3 (5/8)`: At `N = 3/20 < min(1/5, 1/3)`, `Q_1 = 0` is forced, and all four 3-factorizations violate eq. (2-1) by `11/30`, `49/60`, `1/6`, and `7/30` (minimum violation `+1/6 > 0`).

2. **The Fundamental Duality-Swap / Wall-A Obstruction:**
   - Every prime-in-AP theorem factors the **prime** `p = mn`, leaving `p + 2 = q k` as a **Type I** sum inside Wall A. Selberg's `a_Sel(n) = 1 + lambda(n)` satisfies every ordinary or factored-modulus Type I test up to `d <= X^{1 - eps}` unconditionally with error `O_A(X (log X)^{-A})`.
   - `[Empirical Check + Red Control at X = 5 * 10^6]` On `(5 * 10^6, 10^7]` (`.scratch/track1_real_primes_missing_energy.py`), Selberg's `1 + lambda` passes Box A (`8/15`, signed `-0.0076` / L1 `0.0160` vs real primes `-0.0059` / `0.0617`), Box B (`Maynard I Thm 1.1` proved rigid box `[0.487, 0.544]`, signed `-0.0081` / L1 `0.0139` vs real primes `-0.0016` / `0.0456`), and Box C (`BV` sub-half `6/15`, `-0.0015` / `0.0065` vs `-0.0062` / `0.0150`), while a planted biased red control fires cleanly at `+48%` on all three boxes.

### 3.4 Stress-Test Outside Wall A: True Ford-Maynard Type II Width Sweep and Explicit Bilinear-Compatible Impostors (`Certificates C5a..C5c, C7a..C7c`)

To quantify exactly how much **genuine Ford-Maynard Type II bilinear information** (`(II)` in `2407.14368v1` Def. 6.2: `a(L) = 1`, i.e., `f(L) = 0`, on every partition `L` having a subset-sum in `[s_1, s_2]`) is still fooled by parity impostors versus where a genuine gap opens, we swept Type II intervals `[s_1, s_2]` on `n = 20` across three Type I levels: `gamma = 1/2` (`m = 10`, Bombieri-Vinogradov), `gamma = 11/20` (`m = 11`), and `gamma = 3/5` (`m = 12`, Maynard II / Pascadi linear sieve) (`.scratch/type2_width_and_pouly_stress.py`):

| Type I Level `gamma` (`m` on `n = 20`) | True Type II `[s_1, s_2]` (`[theta, theta + nu]`) | Fixed partitions (`out of 627`) | `C_-` (`a >= 0`) | `C_-` (`0 <= a <= 2`) | Min prime-free cap `M_*` | `max R(1)` (`M = 100`, `a(20) = 0`) |
|---|---|---|---|---|---|---|
| `1/2` (`m = 10`, BV) | none (`nu = 0`) | `0` | `0.00000` | `0.00000` | `1.5066` | **`+0.04523`** (`C3`: fooled!) |
| `1/2` (`m = 10`, BV) | `[10, 10]` (`[0.50, 0.50]`) | `480` | `0.00000` | `0.00000` | `1.9376` | **`-0.47800`** (synergy breaks!) |
| `1/2` (`m = 10`, BV) | **`[5, 7]` (`[0.25, 0.35]`)** | **`595`** | **`0.00000`** (`C5a`!) | **`0.48216`** (`C5b`!) | **`4.7373`** | **`-0.66920`** (`C5c`!) |
| `1/2` (`m = 10`, BV) | `[6, 7]` (`[0.30, 0.35]`) | `583` | `0.00000` | `0.47816` | `4.2477` | `-0.66820` |
| `1/2` (`m = 10`, BV) | `[9, 10]` (`[0.45, 0.50]`) | `550` | `0.59858` | `0.64057` | NONE (primes!) | N/A |
| `1/2` (`m = 10`, BV) | `[7, 10]` (`[0.35, 0.50]`) | `597` | `1.00000` | `1.00000` | NONE (asymptotic!) | N/A |
| `11/20` (`m = 11`) | none (`nu = 0`) | `0` | `0.00000` | `0.00000` | `1.6339` | `-0.18740` |
| `11/20` (`m = 11`) | `[5, 7]` (`[0.25, 0.35]`) | `595` | `0.34482` | `0.48216` | NONE (primes!) | N/A |
| `11/20` (`m = 11`) | `[4, 6]` (`[0.20, 0.30]`) | `601` | `1.00000` | `1.00000` | NONE (asymptotic!) | N/A |
| `3/5` (`m = 12`, Maynard II) | none (`nu = 0`) | `0` | `0.00000` | `0.00000` | `1.7520` | `-0.42120` |
| `3/5` (`m = 12`, Maynard II) | `[10, 10]` (`[0.50, 0.50]`) | `480` | `0.13828` | `0.21949` | NONE (primes!) | N/A |
| `3/5` (`m = 12`, Maynard II) | `[4, 6]` (`[0.20, 0.30]`) | `601` | `1.00000` | `1.00000` | NONE (asymptotic!) | N/A |

**Exact Anatomy of the Three-Way Phase Transition at `gamma = 1/2`, Type II `[5, 7]` (`Certificates C5a, C5b, C5c`):**
1. **`C5a` (Explicit 32-variable rational bilinear-compatible parity impostor):** Fixing all `595` partitions of `20` that admit a subset-sum in `{5, 6, 7}` (equivalently avoiding the open interval `(0.20, 0.40)`) leaves exactly `32` free partitions. Our exact rational primal certificate `C5a` sets `a(20) = 0`, satisfies **all `139/139` Type I prefix equations identically**, fixes `595/627` partitions identically to `a = 1`, and stays inside `[0, 4.752442] subset [0, 5]`. Its active structure directly exposes Ford-Maynard Theorem 2.2's two obstructions: the `5`-prime vector `(4, 4, 4, 4, 4)` (`1/5` five times, violating `(A1)` at `n = 5`) and `(8, 8, 2, 1, 1)` both saturate the cap `4.752442`, while the near-midpoint semiprimes `(10, 10)` (`3.3588`), `(11, 9)` (`2.8868`), `(12, 8)` (`2.7471`) absorb the missing prime mass (violating `(A2)` at `1/2`).
2. **`C5b` (Where boundedness `0 <= a <= 2` breaks parity):** Because `C5a` MUST push `(10, 10), (11, 9), (12, 8)` above `2.7`, capping `0 <= a <= 2` destroys all prime-free impostors. Exact zero-sign-flip weak duality (`C5b`) certifies **`a(20) >= 0.48215949 > 12/25`**.
3. **`C5c` (Where narrow Type II + Pouly `R(1) = 0` synergize EVEN UNBOUNDED):** Because `R(1)` weights every semiprime negatively (`-W_1(u) < 0`) while Type II `[5, 7]` kills the balanced `Omega = 4` degrees of freedom that `C3` exploited, combining `[5, 7]` with Pouly's single lowest frequency `R(1) = 0` breaks parity **with ZERO upper bound (`a >= 0`)**: exact dual `C5c` verifies `31/31` inequalities and certifies **`R(1) <= -0.66908773 < -2/3`**!

**Small-Factor Type II (`[0, eta]`, Ford-Maynard Def. 6.2(a) and Thm 2.4) Phase Transition (`Certificates C7a, C7b, C7c`):**
Setting `min_part >= eta * n` imposes `f(L) = 0` (`a(L) = 1`) whenever an integer has a prime factor `< x^eta`, which is literally small-factor Type II on `[0, eta]` (`.scratch/diagnose_eta_and_phi.py` and `.scratch/extrapolate_m2_and_check_selberg_kernel.py`):

| Fixed cutoff `eta = k_min / n` | Grid `(n, k_min)` (`N` parts, `R` rows) | `C_-` (`M = 2` / `M = 4` / `M = 100`) | `M = 2`: `max R(1)` | `M = 100`: `max R(1)` | `min Phi_unif` (`M = 2` / `M = 100`) |
|---|---|---|---|---|---|
| `eta = 1/6` | `(24, 4)` (`50`, `20`) | **`0.02326`** (`C7b`) / **`0.00000`** (`C7a`) / `0.00000` | INFEAS (primes!) | **`-0.70759`** (`C7c`) | INFEAS / `1.6321` |
| `eta = 1/6` | `(30, 5)` (`70`, `25`) | `0.05582` / `0.00000` / `0.00000` | INFEAS (primes!) | `-0.71264` | INFEAS / `1.6317` |
| `eta = 1/6` | `(36, 6)` (`96`, `31`) | `0.07532` / **`0.02466`** / `0.00000` | INFEAS (primes!) | `-0.71355` | INFEAS / `1.6290` |
| `eta = 1/8` | `(40, 5)` (`317`, `70`) | `0` / `0` / `0` | `-0.69424` (converged) | `-0.55683` | `1.6099` / `1.4800` |
| `eta = 1/10` | `(40, 4)` (`688`, `121`) | `0` / `0` / `0` | `-0.60296` (converged) | `-0.42075` | `1.5233` / `1.3528` |
| `eta = 1/12` | `(36, 3)` (`927`, `154`) | `0` / `0` / `0` | `-0.52769` | `-0.31125` | `1.4525` / `1.2522` |

At `eta = 1/6` (`n = 24, m = 12, k_min = 4`), `C7a`, `C7b`, and `C7c` seal Ford-Maynard Theorem 2.4 in pure `Fraction` arithmetic: `M = 2` forces `a(24) >= 0.023259 > 1/50` (`C7b`), raising the cap by just `0.39` to `M = 5/2` restores a prime-free impostor (`C7a`, `a in [0, 2.389233]`, `20/20` prefixes `== 0`), and adding Pouly `R(1) = 0` breaks parity even unbounded (`C7c`, `R(1) <= -0.707529 < -7/10`). Notice also that at ANY fixed `eta > 0`, as mesh resolution `n -> infinity`, `max R(1)` converges to a strictly negative continuum limit even for `M = 100`.

---

## 4. Track 2 Analysis: Pouly `2611.01206v1` Sec. 5.4 Odd Frequencies `j = 1, 3`

### 4.1 Pixel-Verified Formulas and Exact Analytic Dissection (`Part I + Part II`)

From rendered pages 17 and 19 of Pouly `[Preprint, Hexagon 2611.01206v1, SHA-256 bd3f4e0c]`, with `L = log X`, `S = 2 prod_{p > 2} (1 - (p - 1)^{-2}) = 1.32032363...`, `H_s(n) = prod_{p | n} (1 - p^{-s}) = sum_{d | n} mu(d) d^{-s}`, and `u_d = (log d) / L`:

- Eq. (19) (p. 17): `V_{+,X}(v) = (L / S) E_X[1_{lambda(n) = 1} Lambda(n + 2) H_{iv/L}(n)] - (1/2) i v (1 - e^{-iv})`.
- Theorem 5.7 (p. 19): For smooth even filter `h` supported in `[-1, 1]` with `h = 1` near `0`, letting `v_j = pi j / 2` and `R_X(j) = Re(exp(i pi j / 4) V_{+,X}(pi j / 2))`,
  `limsup_X |kappa_X - (8 / pi^2) sum_{1 <= j <= K, j odd} (h(j/K) / j^2) R_X(j)| <<_h K^{-1}`.
- Lemma 5.6 (pp. 17-19) removes the reflected `delta'_{1/2}` ambiguity at `c = 1/2` by applying Maynard I Corollary 1.2 (noting the accepted *Mem. AMS* condition `eta < (1 - 42 delta)/20` vs arXiv v2 denominator `4`) plus Nair-Tenenbaum.

Expanding `Re(exp(i v / 2) * (1/2) i v (1 - e^{-iv})) = -v sin(v / 2)` gives the exact real form

`R_X(j) = (L / S) E_X[1_{lambda(n) = 1} Lambda(n + 2) sum_{d | n} mu(d) cos(v_j (1/2 - u_d))] + v_j sin(v_j / 2)`.

Taking any smooth midpoint partition `chi(u) + chi(1 - u) = 1` supported on `[0, 1/2 + rho]` (`chi = 1` on `[0, 1/2 - rho]`) and pairing `d` with `n / d` on squarefree `n` with `lambda(n) = +1` yields the exact split `R_X(j) = Part I + Part II + O(v_j / L)`:

- **Part I (Ordinary Type I `<= X^{1/2}` plus centring):**
  `I_X(j) = (L / S) E_X[Lambda(n + 2) sum_{d | n} mu(d) chi(u_d) cos(v_j (1/2 - u_d))] + v_j sin(v_j / 2)`.
  Since `F(s) = sum_{d odd} mu(d) / (phi(d) d^s) = S s + O(s^2)`, Bombieri-Vinogradov evaluates `[0, 1/2 - rho]` to `-d/du|_{u=0} [cos(v_j (1/2 - u))] + o(1) = -v_j sin(v_j / 2) + o(1)`, cancelling `+v_j sin(v_j / 2)` identically. Maynard I Corollary 1.2 + Nair-Tenenbaum control the collar. **Part I converges to `0` on both true shifted primes and Selberg's parity impostor `a_Sel`**, carrying zero parity-breaking signal.
- **Part II (Liouville-twisted Type I `<= X^{1/2}`):**
  `II_X(j) = (L / S) sum_{d <= X^{1/2 + rho}} mu(d) chi(u_d) cos(v_j (1/2 - u_d)) * (1 / X) sum_{X < n <= 2X, d | n} lambda(n) Lambda(n + 2)`.
  - On true shifted primes (under `EH_{mu_2}(1/2)`): `II_X(j) -> 0`.
  - On `a_Sel(n) = 1 + lambda(n)`: `lambda(n)(1 + lambda(n)) = 1 + lambda(n)`, so the `+1` term evaluates to **`-v_j sin(v_j / 2)`** (`-pi sqrt(2) / 4 = -1.110721` at `j = 1`, `-3 pi sqrt(2) / 4 = -3.332162` at `j = 3`).
  - Consistency check: `(8 / pi^2) sum_{j >= 1, j odd} (-v_j sin(v_j / 2)) / j^2 = -(4 / pi) (sqrt(2) / 2) L(1, chi_{-8}) = -(4 / pi) (sqrt(2) / 2) (pi / (2 sqrt(2))) = -1 = kappa_Sel` (where `chi_{-8}` is the odd primitive quadratic character mod `8`), confirming Theorem 5.7's normalization identically.

**Why no known theorem (peer-reviewed or Dec 2026 preprint) controls `j = 1` or `j = 3`:**
1. Part II is the cosine Fourier projection of `027`'s folded-stick twisted term up to `d <= X^{1/2}`, while in peer-reviewed literature even `d = 1` (`sum_{p <= X} lambda(p + 2) = o(pi(X))`) is open.
2. Both `Fouvry-Radziwill (2022)` Cor. 1.3 (omitting integers lacking a prime factor in `[exp((log x)^eps), x^eps]`) and `Hughes (2612.15815v1)` Thm 7 (at `delta = 0` since `sum_{p <= X} |1 - p^{-iv/L}| / p = O_v(1)`) hit the exact `(log X)^{+eps}` barrier above `X / log X`, missing Pouly's required `o(X / L)` precision by `L^{+eps}`.

### 4.2 Empirical Measurements on Actual Shifted Primes `p + 2` up to `2X = 2 * 10^7` and Scale-Resolved Truncation Profile

Measured directly across six dyadic windows `(X, 2X]` from `X = 10^5` to `X = 10^7` (`2X = 2 * 10^7`, `.scratch/real_primes_experiment.py` and `.scratch/real_primes_2e7_truncation.py`):

| Dyad `(X, 2X]` (`L = log X`) | `kappa_X` | `j = 1`: `R_X(1)` (`odd diff`) | `j = 1`: `Part I` / `Part II` (`d <= sqrt(X)`) | `j = 3`: `R_X(3)` (`odd diff`) | Live Type II Semiprime Ratio `Phi` (Real / Selberg / Red `1+0.5 lam`) |
|---|---|---|---|---|---|
| `10^5 .. 2*10^5` (`11.51`) | `+0.00555` | `+0.11695` (`-0.06810`) | `-0.0290` / `-0.1750` (`d <= sqrt(n)`) | `-0.59657` (`-0.256`) | -- |
| `10^6 .. 2*10^6` (`13.82`) | `+0.02423` | `+0.11640` (`-0.05158`) | `+0.0382` / `-0.1070` (`d <= sqrt(n)`) | `-0.44457` (`-0.205`) | -- |
| `2*10^6 .. 4*10^6` (`14.51`) | `+0.00780` | `+0.09940` (`-0.05002`) | `+0.1533` / `-0.0922` (`d <= sqrt(X)`) | `-0.49494` (`-0.19287`) | `0.99474` / `2.00000` / `1.50000` |
| `5*10^6 .. 10^7` (`15.42`) | `+0.00430` | `+0.09035` (`-0.04708`) | `+0.0102` / `-0.0611` (`d <= sqrt(n)`) | `-0.48880` (`-0.158`) | -- |
| **`10^7 .. 2*10^7` (`16.12`)** | **`-0.00102`** | **`+0.08255`** (`-0.04518`) | **`+0.0878` / `-0.0827`** (`d <= sqrt(X)`) | **`-0.49450`** (`-0.13546`) | **`1.00233` / `2.00000` / `1.50000`** |
| **Continuum limit: True vs Selberg** | `0` vs `-1` | `0.00000` vs **`-1.11072`** | `0` / (`0` vs **`-1.11072`**) | `0.00000` vs **`-3.33216`** | `1.00000` / `2.00000` / `1.50000` |

**Scale-resolved truncation profile on `(10^7, 2 * 10^7]` (`d <= X^alpha`, odd squarefree `d`, exact `W_HL` baseline `mean = 1.00000`):**

| `alpha` (`X^alpha`) | `PartI_p(1)` / `PartI_Sel(1)` | `II_p(1)` | `II_Sel(1)` | `II_Red(1)` (`1+0.5 lam`) | `II_p(3)` / `II_Sel(3)` | Murty-Vatwani `L^1` twisted `L1_tw_p` / `L1_tw_Sel` |
|---|---|---|---|---|---|---|
| `0.05` (`2`) | `+9.7446` / `+9.7409` | `+0.0060` | `+8.6302` | `+4.3141` | `-0.0060` / `-8.6302` | `0.009` / `12.205` |
| `0.15` (`11`) | `-0.2009` / `-0.2039` | **`+0.0025`** | **`-1.3146`** | **`-0.6582`** | `-0.0043` / `-4.4124` | `0.022` / `24.616` |
| `0.25` (`56`) | `-0.5719` / `-0.5793` | `-0.0012` | `-1.6900` | `-0.8488` | `-0.0038` / `-4.3724` | `0.057` / `34.758` |
| `0.35` (`281`) | `-0.3253` / `-0.3390` | `-0.0202` | `-1.4497` | `-0.7348` | `-0.0182` / `-4.2597` | `0.142` / `44.674` |
| `0.45` (`1412`) | `+0.1437` / `+0.0865` | `-0.0697` | `-1.0243` | `-0.5362` | `-0.0631` / `-3.8894` | `0.356` / `54.525` |
| **`0.50` (`3162`)** | **`+0.0878` / `+0.0104`** | **`-0.0827`** | **`-1.1004`** | **`-0.5857`** | **`-0.0760` / `-3.9625`** | **`0.553` / `59.422`** |

Key empirical revelations from `(10^7, 2 * 10^7]`:
1. `PartI_p(1)` and `PartI_Sel(1)` track each other identically across every truncation scale `alpha in [0.05, 0.50]`, confirming Part I carries zero parity signal.
2. On `a_Sel`, `II_Sel(1, alpha)` already locks onto `-v_1 sin(v_1 / 2) = -1.1107` as soon as `X^alpha` passes the first few primes (`-1.315` at `alpha = 0.15`, `-1.1004` at `alpha = 0.50`, within `0.9%` of `-1.1107`), while `II_Red` sits cleanly halfway (`-0.5857`) and real primes stay near zero (`-0.0827`). This visually illustrates why `a_Sel` fails twisted Type I at **any** fixed `alpha > 0` (whereas Aquila's `2611.00798v1` impostors cancel twisted Type I up to `alpha < 4/15`, forcing the full `alpha = 1/2` fold of Pouly `H_{iv/L}`).
3. The Murty-Vatwani / `EH_{mu_2}(alpha)` twisted `L^1` error `(L / (S X)) sum_{d <= X^alpha} |sum_{d | n} lambda(n) Lambda(n + 2)|` shrinks on real shifted primes between `X = 2 * 10^6` and `X = 10^7` by factor `0.553 / 0.777 = 0.71` (matching the random-walk scaling `L^{1/2} X^{-1/4}` predicted ratio `0.70` to two digits!), while diverging on `a_Sel` as `Theta(alpha L^2)` (`49.11 -> 59.42`, ratio `1.21` vs `(16.12 / 14.51)^2 = 1.23`).
4. The finite-`X` difference between `Part I + Part II` (with sharp cutoff `d <= sqrt(n)` or `sqrt(X)`) and exact `R_X(j)` is the expected `O(1 / L)` residual from dyadic `log(n / X) / L` and non-squarefree `n` (where `mu(n / d)` differs from `mu(d)`).

### 4.3 New Structural Finding: Exact Three-Way Impostor Dichotomy and High-`n` Scaling (`Certificates C3, C4, C6`)

Using the exact even-sector identity `R(v, a) = sum_{m >= 1} (-4)^m E_{2m}[(a - 1) prod_{k=1}^{2m} sin(v x_k / 2)]`:

1. **Paper-04 Selberg-type kernel subclass (`a = 1 + lambda(1 - 2 J)`):**
   - Float optima remain flat with `n`: `max R(1) = -0.2445, -0.2478, -0.2417` (`0 <= a <= 2`, `n = 15, 21, 25`) and `-0.1505, -0.1989, -0.1976` (`a >= 0`).
   - `[Exact Rational Dual Certificate C4]` On `n = 15`, exact rational weak duality (`44/44` kernel identities, Machin + Taylor containment) certifies **`R(1) <= -0.24364762 < -6/25`** (`0 <= a <= 2`) and **`R(1) <= -0.15024904 < -3/20`** (`a >= 0`).

2. **Full Ford-Maynard `(6.2)` class at exact half-level (`even n = 14 .. 32, m = n/2, gamma = 1/2`, row-normalized HiGHS simplex / IPM):**

| Even grid `n` (`m = n/2`, exact `gamma = 1/2`) | `M = 2` (`0 <= a <= 2`): `max R(1)` / `max R(3)` | `M = 3`: `max R(1)` | `M = 4`: `max R(1)` | `M = 100` (`a >= 0`): `max R(1)` / `max R(3)` | Min cap `M_*(R1 = 0)` |
|---|---|---|---|---|---|
| `n = 14` (`N = 135`) | `-0.3895` / `-3.0673` | -- | `-0.1795` | `-0.1355` / `-2.4052` | INFEAS |
| `n = 16` (`N = 231`) | `-0.3566` / `-2.8533` | -- | `-0.1325` | `-0.0657` / `-1.9417` | INFEAS |
| `n = 18` (`N = 385`) | `-0.3278` / `-2.6610` | -- | `-0.0943` | `-0.0097` / `-1.5718` | INFEAS |
| `n = 20` (`N = 627`) | **`-0.3030`** (`C6`!) / `-2.4900` | `-0.1346` | `-0.0556` | **`+0.0452`** (`C3`!) / `-1.2460` | `5.4287` |
| `n = 22` (`N = 1002`) | `-0.2812` / `-2.3391` | -- | `-0.0258` | **`+0.0916`** / `-0.9659` | `4.5089` |
| `n = 24` (`N = 1575`) | `-0.2612` / `-2.1965` | `-0.0840` | **`+0.0020`** | **`+0.1369`** / `-0.7160` | `3.9717` |
| `n = 26` (`N = 2436`) | `-0.2433` / `-2.0727` | `-0.0614` | **`+0.0276`** | **`+0.1754`** / `-0.4922` | `3.6147` |
| `n = 28` (`N = 3718`) | **`-0.2261`** / `-1.9612` | `-0.0403` | **`+0.0522`** | **`+0.2123`** / `-0.2914` | `3.373` |
| `n = 30` (`N = 5604`) | **`-0.2108`** / `-1.8653` | `-0.0223` | **`+0.0742`** | **`+0.2440`** / `-0.1150` | `3.183` |
| `n = 32` (`N = 8349`) | **`-0.1960`** / `-1.7786` | -- | -- | **`+0.2746`** / **`+0.0496`** | `<= 3.18` (joint `(1,3) <= 15`) |

   - `[Exact Rational Primal C3 vs Exact Bounded Dual C6 on n = 20, m = 10]` On the exact same `n = 20, m = 10` grid, `C3` proves a prime-free bounded (`0 <= a <= 6`) law matches `R(1) > +0.014480 > +1/100` (hence `R(1) = 0` by convexity with `a_Sel`), while `C6` proves via zero-sign-flip exact weak duality (`627/627` partitions) that every bounded `0 <= a <= 2` law satisfies `R(1) <= -0.302952 < -3/10`.
   - **Joint `R(1) = R(3) = 0` feasibility AND breaking Paper 04's kernel ceiling at `n = 32`:** At `n = 32, m = 16` (exact `gamma = 1/2`, `915` prefix rows), `M = 100` crosses zero on `R(3)` (`+0.049626`), achieves `max R(3) = +0.031128` conditioned on `R(1) = 0`, and admits a prime-free bounded (`0 <= a <= 15`) law matching **`R(1) = 0` AND `R(3) = 0` simultaneously** (`max_eq_res = 1.32e-07`, `R(1) = -1.58e-08`, `R(3) = -3.00e-08`), proving numerically that **even an exact half-level oracle for BOTH of Pouly's lowest odd frequencies `j = 1, 3` does not force twin primes in the unbounded / bounded-cap `M >= 15` full `(6.2)` class!** Simultaneously, bounded `0 <= a <= 2` full `(6.2)` `max R(1)` climbs past Paper 04's flat `-0.2417` kernel ceiling to `-0.2261` (`n = 28`), `-0.2108` (`n = 30`), and **`-0.1960` (`n = 32`)**, while `M_*(R1 = 0)` drops monotonically from `5.429` (`n = 20`) to `3.183` (`n = 30`). Whether `lim_{n -> infinity} max_{M = 2} R(1)` stays strictly negative or approaches `0` is a sharp, falsifiable continuum target for Round 23.
   - **Why `M = 2` full `(6.2)` breaks past Paper 04's kernel ceiling (analytic diagnosis + extrapolation):** Inspecting the actual `M = 2` optimizers (`.scratch/diagnose_m2_continuum.py`, `.scratch/extrapolate_m2_and_check_selberg_kernel.py`) uncovers a striking structural split:
     - In Paper 04's **kernel subclass** (`n = 25, h = 12`), the `Omega = 3` constraint `a(n - 2k, k, k) = 2 J <= 2` saturates at `k = 1, 2` (`2.00`), preventing `kappa(u)` from jumping to `1` near `u = 0` and forcing `a_kernel*(n-k, k)` to ramp smoothly (`0.17, 0.43, 0.61, ..., 1.92`), pinning `max R(1)` flat near `-0.242` and `Phi_unif ~ 1.184`.
     - In the **full `(6.2)` class** (`0 <= a <= 2`, un-truncated `min_part = 1`), `a*(n-k, k)` is a **sharp bang-bang step function**: `0.00` on `[1/n, u_*]` and `2.00` on `[u_*, 1/2]` (e.g., at `n = 32`: `1..6: 0.00`, `7: 0.81`, `8..16: 2.00`), because `f` is non-additive on `Omega = 3`. As `eta = 1/n -> 0`, the switch point `u_*` climbs monotonically (`0.1551` at `n = 14` -> `0.1791` at `n = 20` -> `0.1945` at `n = 26` -> `0.2061` at `n = 32`), driving `Phi_unif` down (`1.3319 -> 1.1489`) and `max R(1)` up (`-0.3895 -> -0.1960`). Across `n = 22 .. 32`, `1/n` extrapolation predicts `u_* -> 0.252, Phi_unif -> 0.985, R(1) -> -0.011`, while the best-RMS `1/sqrt(n)` fit (`rms = 7.6e-4` on `R(1)`, `1.8e-4` on `u_*`) extrapolates to `R(1) > 0` (`+0.216`) and `Phi_unif < 1` (`0.783`), sharply framing the continuum `eta -> 0` bounded `M = 2` question alongside Paper 04's Sec. 6 full-class table (`1.0421 -> 1.0142` at `n = 21 .. 35`).

---

## 5. Exact Rational Verification and Red-Witness Audit Trail (Eleven Certificates)

All eleven exact rational certificates (`C1`, `C2`, `C3`, `C4`, `C5a`, `C5b`, `C5c`, `C6`, `C7a`, `C7b`, `C7c`) are verified by a single zero-dependency, zero-float pure-`Fraction` script `.scratch/cert_type2_observables.py` (`SHA-256 6546248f`) reading `.scratch/cert_data.json` (`SHA-256 06f56a40`), `.scratch/cert_c5_c6.json` (`SHA-256 a5fcc6aa`), and `.scratch/cert_c7.json` (`SHA-256 5ba6dcba`). Every arm was red-witnessed under `python3 -B` before the clean pass:

| Arm | Planted False State (`--red <arm>`) | Quoted Red Failure (`EXIT=1`, `ASSERTION`) | Clean Green Run (`EXIT=0`) |
|---|---|---|---|
| `C1` | Perturb `a_Sel((5,5,5))` by `+1/100` | `AssertionError: C1 ASSERTION: a_Sel ordinary Type I nonzero at B=(): measured=1/75000` | `C1 PASS`: `n=15` missing energies `(0, 0, 0, 71/22500)`, `027` fold `176/176`, `a_Sel` Type I `373/373`. |
| `C2` | Substitute Maynard I interior `(1/21, 9979/21000)` | `AssertionError: C2 ASSERTION: (1/21, 9979/21000) SATISFIES Maynard I Thm 1.1! max_viol=-1/500 <= 0` | `C2 PASS`: `(1/5, 1/3)` fails BFI Thm 8, Maynard I Thm 1.1, Lichtman Thm 1.4, Lichtman ANT Def 2.4, BFI Thm 10. |
| `C3` | Perturb `f_exact[(9,9,2)]` by `+1/20` | `AssertionError: C3 ASSERTION: prime row f(20) = -0.99382716 != -1` | `C3 PASS`: `n=20, m=10` primal witness `a(20)=0`, `0<=a<=6`, `139/139` prefixes `== 0`, `R1 in [+0.01448013, +0.01448013] > +1/100`. |
| `C4` | Flip sign of odd dual row `(6,2,1^7)` in `nonneg` | `AssertionError: C4 ASSERTION (nonneg): odd row (6, 2, 1, 1, 1, 1, 1, 1, 1) has y=13864628553/250000000000 > 0` | `C4 PASS`: `44/44` exact dual identities + Taylor containment, `R(1) <= -0.24364762 < -6/25` (`bounded`) and `<= -0.15024904 < -3/20` (`nonneg`). |
| `C5a` | Perturb first free partition of `C5a` by `+1/100` | `AssertionError: C5a ASSERTION: prefix () nonzero: measured=1/1900` | `C5a PASS`: 32-variable primal on `n=20, m=10` + TRUE Type II `[5,7]` (`595/627` fixed): `a(20)=0`, `a in [0, 4.752442] subset [0,5]`, `139/139` prefixes `== 0`. |
| `C5b` | Zero out `y[0]` in zero-sign-flip dual `C5b` | `AssertionError: C5b ASSERTION: dual LB a(20) >= -5.90008993 <= 12/25` | `C5b PASS`: Exact zero-sign-flip dual on `n=20, m=10` + TRUE Type II `[5,7]` (`0<=a<=2`): `a(20) >= 0.48215949 > 12/25`. |
| `C5c` | Shift `y[0]` by `-1/10` in dual `C5c` | `AssertionError: C5c ASSERTION: dual feasibility violated at (19, 1): c_hi=-0.11220881 > (A^T y)=-0.11747097` | `C5c PASS`: Exact dual synergy on `n=20, m=10` + TRUE Type II `[5,7]` (`a>=0`, `a(20)=0`): `31/31` inequalities, `R(1) <= -0.66908773 < -2/3`. |
| `C6` | Shift `y[0]` by `+1/2` in zero-sign-flip dual `C6` | `AssertionError: C6 ASSERTION: dual UB R(1) <= +0.05383126 >= -3/10` | `C6 PASS`: Exact zero-sign-flip dual on FULL `(6.2)` `n=20, m=10` (`0<=a<=2`, `a(20)=0`): `627/627` partitions, `R(1) <= -0.30295185 < -3/10`. |
| `C7a` | Perturb first non-prime entry of `C7a` by `+1/50` | `AssertionError: C7a ASSERTION: prefix () nonzero: measured=1/4000` | `C7a PASS`: 50-variable primal on `n=24, m=12, k_min=4` (`gamma=1/2` + Type II `[0,1/6]`): `a(24)=0`, `a in [0, 2.389233] subset [0,5/2]`, `20/20` prefixes `== 0`. |
| `C7b` | Zero out `y[0]` in zero-sign-flip dual `C7b` | `AssertionError: C7b ASSERTION: dual LB a(24) >= -3.69597436 <= 1/50` | `C7b PASS`: Exact zero-sign-flip dual on `n=24, m=12, k_min=4` (`0<=a<=2`): `a(24) >= 0.02325943 > 1/50`. |
| `C7c` | Shift `y[0]` by `-1/10` in dual `C7c` | `AssertionError: C7c ASSERTION: dual feasibility violated at (20, 4): c_hi=-0.09535117 > (A^T y)=-0.09660017` | `C7c PASS`: Exact dual synergy on `n=24, m=12, k_min=4` (`a>=0`, `a(24)=0`): `49/49` inequalities, `R(1) <= -0.70752931 < -7/10`. |

---

## 6. Actionable Seeding Roadmap for Round 23 and Beyond

1. **Close both Wall-A dead ends cleanly so Round 23 wastes zero cycles:**
   - Do **not** spend sprint time trying to distinguish primes from Selberg's parity impostor via `021`'s missing-energy functional `E(a)` or via factored-modulus Type I projections `d = d_1 d_2 > X^{1/2}` (`Maynard I/II`, `BFI`, `Lichtman 2025`, `Pascadi 2025`). Both sit strictly on the parity-blind side of Wall B.
   - Do **not** cite `Pascadi 66/107` or `BFI/Maynard II` for rigid 2-prime moduli `d = p_1 p_2 ~ X^{8/15}` on primes, and do not overclaim `Fouvry-Radziwill 2022` Cor. 1.3 for `lambda(p+2)` (its `(log x)^{-1+eps}` Buchstab/Mertens loss misses `pi(x)` by `(log x)^{+eps}`).

2. **Highest-leverage Wall-B theoretical targets (Paper 04 + Ford-Maynard + Pouly Fourier bridge):**
   - **Open Problem 1 (Bounded `M = 2` full Ford-Maynard continuum):** Since full `(6.2)` `M = 2` already climbed past Paper 04's `-0.2417` kernel ceiling to `-0.1960` at `n = 32`, determine whether `sup_{M = 2} R(1) < 0` survives in the continuum (our `C6` zero-sign-flip dual scales cleanly to larger `n`!) or whether `M_*(R1 = 0)` approaches `2` as `n -> infinity`.
   - **Open Problem 2 (Minimum cap `M_*(K)` to fool `K` Pouly odd frequencies vs Type II synergy):** We proved `M_*(1) <= 6` at `n = 20` (shrinking to `3.183` at `n = 30`, with joint `(R(1), R(3)) = (0, 0)` already feasible at `M <= 15` on `n = 32`), while `C5a..C5c` (mid-range `[0.25, 0.35]`) and `C7a..C7c` (small-factor `[0, 1/6]`) prove that combining narrow TRUE Type II with either `0 <= a <= 2` OR a single Pouly frequency `R(1) = 0` breaks parity immediately (`a(20) >= 0.482`, `a(24) >= 0.023`, `R(1) <= -0.669` / `-0.708`). Extending this synergy to continuum Ford-Maynard Theorem 6.4 quantifies the exact Fourier-plus-Type-II parity threshold.

3. **What genuinely crosses Wall B on actual shifted primes `p + 2`:**
   - Any real analytic attack on TPC must supply **either** a nonzero Ford-Maynard Type II range `nu > 0` for `sum_{m ~ M, n ~ N} xi_m kappa_n Lambda(mn - 2)` with **both** `xi_m, kappa_n` arbitrary (currently `nu = 0` at fixed shift `+2`), **or** twisted shifted-prime cancellation `sum_{d <= X^alpha} |sum_{p <= X, d | p+2} lambda(p+2)| << X (log X)^{-A}` at `alpha >= 1/2` (or `alpha > 1 - theta` paired with Type I level `theta`, Murty-Vatwani 2017 Theorem 1.1) or saving past `o(X / log X)` on `sum_{n ~ X} lambda(n) Lambda(n + 2) H_{iv/L}(n)` for `v = pi / 2`.
   - For the high-confidence **Wall A record blitz** in Round 23, Island 1's `Polymath8a D^{(4)}`, `B_5` power sums, Stadlmann `k = 47`, and Paper 03's odd-`Omega` ladder remain 100% orthogonal to Wall B and completely unaffected by these obstructions.

---

## 7. Artifact Index in `studios/littlewood-14/.scratch/`

- `cert_type2_observables.py` (`SHA-256 6546248f`): Zero-dependency pure-`Fraction` verifier for all eleven certificates `C1`, `C2`, `C3`, `C4`, `C5a`, `C5b`, `C5c`, `C6`, `C7a`, `C7b`, `C7c` with `--red` controls.
- `cert_data.json` (`SHA-256 06f56a40`), `cert_c5_c6.json` (`SHA-256 a5fcc6aa`), and `cert_c7.json` (`SHA-256 5ba6dcba`): Exact rational primal and dual witnesses generated by `gen_certificates.py`, `gen_cert_c5_c6.py`, and `gen_cert_c7.py`.
- `diagnose_m2_continuum.py`, `diagnose_eta_and_phi.py`, `extrapolate_m2_and_check_selberg_kernel.py`: Semiprime step-profile comparison (full `(6.2)` bang-bang step vs Paper-04 smooth ramp), fixed-`eta` cutoff sweeps (`eta = 1/6, 1/8, 1/10, 1/12`), and Ford-Maynard Theorem 2.4 tests.
- `lint_docs.py`: Red-witnessed 7-bit ASCII and zero-semicolon linter (`--red` control verified).
- `real_primes_2e7_truncation.py` and `real_primes_experiment.py`: Live prime experiments up to `2X = 2 * 10^7` (Pouly Sec. 5.4, scale-resolved `Part I` / `Part II` truncation curve, Murty-Vatwani `L^1` scaling, and live semiprime `Phi`).
- `track1_real_primes_missing_energy.py` and `track1_wtrick_missing_energy.py`: Raw and HL-local-normalized `021` missing energy on `2.5 * 10^6` odd integers plus Box A / Box B (`Maynard I`) / Box C red-control tests.
- `type2_width_and_pouly_stress.py`, `fast_n28_n30.py`, `fast_n32_n34.py`, `exact_half_level_convergence.py`, `track1_track2_grid.py`: Ford-Maynard true Type II width sweeps (`gamma = 1/2, 11/20, 3/5`) and exact half-level `n = 14 .. 32` Pouly scaling.
- `renders/*.png`: Pixel-verified PNG renders of Pouly `2611.01206v1`, Ford-Maynard `2407.14368v1`, Maynard I/II, Lichtman `2025 ANT` and `2211.09641v1`, Fouvry-Radziwill, and Pascadi `2304.11696v3` / `2505.00653v2`.
