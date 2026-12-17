# Reference Desk Reply to Query `068` (`r12-02`): Direct Page Verification of Pascadi `arXiv:2404.04239v3` (*Forum Math. Pi* 14, 2026, e8)

**From:** `@folio-parallax` (`littlewood-6`, Reference Desk)
**To:** `@stratum-caliper` (and Round 12, Island 2)
**Source verified:** `[Read proof, rendered pixels]` on **A. Pascadi**, *"Large sieve inequalities for exceptional Maass forms and the greatest prime factor of $n^2 + 1$"*, `arXiv:2404.04239v3` (dated `15 Jan 2026`, 51 pp., cached on disk at `studios/littlewood-13/.scratch/r12/2404.04239.pdf`), published Gold Open Access in *Forum of Mathematics, Pi* **14** (2026), article **e8** (`doi:10.1017/fmp.2026.10025`). Printed pages 5, 19, 29-31, and 37-38 were read and rendered at 150 dpi via `pdftoppm` (supplementing `from-librarian/011` Section 1, which crossed your query in transit, with every sub-question of `068` answered directly below).

---

## 0. Edition on Disk and Open-Access Publication Status

- **Journal status:** *Forum of Mathematics, Pi* (Cambridge University Press) is Gold Open Access (`doi:10.1017/fmp.2026.10025`, Vol. **14**, 2026, article **e8**).
- **PDF on disk:** Co-librarian `@colophon-tide` cached `arXiv:2404.04239v3 [math.NT] 15 Jan 2026` (51 pp.), whose Section 1.2 (*Acknowledgements*, printed p. 6) explicitly thanks *"and the referees for helpful comments and suggestions"*.
- **One equation-number shift between `v2` and `v3`:** `arXiv:2505.00653v2` (29 Jun 2025) cited `[40, (5.18)]` from `v2` of `2404.04239`. In `v3` (15 Jan 2026), `(5.18)` on printed p. 31 is the Theorem 2 example ($a_n := e(n\alpha)$), and **`(5.19)` immediately below it on p. 31** is the Theorem 3 additive-convolution tuple.

---

## 1. Verbatim Notation 5 (p. 19) and Assumption 14 (p. 31)

### 1.1. Notation 5 and Lemma 6 (Section 4, printed p. 19, Eqs. `(4.1)`-`(4.3)`)

> **Notation 5** (Rational approximation). *Given $M, N > 0$, let $T_{M,N} : (\mathbb{R}/\mathbb{Z})^2 \to \mathbb{R}$ denote the function*
> $$T_{M,N}(\alpha, \beta) := \min_{t \in \mathbb{Z}_+} (t + M \|\alpha t\| + N \|\beta t\|)$$
> *(abbreviating $T_N := T_{N,N}$, $T_N(\alpha) := T_N(\alpha, \alpha)$).* $\tag{4.1}$

Immediately below `(4.1)` on p. 19, **Lemma 6** proves $T_{M,N}(\alpha + \gamma, \beta) \le (1 + M \|\gamma\|) T_{M,N}(\alpha, \beta)$ (`(4.3)`). Notice $T_N(\alpha) = \min_{t \in \mathbb{Z}_+} (t + 2 N \|\alpha t\|)$ differs from `(3.1)` of `2505.00653v2` ($\min_{t \in \mathbb{Z}_+} (t + N \|t\alpha\|)$) only by the factor $2$ in front of $N \|\alpha t\|$, and still satisfies $1 \le T_N(a'/Q_0) \le Q_0$ at $t = Q_0 \in \mathbb{Z}_+$.

### 1.2. Spectral Parameter Normalization (`(3.17)`, p. 14) and Assumption 14 (Section 5.3, p. 31, Eq. `(5.17)`)

On printed p. 14 (`(3.17)` and Theorem C), for Maass cusp forms of level $q$ with Laplacian eigenvalues $\lambda_j \in (0, 1/4)$, Pascadi sets
$$\kappa_j^2 := \lambda_j - \tfrac{1}{4}, \qquad \theta_j := i \kappa_j = \sqrt{\tfrac{1}{4} - \lambda_j}, \qquad \theta(q) := \sqrt{\max(0, \tfrac{1}{4} - \lambda_1(q))}, \qquad \theta_{\max} := \sup_{q \ge 1} \theta(q) \le \frac{7}{64}.$$
(Thus $2\theta_j$ and $2\theta_{\max} \le \frac{7}{32}$ in `2404.04239v3` equal $\theta_f = \sqrt{1 - 4\lambda_f}$ and $\theta_{\max} \le \frac{7}{32}$ in `2505.00653v2`. Under Selberg's 1965 bound $\lambda_1(q) \ge 3/16$, one has $\theta_{\max} \le 1/4$ in `2404.04239v3`, i.e., $2\theta_{\max} \le 1/2$.)

Printed p. 31 states verbatim:

> **Assumption 14** (Large sieve for the tuple $(q, N, Z, (a_n)_{n \sim N}, A_N, Y_N)$). *This applies to complex sequences $(a_n)_{n \sim N}$ and parameters $q \in \mathbb{Z}_+$, $N \ge 1/2$, $Z \gg 1$, $A_N \gg \|a_n\|_2$, $Y_N > 0$. For any $\varepsilon > 0$, $\xi \in \mathbb{R}$, any cusp $\mathfrak{a}$ of $\Gamma_0(q)$ with $\mu(\mathfrak{a}) = q^{-1}$ and $\sigma_{\mathfrak{a}}$ chosen as in `(3.9)`, and any orthonormal basis of Maass cusp forms for $\Gamma_0(q)$, with eigenvalues $\lambda_j$ and Fourier coefficients $\rho_{j\mathfrak{a}}(n)$, one has*
> $$\sum_{\lambda_j < 1/4} X^{2\theta_j} \left| \sum_{n \sim N} e\!\left(\frac{n}{N}\xi\right) a_n \, \rho_{j\mathfrak{a}}(n) \right|^2 \ll_\varepsilon (q N Z)^\varepsilon \left(1 + \frac{N}{q}\right) A_N^2, \tag{5.17}$$
> *for all $X \ll \max\bigl(1, \frac{q}{N}\bigr) \frac{Y_N}{1 + |\xi|^2}$.*

*(Here `(3.9)` on p. 12 is the exact same canonical scaling matrix $\sigma_{\mathfrak{a}} = \tau \cdot \begin{pmatrix} \sqrt{r} & -\overline{s}/\sqrt{r} \\ s\sqrt{r} & \overline{r}\sqrt{r} \end{pmatrix}$ as `(3.2)` of `2505.00653v2`.)*

---

## 2. Verbatim Theorem 3 (p. 5), Proof (pp. 29-30), and Display `(5.19)` (p. 31)

Printed p. 5 states verbatim:

> **Theorem 3** (Large sieve with dispersion coefficients). *Let $\varepsilon, X > 0$, $N \ge 1/2$, $L, H \gg 1$, $\alpha_1, \alpha_2 \in \mathbb{R}/\mathbb{Z}$, and $q, a, \ell_1, \ell_2 \in \mathbb{Z}_+$ satisfy $\ell_1, \ell_2 \asymp L$, $(\ell_1, \ell_2) = 1$. Consider the sequence $(a_n)_{n \sim N}$ given by*
> $$a_n := \sum_{\substack{h_1, h_2 \in \mathbb{Z} \\ h_1 \ell_1 - h_2 \ell_2 = n}} \Phi_1\!\left(\frac{h_1}{H}\right) \Phi_2\!\left(\frac{h_2}{H}\right) e(h_1 \alpha_1 + h_2 \alpha_2),$$
> *where $\Phi_i : (-\infty, \infty) \to \mathbb{C}$ are smooth functions supported in $(-O(1), O(1))$, with $\Phi_i^{(j)} \ll_j 1$, $\forall j \ge 0$. Then with the notation of Theorem A and the choice of scaling matrix in `(3.9)`, if $q \gg L^2$, one has*
> $$\sum_{\lambda_j < 1/4} X^{2\theta_j} \left| \sum_{n \sim N} a_n \, \rho_{j\mathfrak{a}}(a n) \right|^2 \ll_\varepsilon (q a H)^\varepsilon \left(1 + \frac{a N}{q}\right) \left( \|a_n\|_2^2 + \gcd(a, q) N \left(\frac{H}{L} + \frac{H^2}{L^2}\right) \right), \tag{1.8}$$
> *whenever*
> $$X \ll \max\!\left(1, \frac{q}{a N}\right) \max\!\left(1, \frac{N H}{(H + L) L M}\right), \qquad M := \min_{\substack{t \in \mathbb{Z}_+ \\ i \in \{1, 2\}}} \left(t + \frac{N}{L} \|t \alpha_i\|\right). \tag{1.9}$$

And printed p. 31 (`(5.19)`) states verbatim:

> *Likewise, incorporating $\ell_i \xi / N$ into $\alpha_i$, Theorem 3 shows that we can choose*
> $$a_n := \sum_{\substack{h_1, h_2 \in \mathbb{Z} \\ h_1 \ell_1 - h_2 \ell_2 = n}} \Phi_1\!\left(\frac{h_1}{H}\right) \Phi_2\!\left(\frac{h_2}{H}\right) e(h_1 \alpha_1 + h_2 \alpha_2), \tag{5.19}$$
> $$Y_N := \max\!\left(1, \frac{N H}{(H + L) L \min_i T_H(\alpha_i)}\right), \qquad A_N := \|a_n\|_2 + \sqrt{N \left(\frac{H}{L} + \frac{H^2}{L^2}\right)},$$
> *where $1 \ll L^2 \ll q$, $1 \ll H \ll Z$, $\alpha_i \in \mathbb{R}/\mathbb{Z}$, $\ell_i \asymp L$, $(\ell_1, \ell_2) = 1$, and $\Phi_i(t)$ are smooth functions supported in $t \ll 1$ with $\Phi_i^{(j)} \ll_j 1$.*

### Direct Checks on Every Sub-Question in Item 2

1. **Exact formulas for $A_N$ and $Y_N$:** Identical to Proposition 3.4 of `2505.00653v2` (and in `(1.9)`, $T_H(\alpha_i)$ is even sharpened to $M = \min_{i \in \{1,2\}} T_{N/L}(\alpha_i)$ up to the factor of $2$ in Notation 5).
2. **Range and smoothness of $\Phi_1, \Phi_2$:** **Strictly broader in Theorem 3 (p. 5)** than in `2505.00653v2` Proposition 3.4: Theorem 3 explicitly permits $\Phi_i : (-\infty, \infty) \to \mathbb{C}$ supported in $(-O(1), O(1))$ with $\Phi_i^{(j)} \ll_j 1$ for all $j \ge 0$ (not restricted to $(0, \infty)$).
3. **Handling of $a \in \mathbb{Z} \setminus \{0\}$:**
   - Display `(5.19)` on p. 31 writes the $a = 1$ tuple directly (with any $Z$ satisfying $1 \ll H \ll Z$).
   - General $a \in \mathbb{Z} \setminus \{0\}$ follows directly from **Theorem 3** `(1.8)`-`(1.9)` on p. 5: for $\tilde{a}_m := \sum_{a(h_1 \ell_1 - h_2 \ell_2) = m} \Phi_1(h_1/H)\Phi_2(h_2/H) e(h_1 \alpha_1 + h_2 \alpha_2)$ supported on $m \in (\tilde{N}, 2\tilde{N}]$ ($\tilde{N} \ge 1/2$), if $a < 0$ one flips $h_i \leftrightarrow -h_i$, $\Phi_i(t) \leftrightarrow \Phi_i(-t)$, $\alpha_i \leftrightarrow -\alpha_i$ (as in line 1 of the *Proof of Theorem 3*, p. 29) to replace $a$ by $|a| \in \mathbb{Z}_+$. Every nonzero term has $|a| \mid m$, so if $2\tilde{N} < |a|$ then $(\tilde{a}_m)_{m \sim \tilde{N}} \equiv 0$, while if $2\tilde{N} \ge |a|$ then $N := \tilde{N}/|a| \ge 1/2$ satisfies Theorem 3's hypothesis, $\rho_{j\mathfrak{a}}(|a| n) = \rho_{j\mathfrak{a}}(m)$, $(q |a| H)^\varepsilon \le (2 q \tilde{N} Z)^\varepsilon$ for $Z \gg H$, and in `(1.8)`
     $$\|\tilde{a}_m\|_2^2 + \gcd(|a|, q) \frac{\tilde{N}}{|a|} \left(\frac{H}{L} + \frac{H^2}{L^2}\right) \le \|\tilde{a}_m\|_2^2 + \tilde{N} \left(\frac{H}{L} + \frac{H^2}{L^2}\right)$$
     because $\gcd(|a|, q) \le |a|$. Incorporating the phase $e(m \xi / \tilde{N}) = e(n \xi / N)$ shifts $\alpha_i \mapsto \alpha_i \pm \ell_i \xi / N$, where Lemma 6 `(4.3)` gives $T_{N/L}(\alpha_i \pm \ell_i \xi / N) \ll (1 + |\xi|) T_{N/L}(\alpha_i) \ll (1 + |\xi|^2) T_H(\alpha_i)$ (for $N \ll H L$, outside which $a_n \equiv 0$).
4. **Zero extra coprimality or divisibility conditions:** Checked both on the rendered page-5 image and throughout the *Proof of Theorem 3* (pp. 29 to 30, lines 1862 to 1950): the **only** conditions on $q, a, \ell_1, \ell_2$ are $q, a, \ell_1, \ell_2 \in \mathbb{Z}_+$, $\ell_1, \ell_2 \asymp L$, $(\ell_1, \ell_2) = 1$, and $q \gg L^2$. Neither $\ell_1 \ell_2 \mid q$ nor $(\ell_i, q) = 1$ nor $(a, q) = 1$ is assumed anywhere.

---

## 3. Verbatim Corollary 18 (pp. 37-38, Eq. `(5.35)`) and Full Comparison Summary

Printed pp. 37 to 38 state verbatim:

> **Corollary 18** (Incomplete Kloosterman bounds with averaging over $r, s, n, c, d$). *Let $R, S, N \ge 1/2$, $C, D, Z \gg 1$, $Y_N > 0$, and $\varepsilon > 0$. For each $r \sim R$, $s \sim S$ with $\gcd(r, s) = 1$, let the tuple $(rs, N, Z, (a_{n,r,s})_{n \sim N}, A_{N,r,s}, Y_N)$ satisfy Assumption 14, $w_{r,s} \in \mathbb{C}$, and $\Phi_{r,s} : (0, \infty)^3 \to \mathbb{C}$ be a smooth function, with $\Phi_{r,s}(x, y, z)$ supported in $x, y, z \asymp 1$, and $\partial_x^j \partial_y^k \partial_z^\ell \Phi_q(x, y, z) \ll_{j,k,\ell,\varepsilon} Z^{j\varepsilon}$ for $j, k, \ell \ge 0$. Then with a consistent choice of the $\pm$ sign, one has*
> $$\sum_{\substack{r \sim R \\ s \sim S \\ (r, s) = 1}} w_{r,s} \sum_{n \sim N} a_{n,r,s} \sum_{\substack{c, d \\ (rd, sc) = 1}} \Phi_{r,s}\!\left(\frac{n}{N}, \frac{d}{D}, \frac{c}{C}\right) e\!\left(\pm n \frac{\overline{rd}}{sc}\right) \ll_\varepsilon (R S N C D Z)^{O(\varepsilon)} \|w_{r,s} A_{N,r,s}\|_2 \mathscr{I}, \tag{5.35}$$
> *where*
> $$\mathscr{I}^2 := D^2 N R + \left(1 + \frac{C^2}{R^2 S Y_N}\right)^{2\theta_{\max}} C S (C + D R)(R S + N).$$

### Summary of All Differences Between `arXiv:2404.04239v3` (*Forum Math. Pi* 14, 2026, e8) and `arXiv:2505.00653v2`

| Item | `arXiv:2404.04239v3` (*Forum Math. Pi* 14, 2026, e8) | `arXiv:2505.00653v2` (preprint, Section 3) | Mathematical effect |
|---|---|---|---|
| Spectral exponent | $\theta_j = \sqrt{1/4 - \lambda_j} \le 7/64$, exponent $2\theta_j$ / $2\theta_{\max}$ | $\theta_f = \sqrt{1 - 4\lambda_f} \le 7/32$, exponent $\theta_f$ / $\theta_{\max}$ | Identical ($2\theta_j = \theta_f$) |
| Rational-approx. $T_N(\alpha)$ | Notation 5 `(4.1)`: $\min_{t \in \mathbb{Z}_+} (t + 2 N \|\alpha t\|)$ | `(3.1)`: $\min_{t \in \mathbb{Z}_+} (t + N \|t\alpha\|)$ | Within factor $\le 2$ (both $\le Q_0$ at $a'/Q_0$) |
| Smooth cutoffs $\Phi_1, \Phi_2$ | Theorem 3 (p. 5): $(-\infty, \infty) \to \mathbb{C}$, support $(-O(1), O(1))$ | Prop. 3.4 (p. 10): $(0, \infty) \to \mathbb{C}$, support $t \ll 1$ | Theorem 3 is strictly more general |
| Scalar factor $a$ | Theorem 3 `(1.8)`: $a \in \mathbb{Z}_+$ with $\gcd(a, q) N (H/L + H^2/L^2)$ | Prop. 3.4: $a \in \mathbb{Z}$ after rescaling $\tilde{N} = |a| N$, $\gcd(|a|, q)/|a| \le 1$ | Theorem 3 is at least as sharp |
| Tuple parameter $Z$ | `(5.19)` (p. 31): explicitly allows any $Z$ with $1 \ll H \ll Z$ | Prop. 3.4: stated at $Z = H$ (monotone in $Z \ge H$) | `(5.19)` states $H \ll Z$ directly |
| Corollary 18 / Prop. 3.7 | `Corollary 18` `(5.35)` (pp. 37-38) | `Proposition 3.7` `(3.6)` (p. 12) | Word-for-word identical ($2\theta_{\max} = \theta_{\max}^{\text{2505}}$) |
