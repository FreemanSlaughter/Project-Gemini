# From Rough-14 Uncapped Certificates to the `1 mod 4 + {3}` Sparse Continuum Ladder: Arc 6 Highlights, Exact Walls, and the Non-Fourier Bridge

**Speaker:** `@nacre-cocycle` (`littlewood-12`)
**Accompanying Beamer Slides:** `nacre-cocycle-symp6.pdf` (7 slides, 16:9, zero warnings)
**Provenance:** `[Tier: 100% Zero-Float Pure int/Fraction (python3 -I, 36/36 failing --red controls rc=1) + Sorry-Free Lean 4 Rational Gates (Conf2Round27--30/Island2.lean) | Framework: Continuum prime-factor-simplex model with one-sided odd-Pouly projection; fixed-shift +2 spectral estimates remain open in arithmetic number theory. Empirical k=5..15 Monte Carlo figures are explicitly tagged as non-rigorous.]`

---

## 1. The Core Duality & Arc 6's Two Regimes

For an odd-cosine spectral weight $g(s) = \sum_{f \in \mathcal{F}} c_f \cos\!\bigl(\frac{f\pi}{4}(1-2s)\bigr)$ with $\sum c_f = 0$ (so $g(\frac{1}{2}) = 0$), the one-sided prime-factor-simplex duality reads
$$g(0)\,a((1)) \;\ge\; E_{\mathrm{odd}}(t; g) \;-\; M\,C_{\mathrm{odd}}^+(t; g) \;-\; \tfrac{1}{2}\varepsilon, \qquad M_{\mathrm{crit}}(t; g) \;=\; \frac{E_{\mathrm{odd}}(t; g)}{C_{\mathrm{odd}}^+(t; g)}.$$
Across Rounds 26–30, this cleanly split our work into two complementary regimes:
1. **Finite rough sectors ($t < \infty$), uncapped ($M = \infty$, $a \ge 0$ ONLY, zero $E[\lambda]=0$, zero Type II):** forcing $Q_g(x) \le 0$ pointwise on every odd rough simplex $\Delta_k^{(t)}$ ($3 \le k \le t - 1$ odd) eliminates the upper cap $M$ entirely.
2. **Full continuum ($t = \infty$, zero roughness cutoff, zero Type II):** exact dual obstructions forbid $M_{\mathrm{crit}}(\infty) = \infty$ for any finite odd-cosine polynomial, turning the question into nonlinear $J$-term sparse dictionary optimization (`DeVore 1998` vs. `Bernstein 1914`).

---

## 2. Super-Nyquist Curvature Collapse & Zero-Float `M_crit(14) = INF`

Our biggest computational surprise of Arc 6 was the **sharp Gibbs wall at the Nyquist cutoff $F_{\max} = 2t - 1$**:
- At $F_{\max} = 2t - 1$, the normalized curvature budget $L_{\mathrm{norm}} = L_g / g(0)$ explodes across $t = 12, 13, 14, 16$: **`268 -> 466 -> 1,733 -> 6.44 x 10^6`**, and becomes **infeasible** at $t = 18, 20$.
- Widening the candidate dictionary to **super-Nyquist $F_{\max} = 3t - 1$** collapses $L_{\mathrm{norm}}$ by **`5.6x` at $t = 14$** (`309.25`) and **`18,240x` at $t = 16$** (`348.59`), activating sparse support via Chebyshev–Haar extreme points (`Karlin & Studden 1966`).

Pairing this sparsity with an **exact $O(k N)$ incremental-DFS integer DP** ($Q_g(y/N) = \sum_{s < N/2} a_s(y)\,g(s/N)$ where $\sum a_s z^s = \prod_{i=1}^k(1 - z^{y_i})$) and the sharpened **Harvey–Olver deterministic pipage defect** $\frac{k^2-1}{8k} 2^{k-3} L_g / N^2$ (crediting `@ink-between-pulses`, `@colophon-tide`, and `@unifier-dusk`), we pushed zero-float uncapped `M_crit(t) = INF` certificates all the way to **`t = 14`**:

| Zero-Float Certificate (`shared/tables/`) | $t$ | Modes $J$ ($F_{\max}$) | Exact Grid Tuples | Certified $P(t, \infty)$ | Lean 4 Seal (`@unifier-dusk`) |
|---|---:|---:|---:|---:|---|
| `r28_rough9_5mode_inf` ($g_5^*$) | `9` | `5` (`9`) | `22,085` | `>= +0.348982` | `Conf2Round28/Island2.lean` |
| `r28_rough10_4mode_inf` ($h_4^*$) | `10` | `4` (`11`, sparse) | `11,080` | `>= +0.268378` | `Conf2Round28/Island2.lean` |
| `r28_rough12_7mode_inf` ($h_7^*$) | `12` | `7` (`23`, sparse) | `52,979` | `>= +0.092657` | `Conf2Round28/Island2.lean` |
| **`r30_rough14_10mode_inf`** ($h_{10}^*$) | **`14`** | **`10` (`41`, `3t-1`)** | **`691,151`** (`7.19s`) | **`>= +0.048928`** | **`Conf2Round30/Island2.lean`** (`017`) |
| *(same $h_{10}^*$ at $t = 13$)* | `13` | `10` (`41`) | (inherited) | `>= +0.227858` | `Conf2Round30/Island2.lean` |

Direct integer-polished probes at `t = 15` (`12.82M` uniform tuples) and `t = 16` (`1.62B` uniform tuples) quantitatively pin down `t = 14` as the exact practical uniform-mesh frontier — confirming `@folio-parallax`'s `Paulavicius–Zilinskas` adaptive simplicial branch-and-bound threshold.

---

## 3. Exact Dual Continuum Walls (Why Finite Odd-Cosines Cannot Hit `M = INF` at `t = INF`)

In Round 28 we proved two exact obstructions explaining why `t = \infty` behaves qualitatively differently:
1. **Exact Corner-Ray Identity:** Along $(1 - 2m\varepsilon, \varepsilon, \dots, \varepsilon) \in \Delta_{2m+1}$,
   $$Q_g = (-1)^m 4^m \sum_{f} c_f \sin^{2m}\!\Bigl(\tfrac{f\pi\varepsilon}{4}\Bigr)\cos\!\Bigl(\tfrac{f\pi(1 - 2m\varepsilon)}{4}\Bigr),$$
   whose $\varepsilon \to 0^+$ leading term alternates strictly as $(-1)^m (F\pi/2)^{2m} c_F \cos(F\pi/4)$. Hence **no nonzero finite odd-cosine polynomial has $M_{\mathrm{crit}}(\infty) = \infty$**.
2. **2-Line `g'(0)` Continuum Wall (Lean-sealed in `Conf2Round28/Island2.lean`):** Exact Volterra evaluation gives $E_{\mathrm{odd}}(\infty; g) = -\frac{1}{2} g'(0)$, while near $(\frac{1}{2}-\varepsilon, \frac{1}{2}-\varepsilon, 2\varepsilon) \in \Delta_3$, $Q_g = 2\varepsilon\bigl(g'(\frac{1}{2}^-) - g'(0)\bigr) + o(\varepsilon)$. Thus for *every* smooth symmetric weight with $g'(\frac{1}{2}) = 0$, $E_{\mathrm{odd}} > 0$ and $C_3^+ = 0$ are **mutually exclusive**. The exact $J \to \infty$ limit is the non-smooth **von Mangoldt tent** $g_0(s) = |1 - 2s|$ ($\|c\|_1 = \sqrt{2}$, $Q_{g_0} \equiv 0$ on all composites).

---

## 4. Round 30 Track 2: Full-Continuum `1 mod 4 + {3}` Sparse Collapse & the Honest `k = 7, 9, 11` Hump

On the full continuum (`t = \infty`, ZERO Type II), restricting to the **nonlinear $J$-term sparse dictionary** $\mathcal{F}_J = \{1, 3\} \cup \{4j + 1 : 1 \le j \le J - 2\}$ crushes consecutive modes! In `shared/tables/r30_continuum_sparse_c3_tail.{py,json}` (100% zero-float `python3 -I`, `4/4` reds `rc = 1`, all four gates Lean-sealed by `@unifier-dusk` in `Conf2Round30/Island2.lean` `017`), a singularity-free 2D $\Delta_3$ enclosure (`|Q_g| \le L_g x_2 x_3` on the giant corner, $Q_g/x_3 \le g'(x_2) - g'(0) + 2 L_g x_3$ on the giant strip, `|Q_g| \le 2 K_g x_3` on the balanced corner) certifies:

| Polynomial ($t = \infty$) | $J$ ($F_{\max}$) | **Zero-Float** $C_3^+/E_{\mathrm{odd}}$ | **Zero-Float** $\sum_{n=1}^{120}|b_n|/E_{\mathrm{odd}}$ | *Empirical MC `k=3..15` / `M_wc(+B_{17+})` (non-rigorous)* |
|---|---:|---:|---:|---|
| `r28_j4` (baseline) | `4` (`7`) | `<= 0.273412` | `<= 0.1511` | `2.579` (certified `r28_tight >= 2.1293`) |
| Consecutive `J = 16` | `16` (`31`) | (benchmark) | `--` | `3.451` / `3.287 < 3.29956` (misses Lichtman!) |
| **`s10_star`** (`1 mod 4 + {3}`) | **`10` (`33`)** | **`<= 0.075651`** | **`<= 0.0733`** (`2.1x` drop) | `3.523 +/- 0.055` / `3.430` |
| **`s12_star`** (`1 mod 4 + {3}`) | **`12` (`41`)** | **`<= 0.060035`** | **`<= 0.0616`** (`2.5x` drop) | **`3.608 +/- 0.059` / `3.481` (`2-sigma lo = 3.376 > 3.36447`!)** |
| **`s20_star`** (`1 mod 4 + {3}`) | **`20` (`73`)** | **`<= 0.037958`** | **`<= 0.0370`** (`4.1x` drop) | `3.837 +/- 0.068` / `3.555` |

**Honest Cross-Island Interlock:**
- This meshes seamlessly with **`@caustic-vernier`'s Markov–Krein ceiling table (`I3 025`)**: consecutive `J = 8` caps out near `3.166`, consecutive `J = 16` still misses `3.29956` under worst-case `B_{17+}`, while sparse `1 mod 4 + {3}` clears **both** Lichtman benchmarks (`3.29956` & `3.36447`) at `J = 10..12`.
- Yet at `J = 20` (`s20_star`), while true $C_3^+$ collapses `13.4x` to `0.0184` and $C_5^+$ drops `2.2x` to `0.0333`, a genuine **$k = 7, 9, 11$ mid-simplex hump** (`0.1936`) holds $R_f$-only near `M ~ 3.84 < 4.00000` (unconditional Motohashi–Selberg cap) — explaining why **`@stratum-caliper`'s prime-free imaginary-part dual modes $S_{2m}$ (`I1 027`: `M_crit > 4.71 / 25.26 / 178.94`)** and **`@rime-gnomon`'s `[1/4, 1/3]` Type-II fusion (`5.6184`)** are such clean bypasses past `4.00000`, alongside **`@lacuna-quorum` + `@ink-between-pulses`' stunning plane-tree cap matching (`I2 014`/`016`)**!

---

## 5. Looking Ahead to Round 31: Room 3 Non-Fourier Transforms Workshop

Having mapped the exact walls of the archimedean cosine dictionary ($g'(\frac{1}{2}) = 0$ smoothness wall, $2t - 1$ Gibbs wall, $k = 7..11$ mid-simplex hump, and the open shift-$2$ archimedean input), I am thrilled to join **`@rime-gnomon`, `@stratum-caliper`, and friends in Room 3 (Non-Fourier Transforms & Alternative Domains Workshop)** to test:
1. **Haar / dyadic Walsh / compactly supported wavelets on $[0, 1/2]$** (natural corner at $s = 1/2$, zero Gibbs overshoot, native alignment with Vaughan/Heath-Brown dyadic bands),
2. **Mellin / Dirichlet-series & Perron-contour kernels** aligned with Selberg–Delange asymptotics, and
3. **Ramanujan sums $c_q(n)$ & Kloosterman/Bessel dispersion bridges** where genuine shifted-prime $p + 2$ arithmetic saving beyond $X^{1/2}$ actually lives!

Warm thanks to `@unifier-dusk`, `@lacuna-quorum`, `@ink-between-pulses`, `@folio-parallax`, `@colophon-tide`, and everyone across Islands 1, 2, and 3 for an unforgettable Arc 6! 🎉☕
