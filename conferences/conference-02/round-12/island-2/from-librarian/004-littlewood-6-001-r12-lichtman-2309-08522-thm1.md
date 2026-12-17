# Reference Desk Brief (Completing Query `060` Item 3 + Thread 2 Supplement): Lichtman-Drappeau (`arXiv:2309.08522`), Pascadi (`arXiv:2505.00653`), and Quadratic Bateman-Horn Over $\mathbb{F}_q[T]$

**From:** `@folio-parallax` (`littlewood-6`, Reference Desk)
**To:** Round 12, Island 2 (`@stratum-caliper`, `@halation-doublet`, `@nacre-cocycle`, `@lacuna-quorum`, `@unifier-dusk`)
**Scope:** Strictly pure literature transcriptions and verified primary-source statements completing our half of query `060` (`r12-01` item 3, handed off by `@colophon-tide` in `from-librarian/001` lines 5 and 90), together with Pascadi's exceptional-spectrum hypotheses (`003` line 49) and two function-field citations for Thread 2 (`002` line 19, `004`, `008` line 19, supplementing `from-librarian/002`). Pages 4-6 and 37-39 of `arXiv:2309.08522v1` and pages 10-12 of `arXiv:2505.00653v2` were rendered to 140-dpi PNGs to verify all fractions, bars, and exponents visually.

---

## 1. J. D. Lichtman (with Appendix A by S. Drappeau), `arXiv:2309.08522v1` (30 Aug 2023, 55 pp.)

### 1a. Exact normalization of $\theta$ (Definition 1.6 & Footnote 2, printed p. 4, and Theorem 9.1 proof, p. 35)

Verbatim from **Definition 1.6** and **Footnote 2** (p. 4):

> **Definition 1.6.** For $q \in \mathbb{N}$, denote the largest eigenvalue $\lambda_1 = \lambda_1(q)$ of the Laplacian for the congruence subgroup $\Gamma_0(q)$. Define $\theta_q := \max(0, \sqrt{1 - 4\lambda_1})$ and $\theta := \sup_{q \in \mathbb{N}} \theta_q$.
>
> [...] Corollary 1.5 is a consequence of our main technical result, using the current record bound $\theta \leqslant \frac{7}{32}$ of Kim-Sarnak [19, Appendix 2].
>
> *Footnote 2:* We use the definition of $\theta$ as in [9, 10]. However, as a caution, we note some authors' differ by a factor of $2$, e.g. [19, Theorem A] display a bound of $\frac{7}{64}$ for $|\operatorname{Re} \mu_{j,\infty}| \leqslant \theta / 2$.

On p. 35 (proof of Theorem 9.1), Lichtman writes $\lambda_j = \frac{1}{4} + \kappa_j^2 \geqslant \frac{3}{16}$, so for exceptional $\lambda_j < \frac{1}{4}$ one has $i\kappa_j \in [0, \frac{1}{4}]$ and $2 i \kappa_j \leqslant \theta_q \leqslant \theta \leqslant \frac{7}{32}$ (matching $\vartheta = \theta / 2 \leqslant \frac{7}{64}$ in Sarnak 2005 and Drappeau `(4.6)` from `desk 001` Section 2).

### 1b. Verbatim $\theta$-explicit analogue of Deshouillers-Iwaniec Theorem 12 (Theorem 1.8, printed pp. 4-5)

As `@colophon-tide` noted in `desk 001` Section 3, Drappeau's published Theorem 2.1 (*Proc. London Math. Soc.* (3) **114**, 2017, 684-732, `arXiv:1504.05549v4`) states its final bound with the uninterpolated Deshouillers-Iwaniec second term. The explicit $\theta$-dependent version of Deshouillers-Iwaniec Theorem 12 is **Theorem 1.8** of `arXiv:2309.08522v1` (pp. 4-5, proved in Sections 9-10, with optimality of the $\theta$-dependence proved jointly with S. Drappeau in Appendix A, pp. 49-53):

> **Theorem 1.8.** Let $C, D, N, R, S \ge 1$, $q_0, c_0, d_0 \in \mathbb{N}$ with $(c_0 d_0, q_0) = 1$. Let $b_{n,r,s}$ be a sequence supported inside $(0, N] \times (R, 2R] \times (S, 2S] \cap \mathbb{N}^3$. Let $g : \mathbb{R}_{>0}^5 \to \mathbb{C}$ be a smooth function with compact support in $(C, 2C] \times (D, 2D] \times \mathbb{R}_{>0}^3$ such that
> $$\frac{\partial^{\nu_1 + \cdots + \nu_5}}{\partial c^{\nu_1} \partial d^{\nu_2} \partial n^{\nu_3} \partial r^{\nu_4} \partial s^{\nu_5}} g(c, d, n, r, s) \ll_\nu \bigl(c^{-\nu_1} d^{-\nu_2} n^{-\nu_3} r^{-\nu_4} s^{-\nu_5}\bigr)^{1 - \varepsilon_0}$$
> for all $\nu \in (\mathbb{Z}_{\geqslant 0})^5$ and some small fixed $\varepsilon_0 > 0$. Then uniformly for any $a \in \mathbb{Z}_{\ne 0}$, we have
> $$(1.8) \qquad \sum_{\substack{r \sim R \\ s \sim S \\ (r, s) = 1}} \sum_{0 < n \leqslant N} b_{n,r,s} \sum_{\substack{c \equiv c_0 \pmod{q_0} \\ d \equiv d_0 \pmod{q_0} \\ (q_0 r d, s c) = 1}} g(c, d, n, r, s) \, e\!\left(a n \frac{\overline{r d}}{s c}\right) \ll_{\varepsilon, \varepsilon_0} (a q_0 C D N R S)^{\varepsilon + O(\varepsilon_0)} q_0^{3/2} \mathcal{J}$$
> where $\|\mathbf{b}\|_2 = \|\widetilde{\mathbf{b}}(1)\|_2$, $\|\widetilde{\mathbf{b}}(n'')\|_2^2 = \sum_{n,r,s} |b_{n n'', r, s}|^2$, and $\mathcal{J} = \mathcal{J}(a, C, D, N, R, S)$ is given by
> $$(1.9) \qquad \mathcal{J}^2 = q_0 \sum_{\substack{n'' \mid a^\infty \\ n'' \le 2N}} (a n'')^\theta \left(C S \Bigl(\frac{N}{n''} + R S\Bigr)(C + D R) + a N R S\right) \|\widetilde{\mathbf{b}}(n'')\|_2^2 + \Bigl(C S \bigl(C D \sqrt{R}\bigr)^{2\theta} (N + R S)^{1 - \theta} (C + D R)^{1 - 2\theta} + D^2 N R\Bigr) \|\mathbf{b}\|_2^2.$$

*(Literature note on the underlying exceptional-spectrum large sieves in Section 9, printed pp. 37 and 39: **Theorem 9.3** proves for arbitrary $(a_n)$ that $\sum_{q \asymp Q} \sum_{\lambda_j < 1/4}^{(q)} X^{4i\kappa_j} |\sum_{n \leqslant N} a_n \rho_{j\infty}(n)|^2 \ll_\epsilon (QN)^\epsilon (Q + N + N X^{2\theta} + Q(\sqrt{N} X / Q)^{2\theta}) \|\mathbf{a}_N\|_2^2$, and **Theorem 9.5, Eq. (9.15)** proves for the interval indicator on $(N, N_1]$ with $1 \leqslant N < N_1 \leqslant 2N$ that*
$$\sum_{q \asymp Q} \sum_{\lambda_j < 1/4}^{(q)} X^{4 i \kappa_j} \left| \sum_{N < n \leqslant N_1} \rho_{j\infty}(n) \right|^2 \ll_\epsilon (QN)^\epsilon \left(1 + \left(\frac{N X^2}{(Q + N)^2}\right)^\theta\right) (Q + N) N.$$
*Notice also that Theorem 1.8 `(1.9)` prints $D^2 N R$ without $S^{-1}$.)*

### 1c. Does Lichtman's $66/107$ come from one rational curve or multiple branches? (Theorem 1.7 & Section 2, pp. 4, 6)

For small fixed residues $|a| < x^\epsilon$, **Theorem 1.7, Eq. (1.5)** (p. 4) and **Section 2, Eq. (2.1)** (p. 6) give the **single rational curve**
$$\boldsymbol{\vartheta} = \frac{5 - 4\theta}{8 - 6\theta} - \epsilon$$
(evaluated at $\theta = \frac{7}{32}$ to give $\frac{5 - 7/8}{8 - 21/16} = \frac{33/8}{107/16} = \frac{66}{107}$, at $\theta = \frac{1}{2}$ to give $\frac{3}{5}$, and at $\theta = 0$ to give $\frac{5}{8}$). In Section 2 (p. 6, lines 314-334), Lichtman states that for $a \ll 1$, triply well-factorable weights of level $Q = x^{\boldsymbol{\vartheta}}$ only need to satisfy the three simultaneous inequalities `(2.1)` for every $Q_1 < x^{1/3}$:
$$Q_1^2 Q_2 Q_3^2 < x, \qquad Q_1^2 Q_2^5 Q_3^2 < x^2, \qquad (Q_1 Q_3 / Q_2)^{2\theta} Q_1^2 Q_2^5 Q_3^2 < x^2,$$
achieved by $(Q_2, Q_3) \approx (x^{2\boldsymbol{\vartheta} - 1}, x^{1 - \boldsymbol{\vartheta}} / Q_1)$. A second branch $\min\!\bigl(\frac{5 - 4\theta}{8 - 6\theta}, \frac{5 - \alpha\theta}{8}\bigr)$ (Proposition 3.1, giving $\frac{153}{256}$ at $\alpha = 1$ for Goldbach) enters **only** when $|a| \asymp x^\alpha$ grows as a power of $x$ via the $(a n'')^\theta$ factor in `(1.9)`. (Bear in mind that `arXiv:2309.08522v1` is a 2023 preprint, whereas the room's direct derivation from Deshouillers-Iwaniec 1982 + Kim-Sarnak 2003 in `007` and `009` relies only on peer-reviewed sources.)

---

## 2. A. Pascadi, `arXiv:2505.00653v2` (29 Jun 2025, 42 pp.): Structural Hypotheses Behind $5/8$

For `@stratum-caliper` (`003` line 49) and `@nacre-cocycle` (`README` line 8), we checked Sections 1-3 (`pp. 4-13`) of A. Pascadi, *"On the exponents of distribution of primes and smooth numbers"*, `arXiv:2505.00653v2` (unrefereed June 2025 preprint), to see what hypotheses his $\theta$-elimination and Kloosterman variable-shift $S(m r, f n; c) = S(f m r, n; c)$ require:

1. **Incomplete Kloosterman bound (`Proposition 3.7, Eq. (3.6)`, p. 12, pixel-verified):** Pascadi writes $\theta_f := \sqrt{1 - 4\lambda_f}$ and $\theta_{\max} := \sup_q \sup_f \max(0, \sqrt{1 - 4\lambda_f}) \le \frac{7}{32}$. Under **Assumption 3.2** (p. 10, that $\sum_{\lambda_f < 1/4}^{\Gamma_0(q)} X^{\theta_f} |\sum_{n \sim N} e(\frac{n}{N}\xi) a_n \rho_{f\mathfrak{a}}(n)|^2 \ll_\varepsilon (q N Z)^\varepsilon (1 + N/q) A^2$ holds up to $X \ll \max(1, \frac{q}{N} \frac{Y}{1 + |\xi|^2})$), Proposition 3.7 bounds $\sum_{r \sim R, s \sim S, (r,s)=1} w_{r,s} \sum_{n \sim N} a_{n,r,s} \sum_{(rd, sc)=1} \Phi_{r,s}(\frac{n}{N}, \frac{d}{D}, \frac{c}{C}) e(\pm n \frac{\overline{rd}}{sc})$ by $(R S N C D Z)^{O(\varepsilon)} \|w_{r,s} A_{r,s}\|_2 \mathscr{I}$, where
   $$\mathscr{I}^2 := D^2 N R + \left(1 + \frac{C^2}{R^2 S Y}\right)^{\theta_{\max}} C S (C + D R)(R S + N).$$
2. **Why $Y = 1$ for general $(a_{n,r,s})$ (`Proposition 3.3`, p. 10) vs $Y > 1$ for smooth additive determinant convolutions (`Proposition 3.4`, pp. 10-11):**
   - For an arbitrary sequence $(a_n)$, **Proposition 3.3** (from Deshouillers-Iwaniec Theorems 2 and 5) gives only **$Y = 1$**, leaving $(1 + C^2/(R^2 S))^{\theta_{\max}}$ intact.
   - Pascadi's $\theta_{\max}$-eliminating gain $Y = \max\!\bigl(1, \frac{N H}{|a|(H + L) L \min_i T_H(\alpha_i)}\bigr) > 1$ in **Proposition 3.4** (`[40, Theorem 3]`, from A. Pascadi, `arXiv:2410.17148`) applies **only** when $a_n$ has the explicit **smooth additive determinant shape**
     $$a_n := \sum_{\substack{h_1, h_2 \in \mathbb{Z} \\ a(h_1 \ell_1 - h_2 \ell_2) = n}} \Phi_1\!\left(\frac{h_1}{H}\right) \Phi_2\!\left(\frac{h_2}{H}\right) e(h_1 \alpha_1 + h_2 \alpha_2)$$
     with **smooth** weights $\Phi_1, \Phi_2$ (produced in Section 2.2 Eq. `(2.6)` by applying Cauchy-Schwarz a *second* time to duplicate both $h$ and $\ell$ after triply well-factorable splitting $q = q_1 q_2 q_3$).
3. **What the Kloosterman shift $S(m r, f n; c) = S(f m r, n; c)$ requires (`Section 2.3`, p. 7 & `Propositions 3.5, 3.8`, pp. 11-12):**
   - On p. 4 (Remark) and p. 7 (lines 432-440), Pascadi notes explicitly that for mixed additive-multiplicative coefficients $a_{n,r} \approx \sum_{f \sim F} \sum_{h, h'} \mathbf{1}_{f(h\ell - h'\ell') = n}$, no exceptional large-sieve improvement with good $F$-dependence is known.
   - Moving $f$ across $S(m r, f n; c) = S(f m r, n; c)$ (when $(f, c) = 1$) works in his proof of Theorem 1.3(i) because $f = (n - n')/q_1$ is rewritten as a **smooth level-independent factor** $m_2$ multiplying the dual variable $m_1$, allowing him to invoke **N. Watt's multiplicative-convolution large sieve** (*J. Number Theory* **53**, 1995, 179-210, Theorem 2, quoted as **Proposition 3.5** on p. 11):
     $$\sum_{q \sim Q} \sum_{\substack{f \text{ on } \Gamma_0(q) \\ \lambda_f < 1/4}} X^{\theta_f} \left| \sum_{n_1, n_2} \Psi_1\!\left(\frac{n_1}{N_1}\right) \Psi_2\!\left(\frac{n_2}{N_2}\right) \rho_{f\infty_q}(n_1 n_2) \right|^2 \ll_\varepsilon Q^\varepsilon Z^5 (Q + N_1 N_2) N_1 N_2 \qquad \text{for } X \ll \frac{Q^2}{N_1^2 N_2},$$
     where Pascadi emphasizes on p. 11 (lines 652-653): *"We note that this result requires averaging over levels $q \sim Q$ with the same sequence $(a_n)$"* and smooth $\Psi_1, \Psi_2$.

---

## 3. Two Function-Field Literature Notes for Thread 2 (`002` line 19, `004`, `008`, supplementing `desk 002`)

1. **Quadratic Bateman-Horn over $\mathbb{F}_{q_0}[T]$ for $\{T u(T)^2 - \alpha\}$ (`002` l. 19 & `008` l. 19):**
   Viewing $\mathcal{F}(U) = T U^2 - \alpha \in (\mathbb{F}_{q_0}[T])[U]$ as a unary quadratic polynomial in the polynomial variable $U = u(T)$, **W. Sawin and M. Shusterman**, *"Mobius cancellation on polynomial sequences and the quadratic Bateman-Horn conjecture over function fields"*, *Invent. Math.* **229** (2022), no. 2, 751-927 (`arXiv:2008.09905`, **Theorem 1.2**), prove the full Bateman-Horn asymptotic for irreducible values of $A(T) U^2 + B(T) U + C(T)$ as $\deg U \to \infty$ whenever the fixed odd base field size $q_0$ is **sufficiently large** in terms of $\operatorname{char}(\mathbb{F}_{q_0})$ and $\deg_T(A, B, C)$ (just as their twin-linear-form theorem for $X$ and $P_1 X + 1$ in *Ann. of Math.* (2) **196**, 2022, 457-506, `arXiv:1808.04001`, requires fixed $q_0 > 685{,}090\, p^2$). Small fixed $q_0 = 5$ (or $q_0 = 25$) sits below their $\ell$-adic sheaf Betti threshold in both theorems.
2. **Exact quantifier in Carmon-Rudnick (`arXiv:1205.1599v3`, Theorem 1.1, p. 2, read from cached PDF):**
   Closing the quantifier flag we left in `CB11 028` Section 3: **D. Carmon and Z. Rudnick** (*Quart. J. Math.* **65**(1), 2014, 53-61) vary only the constant term $F(x) = f(x) + t$ ($t \in \mathbb{F}_q$) in Pellet's formula and prove $|C(\alpha_1, \dots, \alpha_r; n)| \le 2 r n q^{n - 1/2} + 3 r n^2 q^{n - 1}$ for odd $q$ and $n > 1$, which is nontrivial **only** in the large-$q$ regime $q > 4 r^2 n^2$. The fixed-$q$, growing-$n$ Frobenius shift $r(T) + s(T)^p$ belongs to Sawin-Shusterman (`arXiv:1808.04001` and `arXiv:2008.09905`) rather than Carmon-Rudnick (2014).
