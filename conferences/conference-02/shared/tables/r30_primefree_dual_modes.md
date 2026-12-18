# Zero-Float Prime-Free Dual-Sector Spectral Parity Breaking (`R_f + S_{2m}`, Zero Type II, Zero Roughness Cutoff)

**Provenance tag:** `[Model-only | Exact continuum parity-breaking threshold M_crit(infty; g) under zero-deviation projection of prime-free multiplicative modes R_f (even Omega, f odd) and S_{2m} (odd Omega >= 3, 2m even) + level-1/2 Type I, with zero Type II and zero roughness cutoff; arithmetic dispersion of R_f and S_{2m} on shifted primes p + 2 remains open]`.

## 1. Structural Mechanism: Breaking the `g'(1/2^-) = 0` Corner Obstruction Without Touching Primes
Every finite-$J$ odd-cosine Pouly profile $g_P(x) = \sum_{j=1}^J c_j \cos(\frac{\pi f_j}{4}(1 - 2x))$ ($f_j = 2j - 1$, $\sum c_j = 0$) satisfies $g_P'(1/2^-) = 0$, which forces the boundary limit
\[
  \lim_{\epsilon \to 0^+} Q_3\!\left(\tfrac{1}{2} - \epsilon,\; \tfrac{1}{2} - \epsilon,\; 2\epsilon;\; g_P\right)
  \;=\; \frac{2}{3}\bigl(g_P'(1/2^-) - g_P'(0^+)\bigr)
  \;=\; +\frac{4}{3}\, E_{\mathrm{odd}}(\infty; g_P) \;>\; 0
\]
(formalized in `Conf2Round28.Island2.k3_corner_forces`). Consequently, pure $R_f$-only profiles carry a stubborn $C_3^+$ floor ($M_{\mathrm{crit}} = 2.1375190$ at $J = 4$ in frozen Paper 06; direct convex optimization of the period-$2$ Cauchy--Schwarz + Bernstein objective reaches only $\approx 2.201$ at $J = 6$ in $C^1$ and $\approx 2.260$ at $J = 24$ in $C^3$).

Consider the single twisted-Mobius multiplicative family $F_t(n) = \sum_{d \mid n} \mu(d) d^{-\mathrm{i} t}$ (Dirichlet series $\zeta(s)/\zeta(s + \mathrm{i} t)$):
- Its **real part** at odd half-frequencies $t = \frac{\pi f}{2 \log n}$ gives Pouly's even-$\Omega$ observables $R_f(n) = \operatorname{Re}(e^{\mathrm{i} \pi f / 4} F_{\pi f/(2\log n)}(n))$, vanishing identically on all odd $\Omega(n)$ and in particular on every prime ($R_f(p) = 0$).
- Its **imaginary part** at even integer frequencies $t = \frac{2\pi m}{\log n}$ gives the companion odd-composite observables
  \[
    S_{2m}(n) \;=\; \operatorname{Im}\!\bigl(e^{\mathrm{i} \pi m} F_{2\pi m / \log n}(n)\bigr)
    \;=\; (-1)^{m+1} \sum_{d \mid n} \mu(d) \sin\!\left(2\pi m \frac{\log d}{\log n}\right),
  \]
  which vanish identically on every even $\Omega(n)$ **and on every prime** ($S_{2m}(p) = 0$, since $\sin(0) = \sin(2\pi m) = 0$). On odd composites $n = p_1 \cdots p_k$, $S_{2m}(n) = (-1)^{(k-1)/2} \prod_{\ell=1}^k 2\sin(\pi m x_\ell)$.

Combining level-$1/2$ Type I with $J$ odd-cosine modes $R_f$ (satisfying exact $C^3$ vanishing $\sum c_j = \sum c_j f_j^2 = 0$, accelerating the period-$2$ harmonic tail $b_i$ from $O(i^{-3})$ to **$O(i^{-5})$**) and $M_e \in \{1, 2\}$ even-sine modes $S_{2m}$,
\[
  W(n) \;=\; \widetilde{Q}_{g_P}(n)
  \;-\; \frac{1}{2}\sum_{j=1}^J c_j R_{2j-1}(n)
  \;+\; \sum_{m=1}^{M_e} \frac{\beta_{2m}}{\pi} S_{2m}(n),
\]
satisfies $W(p) = g_P(0) > 0$ (100% from Type I $d = 1$), $W(n) = 0$ identically on all even $\Omega(n)$, and $g'(1/2^-) = -4 \sum_{m=1}^{M_e} m \beta_{2m} < g'(0^+) < 0$, removing the $k = 3$ boundary obstruction while keeping every spectral observable strictly prime-free.

## 2. Exact Zero-Float Certified Results (`python3 -I r30_primefree_dual_modes.py`)
All three arms are certified in pure stdlib `int`/`Fraction` arithmetic (zero floats, $N_{\mathrm{PB}} = 48$, $D_{\mathrm{PB}} = 48$, $R_{\mathrm{PB}} = 32$, Volterra $U = 120$, $K = 65$, $O(i^{-5})$ Laplace tail at $s = 5/480 = 1/96 < 1/60$):

| Arm (Prime-Free Modes) | $c_{\mathrm{Pouly}}$ ($\sum c = \sum c f^2 = 0$) | $\beta_{\mathrm{even}}$ | $E_{\mathrm{lo}}$ | $C_{\mathrm{tot}}^{\mathrm{ub}}$ | Certified $M_{\mathrm{crit}}^{\mathrm{lb}}$ | $P(\nu)$ Floor at $M = 4$ |
|---|---|---|---:|---:|---:|---:|
| **Arm 1** (4 modes: `R1,R3,R5,S2`) | `[2, -3, 1]` | `[383/200]` | `7085811/2500000` (`2.834324`) | `7512893/12500000` (`0.601031`) | `35429055/7512893` **`> 4.715767`** | `43019864/282842713` **`> 0.152098`** |
| **Arm 2** (5 modes: `R1,R3,R5,R7,S2`) | `[300, -402, 70, 32]` | `[1332/5]` | `5782666871/20000000` (`289.133344`) | `1144629337/100000000` (`11.446293`) | `932688205/36923527` **`> 25.259998`** | `24334817007/46951890271` **`> 0.518293`** |
| **Arm 3** (6 modes: `R1,R3,R5,R7,S2,S4`) | `[600, -903, 305, -2]` | `[5169/10, -43]` | `80460452951/100000000` (`804.604530`) | `224822019/50000000` (`4.496440`) | `80460452951/449644038` **`> 178.942555`** | `78661876799/84569971030` **`> 0.930140`** |

Notice that **Arm 1 uses the exact same total mode count (4 prime-free modes)** as Paper 06's four-mode certificate (`2.1375190`), yet lifts the certified zero-Type-II full-continuum threshold by `2.21x` to **`> 4.715767`**, clearing both Lichtman (`3.36447`) and the unconditional shift-two composite upper bound `M = 4` (frozen Paper 06 Section 5.3 / Proposition C.5). At 6 prime-free modes (Arm 3), `M_crit > 178.942555` and the cap-4 prime floor reaches **`> 0.930140`** (`93.0%` of Hardy--Littlewood under zero-deviation projection of those 6 modes).

## 3. Failing Red Controls (All Must Exit `rc = 1`)
- `python3 -I r30_primefree_dual_modes.py --red-m1`: asserts unsupported Arm 1 $M_{\mathrm{crit}} > 4.72$ (exits `1`).
- `python3 -I r30_primefree_dual_modes.py --red-m2`: asserts unsupported Arm 2 $M_{\mathrm{crit}} > 25.30$ (exits `1`).
- `python3 -I r30_primefree_dual_modes.py --red-m3`: asserts unsupported Arm 3 $M_{\mathrm{crit}} > 179.0$ (exits `1`).
- `python3 -I r30_primefree_dual_modes.py --red-c5`: halves the cell-3 Bernstein $C_5^+$ majorant on Arm 1 (exits `1`).
