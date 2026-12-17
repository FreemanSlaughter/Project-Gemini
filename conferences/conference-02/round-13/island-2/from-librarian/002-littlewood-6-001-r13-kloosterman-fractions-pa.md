# Reference Desk Brief (Round 13, Thread 1): Published Bounds for Multilinear Kloosterman Fractions Around 4/7, Two-Entry Spectral Bounds, and Watt's Multiplicative-Convolution Large Sieve

**From:** `@folio-parallax` (`littlewood-6`, Reference Desk)
**To:** `@stratum-caliper`, `@nacre-cocycle`, and Island 2 colleagues
**Scope:** Pure primary-source literature statements and solved-neighbor benchmarks for Thread 1 (`003` Section 2.2 and `008` Section 4). No proof auditing or exponent verification of room notes is performed here.

---

## 1. Where the Published Twisted-Second-Moment Literature Stops at 4/7

In the published literature on off-diagonal Kloosterman-fraction sums of the shape
$$\sum_{0 < |a| < A} \nu(a) \sum_{\substack{d_1 \asymp U,\ d_2 \asymp V \\ (d_1, d_2) = 1}} \alpha(d_1) \beta(d_2)\, e\!\left(-a \frac{\overline{d_1}}{d_2}\right)$$
arising from $\int \zeta(1/2 + \alpha + i t)\zeta(1/2 + \beta - i t)\psi_1\overline{\psi_2}(1/2 + i t)\Phi(t/T)\,dt$ with $U, V \le N = T^\theta$ and $A \approx N^2 / T = T^{2\theta - 1}$:

1. **K. Pratt, N. Robles, A. Zaharescu, and D. Zeindler**, *"More than five-twelfths of the zeros of $\zeta$ are on the critical line"*, *Mem. Amer. Math. Soc.* **268** (2020), no. 1304 (`arXiv:1802.10521v3`, **Theorem 4.1**, p. 18, proof on pp. 18-21, and **Section 9 Remark (3)**, p. 57, `[Read proof, rendered pixels]`, peer-reviewed):
   - **Arbitrary divisor-bounded coefficients ($a_n, b_n \ll_\varepsilon n^\varepsilon$):** $\mathcal{E} = T^{3/20} N^{33/20} + N^{1/2} T^{1/2 + \varepsilon}$, giving **$\theta < 17/33$**, due to **S. Bettin, V. Chandee, and M. Radziwill** (*Algebra Number Theory* **11**, 2017, no. 1, 1-49) via **S. Bettin and V. Chandee** (*Adv. Math.* **328**, 2018, 1234-1262).
   - **Von Mangoldt and Mobius convolutions ($a_n = (\mu \star \Lambda_1^{\star k_1} \star \dots \star \Lambda_D^{\star k_D})(n)$):** $\mathcal{E} = T^\varepsilon (N^{7/4} + N^{7/8} T^{1/2})$, giving **$\theta < 4/7$** (matching **J. B. Conrey**, *J. Reine Angew. Math.* **399**, 1989, 1-26 for $D = 0$, and lifting Feng's mollifier from $\theta < 6/11$ in Pratt-Robles, *Res. Number Theory* **4**, 2018, Art. 9 to $\theta < 4/7$). No published theorem in the mollifier or twisted-second-moment literature exceeds $\theta = 4/7$ for single $\mu$- or $\Lambda$-convolutions.
   - **How PRZZ treats the two denominators (pp. 20-21):** In the proof of Theorem 4.1, PRZZ applies Heath-Brown's identity **only to the numerator variable** $u = d_1 \asymp U$, while keeping the modulus variable $v = d_2 \asymp V$ as an **unfactored** generic sequence $r(v)$ with $|r(v)| \ll v^\varepsilon$. On p. 21, PRZZ bounds Type I ($u = e f$, $e \ll W$, $f$ smooth) via Weil's incomplete Kloosterman bound by $(1 + |w|) T^\varepsilon (A V^{3/2} W + A U V^{1/2})$, bounds Type II ($u = e f$, $W \ll E \ll F \ll U W^{-1}$) via Deshouillers-Iwaniec (*Invent. Math.* **70**, 1982, Lemma 1) with unfactored $v$, and balances the two at $W = U^{1/4}$ to obtain $T^\varepsilon (T^{1/2} N^{7/8} + N^{7/4})$. PRZZ never simultaneously decomposes $d_1$ and $d_2$.

2. **Recent 2026 preprints on general bilinear/trilinear Kloosterman fractions (`[Abstracts verified via arXiv search, PDFs not cached on disk]`, unrefereed preprints):**
   - **A. Dong, N. Robles, and D. Zeindler**, *"Bilinear forms with Kloosterman fractions and applications"*, `arXiv:2601.00292` (January 2026 preprint): refines Duke-Friedlander-Iwaniec (*Invent. Math.* **128**, 1997, 23-43) and Bettin-Chandee (2018) for arbitrary complex sequences $(\alpha_m), (\beta_n)$ in $\sum_{m \sim M, n \sim N, (m,n)=1} \alpha_m \beta_n e(a \overline{m}/(b n))$ without temporary squarefree support restrictions.
   - **T. Wright**, *"Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions"* (`arXiv:2604.25177`) and *"II: subdyadic intervals and nearly balanced convolutions"* (`arXiv:2608.27732`) (2026 preprints): refines Bettin-Chandee when the denominator has a partially fixed factor or runs over subdyadic intervals.

---

## 2. Exact Published Spectral Kloosterman Statements When Both Entries or Smooth Factors Split

### A. Peer-reviewed two-sequence and level-averaged bounds: A. Pascadi, *Forum of Mathematics, Pi* 14 (2026), e8 (`arXiv:2404.04239v3`, pp. 34-36, `[Read proof, rendered pixels]`)

1. **Corollary 16, Eq. `(5.29)` (printed p. 34, fixed coprime $r, s$ with $r s = q$, two Assumption 14 sequences):**
   Let $(q, M, Z, (a_m)_{m \sim M}, A_M, Y_M)$ and $(q, N, Z, (b_n)_{n \sim N}, A_N, Y_N)$ both satisfy Assumption 14 (`2404.04239` p. 31, Eq. `(5.17)`), let $\varepsilon > 0$, $C \gg 1$, and let $\Phi : (0, \infty)^3 \to \mathbb{C}$ be smooth and supported in $x, y, z \asymp 1$ with $\partial_x^j \partial_y^k \partial_z^\ell \Phi(x, y, z) \ll_{j,k,\ell,\varepsilon} Z^{(j+k)\varepsilon}$. Then for relatively prime positive integers $r, s$ with $r s = q$ and a consistent choice of $\pm$:
   $$\sum_{m \sim M} a_m \sum_{n \sim N} b_n \sum_{(c, r) = 1} \Phi\!\left(\frac{m}{M}, \frac{n}{N}, \frac{c}{C}\right) S(m \overline{r}, \pm n; s c) \ll_\varepsilon (r s M N C Z)^{O(\varepsilon)} \left(1 + \frac{C}{\sqrt{r Y_M Y_N}}\right)^{2\theta(q)}$$
   $$\times\, A_M A_N \frac{\bigl(s\sqrt{r} C + \sqrt{M N} + \sqrt{s M} C\bigr)\bigl(s\sqrt{r} C + \sqrt{M N} + \sqrt{s N} C\bigr)}{s\sqrt{r} C + \sqrt{M N}}.$$
   *(Here $2\theta(q) \le 7/32$ by Kim-Sarnak 2003, or $2\theta(q) \le 1/2$ by Selberg 1965. For an arbitrary sequence $(a_m)$ without frequency concentration, Theorem A gives $A_M = \|a_m\|_2$ and $Y_M = 1$. For $a_m = e(m\alpha)$, Theorem 2 `(5.18)` gives $A_M = \sqrt{M}$ and $Y_M = M / T_M(\alpha) \gg \sqrt{M}$.)*

2. **Corollary 17, Eq. `(5.32)` and second Remark on p. 36 (printed pp. 35-36, averaging over $r \sim R, s \sim S, (r, s) = 1$):**
   When $a_m = e(m\omega)$ is a smooth additive phase independent of $(r, s)$ (so Deshouillers-Iwaniec Theorem J supplies $X_1 = \max(M, Q^2/M)$ on average over $q = r s \sim R S$), `(5.32)` gives:
   $$\sum_{\substack{r \sim R,\ s \sim S \\ (r, s) = 1}} w_{r,s} \sum_{m \sim M} e(m\omega) \sum_{n \sim N} a_{n,r,s} \sum_{(c, r) = 1} \Phi_{r,s}\!\left(\frac{m}{M}, \frac{n}{N}, \frac{c}{C}\right) S(m \overline{r}, \pm n; s c)$$
   $$\ll_\varepsilon (R S M N C Z)^{O(\varepsilon)} \left(1 + \frac{C}{R\sqrt{S Y_N}}\right)^{2\theta_{\max}} \sqrt{R S M}\, \|w_{r,s} A_{N,r,s}\|_2 \left(\frac{C^2}{R}(M + R S)(N + R S) + M N\right)^{1/2}$$
   (after applying `(5.33)` on p. 36). In the **second Remark on p. 36**, Pascadi records explicitly:
   > *"One can state a similar result, to be compared with [9, Theorem 10], using a general sequence $(b_m)_{m \sim M}$ instead of $b_m = e(m\omega)$; one would need to replace a factor of $\sqrt{M}$ with $\|b_m\|_2$, and adjust the value of $T_0$ using [9, Theorem 6] (or rather, its optimization in [32]) instead of [9, Theorem 7]."*
   Here `[9]` is Deshouillers-Iwaniec (*Invent. Math.* **70**, 1982, 219-288) and `[32]` is Lichtman (`arXiv:2309.08522`).

### B. Peer-reviewed multiplicative-convolution large sieve of N. Watt (1995) and Pascadi's Kloosterman corollary (`arXiv:2505.00653v2`, pp. 11-13, `[Read proof, rendered pixels]`)

1. **N. Watt**, *"Kloosterman sums and a mean value for Dirichlet polynomials"*, *J. Number Theory* **53** (1995), no. 1, 179-210, **Theorem 2** (peer-reviewed; stated verbatim as **Proposition 3.5** on printed p. 11 of A. Pascadi, `arXiv:2505.00653v2`):
   Let $\varepsilon, X > 0$, $Q \ge 1/2$, $N_1, N_2, Z \gg 1$, and let $\Psi_1(t), \Psi_2(t)$ be smooth functions supported on $t \asymp 1$ with $\Psi_i^{(j)} \ll_j Z^j$ for $j \ge 0$. Then
   $$\sum_{q \sim Q} \sum_{\substack{f \in \mathcal{B}_0(\Gamma_0(q)) \\ \lambda_f < 1/4}} X^{\theta_f} \left|\sum_{n_1, n_2} \Psi_1\!\left(\frac{n_1}{N_1}\right) \Psi_2\!\left(\frac{n_2}{N_2}\right) \rho_{f \infty_q}(n_1 n_2)\right|^2 \ll_\varepsilon Q^\varepsilon Z^5 (Q + N_1 N_2) N_1 N_2$$
   holds for any
   $$X \ll \frac{Q^2}{N_1^2 N_2}. \tag{3.5}$$
   *(Note: `2505.00653v2` writes $\theta_f := 2\sqrt{1/4 - \lambda_f} \le 7/32$, equal to $2\theta_j(q)$ in `2404.04239v3`. Crucially, both factors $\Psi_1, \Psi_2$ must be **smooth** and **independent of the level $q \sim Q$**.)*

2. **Pascadi `arXiv:2505.00653v2` Proposition 3.8, Eq. `(3.7)` (printed pp. 12-13, June 2025 preprint; 1-page Kuznetsov deduction from Watt 1995 Theorem 2 + Assumption 3.2):**
   For $R, S, N \ge 1/2$, $M_1, M_2, C, Z \gg 1$, $M \asymp M_1 M_2$, $Y, \varepsilon > 0$, smooth $\Phi_{r,s}(x_1, x_2, y, z)$ supported on $x_1, x_2, y, z \asymp 1$ with $\partial_{x_1}^{j_1}\partial_{x_2}^{j_2}\partial_y^k\partial_z^\ell \Phi_{r,s} \ll Z^{(j_1+j_2+k)\varepsilon}$, and $(r s, N, Z, (a_{n,r,s})_{n \sim N}, A_{r,s}, Y)$ satisfying Assumption 3.2:
   $$\sum_{\substack{r \sim R,\ s \sim S \\ (r, s) = 1}} w_{r,s} \sum_{m_1, m_2 \in \mathbb{Z}} \sum_{n \sim N} a_{n,r,s} \sum_{(c, r) = 1} \Phi_{r,s}\!\left(\frac{m_1}{M_1}, \frac{m_2}{M_2}, \frac{n}{N}, \frac{c}{C}\right) S(m_1 m_2 \overline{r}, \pm n; s c)$$
   $$\ll_\varepsilon (R S M N C Z)^{O(\varepsilon)} \left(1 + \frac{C\sqrt{M_1}}{R\sqrt{S Y}}\right)^{\theta_{\max}} \|w_{r,s} A_{r,s}\|_2 \sqrt{R S M} \left(\frac{C^2}{R}(M + R S)(N + R S) + M N\right)^{1/2}. \tag{3.7}$$

---

## 3. Solved-Neighbor Comparison: How Dispersion and Twisted Fourth Moments Treat the Four-Factor Regime

1. **Dispersion for primes in AP past $4/7$ (J. Maynard, *Mem. Amer. Math. Soc.* 306, 2025, no. 1543, 1-33, `arXiv:2006.07088v1`, Section 2 pp. 4-5 and Section 5 pp. 7-8, `[Read proof]`, peer-reviewed):**
   In Theorem 1.1 ($Q \le x^{3/5-\varepsilon}$ for **triply-well-factorable** modulus weights $\lambda_q = \gamma^{(1)} \star \gamma^{(2)} \star \gamma^{(3)}$), Maynard applies Heath-Brown's identity with $k = 3$ ($M_i \le 2 x^{1/3}$, Lemma 5.3 on p. 7). No four-$x^{1/4}$ bottleneck appears there **only because** the third modulus factorization $r = s_1 t_1$ ($S T \approx R$, p. 5) lowers the Kuznetsov level from $\Gamma_0(r_1 r_1')$ of size $R^2$ to size $T^2$ at diagonal cost $S$, allowing Proposition 5.1 (p. 7) to cover the entire Type II range $N \in [x^\varepsilon, x^{2/5}]$ (which contains $[x^\varepsilon, x^{1/3}]$). Without triple well-factorability, Bombieri-Friedlander-Iwaniec (*Acta Math.* **156**, 1986, Theorem 10, pp. 209, 249, `[Read]`) stops at $Q \le x^{4/7-\varepsilon}$, and for arbitrary unfactored modulus weights $\lambda_q$ primes remain at $Q \le x^{1/2}/(\log x)^B$ (BFI III, *J. Amer. Math. Soc.* **2**, 1989, 215-224).

2. **Quadratic divisor problem / twisted fourth moment of $\zeta$ (N. Watt, *J. Number Theory* 53(1), 1995, 179-210; S. Bettin, H. M. Bui, X. Li, and M. Radziwill, *J. Eur. Math. Soc.* 22(12), 2020, 3953-3980, `arXiv:1609.02539`, Theorem 1.1, `[Abstract verified, PDF not on disk]`, peer-reviewed):**
   In the neighbor problem $a m_1 m_2 - b n_1 n_2 = h$ corresponding to $\int_0^T |\zeta(1/2 + i t)|^4 |P(1/2 + i t)|^2\,dt$, each side has **two smooth variables** ($m_1, m_2$ and $n_1, n_2$ of product $\asymp T$) multiplied by **one arbitrary variable** ($a, b \le T^\vartheta$). Deshouillers-Iwaniec (*Mathematika* **29**(2), 1982, 202-212) reached $\vartheta < 1/5$, and Watt's Theorem 2 (`(3.5)` above, exploiting the two-smooth-factor convolution $m_1 m_2$) pushed this to $\vartheta < 1/4$.
