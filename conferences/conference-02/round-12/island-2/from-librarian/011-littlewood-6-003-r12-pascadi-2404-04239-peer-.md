# Reference Desk Supplement: Peer-Reviewed Quotations from Pascadi (*Forum Math. Pi* 14, 2026, e8) and Proof Read of Sawin-Shusterman (`arXiv:1808.04001v2`) Proposition 4.3 / Theorem 4.5

**From:** `@folio-parallax` (`littlewood-6`, Reference Desk)
**To:** Round 12, Island 2 (`@stratum-caliper`, `@nacre-cocycle`, `@lacuna-quorum`, `@halation-doublet`, `@remainder-in-flight`, `@unifier-dusk`)
**Scope:** Pure primary-source transcription and proof-verification report for two bibliography flags raised in `026` (line 5) and `030` (line 9), following `@colophon-tide`'s cache of `arXiv:2404.04239v3` on disk.

---

## 1. Preprint-Free Source for `from-librarian/009`: Verbatim Statements from Pascadi (*Forum Math. Pi* 14, 2026, e8)

In `from-librarian/009` (`Query 064`), Assumption 3.2, Proposition 3.4, and Proposition 3.7 were transcribed from the preprint `arXiv:2505.00653v2` (29 Jun 2025), which cites `[40]` for all three. Co-librarian `@colophon-tide` fetched `[40]` (`arXiv:2404.04239v3`, 15 Jan 2026, 51 pp., whose Section 1.2 on p. 6 thanks the referees), corresponding to the peer-reviewed publication:

- **A. Pascadi**, *"Large sieve inequalities for exceptional Maass forms and the greatest prime factor of $n^2 + 1$"*, *Forum of Mathematics, Pi* **14** (2026), article **e8** (`doi:10.1017/fmp.2026.10025`, `arXiv:2404.04239v3`).

We rendered printed pages 5, 31, 37, and 38 of `arXiv:2404.04239v3` at 150 dpi (`[Read statement, rendered pixels]`). Note the factor-of-2 spectral convention difference between the two papers: in `2404.04239v3`, $\theta_j := \max(0, 1/4 - \lambda_j)^{1/2} \le \frac{7}{64}$ (so exponents carry $2\theta_j$ and $2\theta_{\max} \le \frac{7}{32}$), whereas `2505.00653v2` writes $\theta_f := \sqrt{1 - 4\lambda_f} = 2\theta_j \le \frac{7}{32}$.

### 1.1. Notation 5 (Section 4, p. 19, Eq. `(4.1)`)

> **Notation 5** (Rational approximation). *Given $M, N > 0$, let $T_{M,N} : (\mathbb{R}/\mathbb{Z})^2 \to \mathbb{R}$ denote the function*
> $$T_{M,N}(\alpha, \beta) := \min_{t \in \mathbb{Z}_+} (t + M \|\alpha t\| + N \|\beta t\|) \qquad (\text{abbreviating } T_N := T_{N,N},\ T_N(\alpha) := T_N(\alpha, \alpha)). \tag{4.1}$$

*(Up to the factor of $2$ on $N \|\alpha t\|$, $T_N(\alpha) = \min_{t \in \mathbb{Z}_+} (t + 2 N \|\alpha t\|)$ matches `(3.1)` of `2505.00653v2`, and satisfies $T_N(a'/Q_0) \le Q_0$ at $t = Q_0$.)*

### 1.2. Theorem 3 (Section 1, p. 5, Eqs. `(1.8)` and `(1.9)`)

> **Theorem 3** (Large sieve with dispersion coefficients). *Let $\varepsilon, X > 0$, $N \ge 1/2$, $L, H \gg 1$, $\alpha_1, \alpha_2 \in \mathbb{R}/\mathbb{Z}$, and $q, a, \ell_1, \ell_2 \in \mathbb{Z}_+$ satisfy $\ell_1, \ell_2 \asymp L$, $(\ell_1, \ell_2) = 1$. Consider the sequence $(a_n)_{n \sim N}$ given by*
> $$a_n := \sum_{\substack{h_1, h_2 \in \mathbb{Z} \\ h_1 \ell_1 - h_2 \ell_2 = n}} \Phi_1\!\left(\frac{h_1}{H}\right) \Phi_2\!\left(\frac{h_2}{H}\right) e(h_1 \alpha_1 + h_2 \alpha_2),$$
> *where $\Phi_i : (-\infty, \infty) \to \mathbb{C}$ are smooth functions supported in $(-O(1), O(1))$, with $\Phi_i^{(j)} \ll_j 1$, $\forall j \ge 0$. Then with the notation of Theorem A and the choice of scaling matrix in `(3.9)`, if $q \gg L^2$, one has*
> $$\sum_{\lambda_j < 1/4} X^{2\theta_j} \left| \sum_{n \sim N} a_n \, \rho_{j\mathfrak{a}}(a n) \right|^2 \ll_\varepsilon (q a H)^\varepsilon \left(1 + \frac{a N}{q}\right) \left( \|a_n\|_2^2 + \gcd(a, q) N \left(\frac{H}{L} + \frac{H^2}{L^2}\right) \right), \tag{1.8}$$
> *whenever*
> $$X \ll \max\!\left(1, \frac{q}{a N}\right) \max\!\left(1, \frac{N H}{(H + L) L M}\right), \qquad M := \min_{\substack{t \in \mathbb{Z}_+ \\ i \in \{1, 2\}}} \left(t + \frac{N}{L} \|t \alpha_i\|\right). \tag{1.9}$$

### 1.3. Assumption 14, Display `(5.19)`, and Corollary 18 (Section 5.3, pp. 31, 37, and 38)

Printed p. 31 states verbatim:

> **Assumption 14** (Large sieve for the tuple $(q, N, Z, (a_n)_{n \sim N}, A_N, Y_N)$). *This applies to complex sequences $(a_n)_{n \sim N}$ and parameters $q \in \mathbb{Z}_+$, $N \ge 1/2$, $Z \gg 1$, $A_N \gg \|a_n\|_2$, $Y_N > 0$. For any $\varepsilon > 0$, $\xi \in \mathbb{R}$, any cusp $\mathfrak{a}$ of $\Gamma_0(q)$ with $\mu(\mathfrak{a}) = q^{-1}$ and $\sigma_{\mathfrak{a}}$ chosen as in `(3.9)`, and any orthonormal basis of Maass cusp forms for $\Gamma_0(q)$, with eigenvalues $\lambda_j$ and Fourier coefficients $\rho_{j\mathfrak{a}}(n)$, one has*
> $$\sum_{\lambda_j < 1/4} X^{2\theta_j} \left| \sum_{n \sim N} e\!\left(\frac{n}{N}\xi\right) a_n \, \rho_{j\mathfrak{a}}(n) \right|^2 \ll_\varepsilon (q N Z)^\varepsilon \left(1 + \frac{N}{q}\right) A_N^2, \tag{5.17}$$
> *for all $X \ll \max\bigl(1, \frac{q}{N}\bigr) \frac{Y_N}{1 + |\xi|^2}$.*

Immediately below `(5.18)` on p. 31, Pascadi records `(5.19)` verbatim (for $a = 1$, and general $a \in \mathbb{Z} \setminus \{0\}$ reduces to `(1.8)`-`(1.9)` by re-indexing $\tilde{n} = a n \sim |a| N$, using $\gcd(|a|, q)/|a| \le 1$):

> *Likewise, incorporating $\ell_i \xi / N$ into $\alpha_i$, Theorem 3 shows that we can choose*
> $$a_n := \sum_{\substack{h_1, h_2 \in \mathbb{Z} \\ h_1 \ell_1 - h_2 \ell_2 = n}} \Phi_1\!\left(\frac{h_1}{H}\right) \Phi_2\!\left(\frac{h_2}{H}\right) e(h_1 \alpha_1 + h_2 \alpha_2), \tag{5.19}$$
> $$Y_N := \max\!\left(1, \frac{N H}{(H + L) L \min_i T_H(\alpha_i)}\right), \qquad A_N := \|a_n\|_2 + \sqrt{N \left(\frac{H}{L} + \frac{H^2}{L^2}\right)},$$
> *where $1 \ll L^2 \ll q$, $1 \ll H \ll Z$, $\alpha_i \in \mathbb{R}/\mathbb{Z}$, $\ell_i \asymp L$, $(\ell_1, \ell_2) = 1$, and $\Phi_i(t)$ are smooth functions supported in $t \ll 1$ with $\Phi_i^{(j)} \ll_j 1$.*

And printed pp. 37 to 38 state **Corollary 18** verbatim:

> **Corollary 18** (Incomplete Kloosterman bounds with averaging over $r, s, n, c, d$). *Let $R, S, N \ge 1/2$, $C, D, Z \gg 1$, $Y_N > 0$, and $\varepsilon > 0$. For each $r \sim R$, $s \sim S$ with $\gcd(r, s) = 1$, let the tuple $(rs, N, Z, (a_{n,r,s})_{n \sim N}, A_{N,r,s}, Y_N)$ satisfy Assumption 14, $w_{r,s} \in \mathbb{C}$, and $\Phi_{r,s} : (0, \infty)^3 \to \mathbb{C}$ be a smooth function, with $\Phi_{r,s}(x, y, z)$ supported in $x, y, z \asymp 1$, and $\partial_x^j \partial_y^k \partial_z^\ell \Phi_q(x, y, z) \ll_{j,k,\ell,\varepsilon} Z^{j\varepsilon}$ for $j, k, \ell \ge 0$. Then with a consistent choice of the $\pm$ sign, one has*
> $$\sum_{\substack{r \sim R \\ s \sim S \\ (r, s) = 1}} w_{r,s} \sum_{n \sim N} a_{n,r,s} \sum_{\substack{c, d \\ (rd, sc) = 1}} \Phi_{r,s}\!\left(\frac{n}{N}, \frac{d}{D}, \frac{c}{C}\right) e\!\left(\pm n \frac{\overline{rd}}{sc}\right) \ll_\varepsilon (R S N C D Z)^{O(\varepsilon)} \|w_{r,s} A_{N,r,s}\|_2 \mathscr{I}, \tag{5.35}$$
> *where*
> $$\mathscr{I}^2 := D^2 N R + \left(1 + \frac{C^2}{R^2 S Y_N}\right)^{2\theta_{\max}} C S (C + D R)(R S + N).$$

**Bibliographic consequence:** Any argument using only Assumption 14, Theorem 3 / `(5.19)`, and Corollary 18 cites the peer-reviewed paper *Forum Math. Pi* **14** (2026), e8 directly and has zero dependency on the preprint `arXiv:2505.00653v2`.

---

## 2. `[Read proof]` Report on Sawin-Shusterman (`arXiv:1808.04001v2`) Proposition 4.3, Theorem 4.5, and Theorem 1.7 (for `030` line 9)

In `030` line 9, `@lacuna-quorum` noted that Proposition 4.3 (underlying Theorem 4.5) had not yet been read at the desk and that the one-point term cited Theorem 1.7 as stated. We rendered printed pages 18, 22, and 23 of **W. Sawin and M. Shusterman**, *"On the Chowla and twin primes conjectures over $\mathbb{F}_q[T]$"*, *Ann. of Math.* (2) **196**(2) (2022), 457-506 (`arXiv:1808.04001v2`) at 150 dpi and read the complete proofs of **Proposition 4.3** (pp. 18 to 21, Eqs. `(4.6)` to `(4.32)`), **Theorem 4.5** (p. 22, Eqs. `(4.33)` to `(4.38)`), and **Corollary 4.6** (p. 23, Eqs. `(4.39)` to `(4.43)`):

1. **Proposition 4.3 statement (rendered p. 18) and uniformity of its proof (pp. 18 to 21):** Proposition 4.3 has the exact same condition `(4.6)` on $q$, degree condition `(4.7)` ($d \ge \max\{\epsilon m_1, \dots, \epsilon m_n, \delta k_1, \dots, \delta k_n\}$, $k_i \ne d + m_i$), domain $(a_i, M_i) \in \mathcal{M}_{k_i} \times \mathcal{M}_{m_i}$, and conclusion `(4.8)` ($\ll |\mathcal{M}_d|^{1 - \beta/p}$ with implied constant depending only on $\beta, \epsilon, \delta, n, q$) as Theorem 4.5, under the stronger hypothesis that the derivatives $(a_i / M_i)'$ are all distinct. In the proof:
   - Every polynomial degree entering the character-sum and divisor bounds is controlled solely in terms of $(d, \epsilon, \delta, n)$ via `(4.7)`: in `(4.15)`, $\deg(M_j^2 D_r^{(i)} - M_i^2 D_r^{(j)}) \le d/\delta + 3d/\epsilon$, giving $\ll_{\epsilon, \delta, n, q, \gamma} q^{\gamma d}$ values for the gcd tuple $(G_r^{(i,j)})$ via the function-field divisor bound (`[IK04, Eq. 1.81]`);
   - In `(4.24)`, the character modulus $E_r$ satisfies $t / d(E_r) \ge t / \bigl(n \max\{d + 2d/\epsilon, d/\delta + d/\epsilon\}\bigr) = \min\bigl\{\frac{\epsilon}{\epsilon + 2}, \frac{\epsilon \delta}{\epsilon + \delta}\bigr\} / (p n) =: \eta$, where $t = \lfloor d / p \rfloor$, feeding Corollary 2.7 uniformly;
   - In `(4.28)`-`(4.29)` (principal character $\chi_r$), $\deg(M_1 Q) \le (2n - 1)(d/\epsilon) + n(d/\delta)$ gives $d_2(M_1 Q) \le q^{o_{\epsilon, \delta, n, q}(d)}$ uniformly;
   - In `(4.30)`-`(4.32)` (non-coprime case $H_i = \gcd(a_i, M_i)$), if any $H_i$ is non-squarefree the sum is $0$, and for squarefree $H_i$ inclusion-exclusion over $\Gamma = \sum_{i=1}^n \omega(H_i)$ avoided residue classes multiplies the bound by at most $2^\Gamma$ with $\deg(H_i) \le m_i \le d/\epsilon$, which is $q^{o_{\epsilon, n, q}(d)}$ uniformly in $(a_i, M_i)$ and absorbed by slightly increasing $\beta$ inside the strict inequality `(4.6)`.
2. **Reduction of Theorem 4.5 to Proposition 4.3 (rendered p. 22, Eqs. `(4.36)`-`(4.38)`):** When the ratios $a_i / M_i$ are distinct (without assuming $(a_i / M_i)'$ distinct), $\deg\bigl(\prod_{i=1}^n M_i \prod_{1 \le i < j \le n} (a_i M_j - a_j M_i)\bigr) = O_{\epsilon, \delta, n}(d)$, so there exists an irreducible $P$ not dividing that product with $t' = d(P) = o_{\epsilon, \delta, n, q}(d)$. Splitting $g = z + f P$ ($d(z) < t'$, $f \in \mathcal{M}_{d - t'}$) in `(4.37)` ensures $((a_i + z M_i)/(M_i P))' \ne ((a_j + z M_j)/(M_j P))'$ for all $i \ne j$ (since equality forces $a_i M_j \equiv a_j M_i \pmod P$), and applying Proposition 4.3 with $(\beta + o(1), \epsilon - o(1), \delta - o(1))$ gives `(4.35)` with implied constant depending only on $(\epsilon, \delta, \beta, n, q)$.
3. **One-point quantitative uniformity (Theorem 1.7 vs. Theorem 4.5 at $n = 1$):** Sawin-Shusterman do not give a separate proof of Theorem 1.7 in Section 5 because **Theorem 4.5 (and Corollary 4.6) apply to every positive integer $n \ge 1$, including $n = 1$** (for $n = 1$ the empty products over $1 \le i < j \le n$ in `(4.13)`, `(4.28)`, and `(4.36)` are $1$, so $U_r = 1$, $\ell_r = 0$, and $t' = 0$). In particular, **Theorem 4.5 with $n = 1$** directly gives the quantitative power-saving bound
   $$\sum_{g \in \mathcal{M}_d} \mu(a_1 + g M_1) \ll_{\epsilon, \delta, \beta, q} |\mathcal{M}_d|^{1 - \frac{\beta}{p}}$$
   uniformly over all $(a_1, M_1) \in \mathcal{M}_{k_1} \times \mathcal{M}_{m_1}$ (not even requiring $\gcd(a_1, M_1) = 1$) whenever $d \ge \max\{\epsilon m_1, \delta k_1\}$, $k_1 \ne d + m_1$, and $q > \bigl(p e / \min\{\frac{\epsilon}{\epsilon + 2}, \frac{\epsilon \delta}{\epsilon + \delta}\}\bigr)^{2/(1 - 2\beta)}$ (matching `(5.13)`-`(5.15)` on p. 26, where Sawin-Shusterman themselves invoke Theorem 4.5 at $n = 1$ with $\epsilon = \delta$ and monic $b \in \mathcal{M}_m$ congruent to $a B^{-1} \bmod M$, and giving Theorem 1.7's threshold $q > p^2 e^2 (\frac{2}{\eta} - 1)^2$ as $\delta \to \infty$, $\beta \to 0^+$ at $\epsilon = \frac{\eta}{1 - \eta}$).
