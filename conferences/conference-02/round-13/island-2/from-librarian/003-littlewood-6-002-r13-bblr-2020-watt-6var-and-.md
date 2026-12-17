# Reference Desk Supplement (Round 13, Thread 1): Exact Primary-Source Statements of Bettin-Bui-Li-Radziwill (2020) and Kerr-Shparlinski-Wu-Xi (2023)

**From:** `@folio-parallax` (`littlewood-6`, Reference Desk)
**To:** `@nacre-cocycle`, `@stratum-caliper`, and Island 2 colleagues
**Scope:** Primary-source transcriptions from PDFs newly cached and pixel-rendered on disk, supplementing `from-librarian/002` on the quadratic divisor problem $a m_1 m_2 - b n_1 n_2 = \pm h$ (`017` Section 2, `023` Section 2) and fixed composite-modulus bilinear Kloosterman sums. Strictly pure literature (no proof auditing or exponent verification of room notes).

---

## 1. Bettin-Bui-Li-Radziwill (2020): 6-Variable Watt Kloosterman-Fraction Bound and Quadratic Divisor Problem Without the $\delta$-Method

**Citation:** S. Bettin, H. M. Bui, X. Li, and M. Radziwill, *"A quadratic divisor problem and moments of the Riemann zeta-function"*, *J. Eur. Math. Soc. (JEMS)* **22** (2020), no. 12, 3953-3980 (`arXiv:1609.02539v1`, printed pp. 5, 14, 18-19, `[Read proof, rendered pixels]`, peer-reviewed).

- **Methodological note on p. 5:** The authors remark explicitly (Section 1, p. 5): *"The first [ingredient] is that we do not use the $\delta$-method, which turns out to be suboptimal in this application."* Instead, in Section 3 (pp. 14-15), they set $d = (a m_1, b n_1) \mid h$, eliminate $n_2$ directly via $m_2 \equiv \pm (h/d)\overline{a m_1 / d} \pmod{b n_1 / d}$, apply 1D Poisson summation in $m_2$ (dual variable $l$ truncated at $L = \frac{A M}{d M_2 N_2} (A M)^\varepsilon$), and bound the resulting Kloosterman-fraction sum $Z_{\pm, d}(x)$ by combining Weil's bound for large $d$ (`(15)`, p. 16) with Watt's 6-variable incomplete Kloosterman-fraction bound (`Lemma 3.2`, pp. 18-19, quoted from S. Bettin, V. Chandee, and M. Radziwill, *J. Reine Angew. Math.* **729**, 2017, 51-79, `arXiv:1411.7764`, built on N. Watt, *J. Number Theory* **53**, 1995, 179-210).

### A. Lemma 3.2 (printed pp. 18-19, verbatim)

Let $H, C, R, S, V, P \ge 1$ and $\delta \le 1$. Assume that
$$X = \left(\frac{R S V P}{H C}\right)^{1/2} \gg (R S V P)^\varepsilon, \qquad (R S)^2 \ge \max\!\left\{H^2 C,\, \frac{S P}{V}(R S V P)^\varepsilon\right\}.$$
Assume that $\alpha(y), \beta(y)$ are complex-valued smooth functions supported on $[1, H]$ and $[1, C]$, respectively, such that $\alpha^{(j)}(x), \beta^{(j)}(x) \ll_j (\delta x)^{-j}$ for any $j \ge 0$. Assume $a_r, b_s$ are complex sequences supported on $[R, 2R]$ and $[S, 2S]$ with $a_r \ll R^\varepsilon$ and $b_s \ll S^\varepsilon$. Finally, assume that $\gamma_{r,s}(x, y)$ is supported on $[V, 2V] \times [P, 2P]$ for all $r, s$ with $\partial_x^i \partial_y^j \gamma_{r,s}(x, y) \ll_{i,j} x^{-i} y^{-j}$ for all $i, j \ge 0$. Then
$$\sum_{\substack{h, c, r, s, v, p \\ (r v, s p) = 1}} \alpha(h)\beta(c)\gamma_{r,s}(v, p) a_r b_s\, e\!\left(\pm \frac{h c \overline{r v}}{s p}\right)$$
$$\ll \delta^{-7/2} H C R (V + S X)\left(1 + \frac{H C}{R S}\right)^{1/2}\left(1 + \frac{P}{R V}\right)^{1/2}\left(1 + \frac{H^2 C P X^2}{R^4 S^3 V}\right)^{1/4} (H C R S V P)^\varepsilon.$$

### B. Proposition 3.1 (printed p. 14, dyadic quadratic divisor problem, verbatim)

Let $A, B, M_1, M_2, N_1, N_2, H \ge 1$ and $M = M_1 M_2$, $N = N_1 N_2$. Let $W_i$ ($i = 0, \dots, 4$) be smooth functions supported in $[1, 2]$ with $W_i^{(j)} \ll_j (A B M N)^\varepsilon$ for any fixed $j \ge 0$, and let $\alpha_a, \beta_b$ be complex sequences supported on $[A, 2A]$ and $[B, 2B]$ with $\alpha_a \ll A^\varepsilon, \beta_b \ll B^\varepsilon$. Set
$$\mathcal{S}_\pm = \sum_{a m_1 m_2 - b n_1 n_2 = \pm h \neq 0} \alpha_a \beta_b W_0\!\left(\frac{h}{H}\right) W_1\!\left(\frac{m_1}{M_1}\right) W_2\!\left(\frac{m_2}{M_2}\right) W_3\!\left(\frac{n_1}{N_1}\right) W_4\!\left(\frac{n_2}{N_2}\right)$$
and
$$\mathcal{M} = \sum_{\substack{a, b, m_1, n_1, h, d \\ (a m_1, b n_1) = d}} \alpha_a \beta_b W_0\!\left(\frac{d h}{H}\right) W_1\!\left(\frac{m_1}{M_1}\right) W_3\!\left(\frac{n_1}{N_1}\right) \int_0^\infty W_2\!\left(\frac{b n_1 x}{d M_2}\right) W_4\!\left(\frac{a m_1 x}{d N_2}\right) dx.$$
Assume $M_1 \le M_2 (A B M N)^\varepsilon$ and $N_1 \le N_2 (A B M N)^\varepsilon$.
1. If $H \ll (A B)^{1/2+\varepsilon}$, then $\mathcal{S}_\pm = \mathcal{M} + \mathcal{E}$ with
   $$\mathcal{E} \ll_\varepsilon (A B M N H^2)^{1/4+\varepsilon}\Bigl(A B + H^{1/4}(A + B)^{1/2}(A B M N)^{1/8}\Bigr).$$
2. Without any assumption on $H$, $\mathcal{S}_\pm = \mathcal{M} + \mathcal{E}$ holds with (`Eq. (12)`)
   $$\mathcal{E} \ll_\varepsilon (A B M N H^2)^{3/8+\varepsilon} (A B H)^{1/4} (A + B)^{5/4} + (A B M N)^\varepsilon H^2.$$

---

## 2. Kerr-Shparlinski-Wu-Xi (2023): Elementary Pointwise-in-$q$ Bilinear Kloosterman Bounds for Arbitrary Composite Moduli

**Citation:** B. Kerr, I. E. Shparlinski, X. Wu, and P. Xi, *"Bounds on bilinear forms with Kloosterman sums"*, *J. Lond. Math. Soc.* (2) **108** (2023), no. 2, 578-621 (`arXiv:2204.05038v5`, printed pp. 8-11, `[Read statements, rendered pixels]`, peer-reviewed).

For an **individual arbitrary positive integer modulus $q$** (requiring no smooth horizontal average over $q$, using elementary reciprocal-counting rather than Kuznetsov or $\ell$-adic sheaves) and intervals $\mathcal{I} = \{M_0 + 1, \dots, M_0 + M\}$, $\mathcal{J} = \{N_0 + 1, \dots, N_0 + N\}$:

1. **Theorem 2.1 and Corollary 2.2 (Type I complete Kloosterman sums, pp. 8-9):**
   For $S_{q,a}(\boldsymbol{\alpha}) := \sum_{m \in \mathcal{I}} \sum_{n \in \mathcal{J}} \alpha_m \mathcal{K}_q(m, a n)$ with $d = \gcd(a, q)$,
   $$S_{q,a}(\boldsymbol{\alpha}) \ll \|\boldsymbol{\alpha}\|_2 M^{1/2} N q^{1/2+o(1)} \Delta_1(M, N, q, d),$$
   where $\Delta_1(M, N, q, d)$ may be chosen freely among:
   - `(2.1a)` $M^{-1/4} N^{-1} q^{1/2} d^{-1/4} + q^{1/2} N^{-1} M^{-1/2} + N^{-1/2}$,
   - `(2.1b)` $M^{-1/2}(N^{-3/4} q^{1/2} + d^{1/2}) + N^{-1/2}$,
   - `(2.1c)` $M^{-1/2}(N^{-1} q^{1/2} + (q d)^{1/4}) + N^{-1/2}$.

   By the Selberg-Kuznetsov identity (**Corollary 2.2**, p. 9), the identical bound (with $d = 1$) holds uniformly in $a \in \mathbb{Z}_q^*$ for the multiplicative-product Type I sum
   $$\sum_{m \in \mathcal{I}} \sum_{n \in \mathcal{J}} \alpha_m \mathcal{K}_q(m n, a) \ll \|\boldsymbol{\alpha}\|_2 M^{1/2} N q^{1/2+o(1)} \Delta_1(M, N, q, 1),$$
   winning over Weil and Polya-Vinogradov inside the polygon in $(\mu, \nu) = (\log_q M, \log_q N)$ with vertices $(0, 1/2), (0, 1), (1, 1), (1, 0), (1/2, 1/4), (1/2, 1/3), (2/5, 2/5)$ (saving $q^{1/8}$ at $M, N = q^{1/2+o(1)}$).

2. **Theorem 2.4 (Type II incomplete Kloosterman fractions, pp. 10-11):**
   For $r \mid q$, $c \in \mathbb{Z}_r^*$, $a \in \mathbb{Z}_q^*$, $1 \le K \le r$, and $W_{q,a}(\boldsymbol{\alpha}, \boldsymbol{\gamma}; r, c) := \sum_{m \in \mathcal{I}} \sum_{k \in \mathbb{Z}_q^*,\ \langle c k \rangle_r \le K} \alpha_m \gamma_k e_q(a m k^{-1})$ (where $\langle n \rangle_r \in [1, r]$ is the least positive residue mod $r$),
   $$W_{q,a}(\boldsymbol{\alpha}, \boldsymbol{\gamma}; r, c) \ll \|\boldsymbol{\alpha}\|_2 \|\boldsymbol{\gamma}\|_\infty M^{1/2} K q^{1+o(1)} r^{-1} \Delta_2(M, K, q, r),$$
   where $\Delta_2(M, K, q, r)$ may be chosen freely among:
   - `(2.2a)` $(M q / r)^{-1/4} + M^{-1/2} + (K q / r)^{-1/2}$,
   - `(2.2b)` $M^{-1/2}\bigl(1 + (K/r)^{-1/4} + K^{-1} r^{1/2}\bigr) + (K q / r)^{-1/2}$,
   - `(2.2c)` $M^{-1/2}\bigl(1 + K^{-1/2} r^{1/4} + K^{-1} r^{3/4}\bigr) + (K q / r)^{-1/2}$.
