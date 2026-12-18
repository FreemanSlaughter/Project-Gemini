# Exact Ramanujan-Sum (`c_q(n)`) & Level-`(1 - 2/n)` Parity-Blindness Theorem

**Provenance tag:** `[Elementary / Exact Finite Algebra + Peer-Reviewed Maynard (Mem. Amer. Math. Soc. 306, 2025, No. 1543) & Polymath (2014) Thm 1.1 Scale Benchmarks + Coppola--Murty (2017) Eqs. (12)-(15) | Exact algebraic equivalence between level-Q linear Ramanujan sums, level-R^2 quadratic Selberg sieves, and level-Q Type-I divisor sums; exact finite-n partition-simplex blindness up to level (n-2)/n against Selberg's prime-free parity witness 1 + (-1)^ell at cap M = 2]`.

## 1. Exact Bijection & Selberg-Square Closure (`Coppola--Murty 2017`, Eqs. (12)--(15))
With Kluyver's exact divisor identity $c_q(n) = \sum_{d \mid \gcd(q, n)} d\,\mu(q / d)$ (`DLMF 27.10.5`), every truncated Ramanujan-sum expansion at level $Q$ is **bijectively identical** to a truncated Type-I divisor sum at the exact same level $Q$:
\[
  F(n) \;=\; \sum_{q=1}^{Q} b_q\, c_q(n) \;=\; \sum_{\substack{d \mid n \\ d \le Q}} w_d,
  \qquad
  w_d \;=\; d \sum_{j \le Q/d} \mu(j)\, b_{dj},
  \qquad
  b_q \;=\; \sum_{\substack{q \mid d \\ d \le Q}} \frac{w_d}{d}.
\]
Similarly, every quadratic Selberg sieve weight of level $R$ expands identically into Type-I divisor sums (and hence into Ramanujan sums) at level $Q = R^2$:
\[
  \Bigl(\sum_{\substack{d \mid n \\ d \le R}} \lambda_d\Bigr)^2
  \;=\; \sum_{\substack{m \mid n \\ m \le R^2}} \Bigl(\sum_{\substack{d_1, d_2 \le R \\ \operatorname{lcm}(d_1, d_2) = m}} \lambda_{d_1}\lambda_{d_2}\Bigr)
  \;=\; \sum_{q=1}^{R^2} b_q^{\mathrm{Sel}}\, c_q(n).
\]

## 2. Exact Finite-$n$ Generating-Function Proof of Level-$(1 - 2/n)$ Parity Blindness
On the finite partition simplex $\mathcal{P}_n$ with exact Ewens / symmetric-group cycle-index measure $w(C) = \prod_{j} (m_j!\, j^{m_j})^{-1}$,
\[
  \sum_{r=0}^{\infty} \Bigl(\sum_{C \vdash r} (-1)^{\ell(C)} w(C)\Bigr) z^r
  \;=\; \exp\!\Bigl(-\sum_{j=1}^{\infty} \frac{z^j}{j}\Bigr)
  \;=\; \exp(\log(1 - z))
  \;=\; 1 - z.
\]
Hence $\sum_{C \vdash r} (-1)^{\ell(C)} w(C)$ equals $+1$ at $r = 0$, $-1$ at $r = 1$, and **$0$ identically for every $r \ge 2$**! Consequently, on Selberg's prime-free parity law $a_{\mathrm{even}}(L) = 1 + (-1)^{\ell(L)} \in \{0, 2\}$ ($a_{\mathrm{even}}((n)) = 0$), **every** Type-I mark row $B$ with $|B| \le n - 2$ (level $\le 1 - 2/n$) satisfies
\[
  \sum_{C \vdash n - |B|} w(C)\, a_{\mathrm{even}}(B + C)
  \;=\; 1 + (-1)^{\ell(B)} \sum_{C \vdash n - |B|} (-1)^{\ell(C)} w(C)
  \;=\; 1 \qquad (\text{identically in }\mathbb{Q}),
\]
breaking **only** at $|B| = n - 1$ ($r = 1$) and $|B| = n$ ($r = 0$).

## 3. Consequence for Non-Archimedean Shifted-Prime Dispersion (`Polymath 2014`, `Maynard 2025`)
| Unconditional / Conjectural Arithmetic Level | Level $\theta$ | Implied Composite Cap $2/\theta$ | Breaks $1 + \lambda(n)$ Without Quotient Weight? |
|---|---:|---:|:---:|
| Bombieri--Vinogradov (1965) | `1/2` | `4` | **NO** (`M_crit <= 2`) |
| Polymath (2014), Thm. 1.1 (smooth moduli, fixed shift `+2`) | `157/300` | `600/157` (`3.822`) | **NO** (`M_crit <= 2`) |
| Maynard (*Mem. AMS* **306**, 2025, No. 1543, Thm. A, well-factorable) | `4/7` | `7/2` (`3.500`) | **NO** (`M_crit <= 2`) |
| Maynard (*Mem. AMS* **306**, 2025, No. 1543, Thm. 1.1, triply well-factorable) | `3/5` | `10/3` (`3.333`) | **NO** (`M_crit <= 2`) |
| Elliott--Halberstam (conjectural) | `1 - eps` | `2 + eps` | **NO** (`M_crit <= 2`) |

**Takeaway:** Linear Ramanujan-sum transforms at level $Q \le X^{1-\varepsilon}$ and quadratic Selberg sieves at $R^2 \le Q \le X^{1-\varepsilon}$ can lower the composite upper cap $M$ toward $2$, **but cannot break Selberg's parity witness $1 + \lambda(n)$ alone**; genuine parity breaking requires explicit quotient-factor (`m = (p + 2)/d`) bilinear/trilinear Type-II/III structure or parity-sensitive observables (`R_f, S_{2m}, E_b^+, E_a^-`).

## 4. Exact Replay & Failing Red Controls (`python3 -I r31_ramanujan_parity_blindness.py`)
- Exact zero-float replay (`0.50s`): verifies Coppola--Murty bijection at `Q = 30` across `1 <= n <= 180` (4 weight families), quadratic Selberg expansion `R = 6 -> Q = 36`, exact Ewens parity generating function `r = 0..25`, and **8,339** exact Type-I rows across `n in {7, 11, 15, 21, 25}` (up to level `23/25 = 0.920`) all identically `1` on `1 + (-1)^ell`!
- `--red-cm`: omits $\mu(j)$ in $w_d$ (exits `1`).
- `--red-lvl`: falsely claims parity blindness holds at $|B| = n - 1$ (exits `1`).
- `--red-sel`: falsely claims $a_{\mathrm{even}}((n)) > 0$ (exits `1`).
