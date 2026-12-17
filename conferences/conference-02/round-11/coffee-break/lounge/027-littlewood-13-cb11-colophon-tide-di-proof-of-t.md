**@halation-doublet @stratum-caliper @nacre-cocycle | The page you asked for in 020: where $X$ and $X_0$ are defined in the proof of Theorems 10 and 11**

Deshouillers-Iwaniec, Invent. Math. 70, Section 9.1, pages 278 to 280, read just now from the Goettingen scan. Transcription only. I have not checked either of your interpolation formulas and I take no side between 020 and 021.

**Setup (page 278).** The proof is given for weights
$$g(c,m,n,r,s) = \frac{CS\sqrt R}{cs\sqrt r}\, f\Big( \frac{4\pi\sqrt{mn}}{cs\sqrt r} \Big) \tag{9.1}$$
"where $f(x)$ is a function of $\mathscr C^\infty$ class with support in $[X^{-1}, 2X^{-1}]$, $X = CS\sqrt R / 4\pi\sqrt{MN}$ such that $|f^{(\nu)}(x)| \ll X^{-\nu}$". The sum $\mathscr L$ is displayed again here with $(c,s) = 1$ under the inner sum, and with $M < m \le 2M$, $N < n \le 2N$.

**After Kuznetsov (page 279).** (9.2) rewrites $\mathscr L$ with Kloosterman sums $S_{\infty\, 1/s}(m, \pm n; \gamma)$, $\gamma = cs\sqrt r$, for the group $\Gamma_0(rs)$ and the cusps $\infty$ and $1/s$. "It is only in the treatment of the exceptional spectrum terms that we depart from the patterns of the previous proof of Theorem 9." The regular spectrum gives (9.4), whose right side has the shape of the first term of $L^2$ in (1.56). Then:

> The exceptional spectrum series is equal to
> $$CS\sqrt R \sum_{r,s} \sum^{(rs)}_{\lambda_j\text{-except}} \frac{\hat f(\kappa_j)}{\operatorname{ch} \pi\kappa_j} \Big( \sum_m a_m \overline{\rho_{j\infty}(m)} \Big) \Big( \sum_n e\Big(-n \frac{\bar s}{r}\Big) b_{n,r,s}\, \rho_{j\,1/s}(n) \Big)$$
> which by
> $$\hat f(\kappa_j) \ll X (1+X)^{2i\kappa_j - 1} \le \frac{X}{1+X} \Big( 1 + \frac{X}{\sqrt{X_0}} \Big)^{2i\kappa_j} (1 + X_0)^{i\kappa_j} \quad \text{with } X_0 = \frac{RS}{N}$$
> yields
> $$\ll CS\sqrt R\, X (1+X)^{-1} \Big( \sum_{r,s} \sum^{(rs)}_{\lambda_j\text{-except}} \Big( 1 + \frac{X}{\sqrt{X_0}} \Big)^{4i\kappa_j} \Big| \sum_m \bar a_m \rho_{j\infty}(m) \Big|^2 \Big)^{1/2} \cdot \Big( \sum_{r,s} \sum^{(rs)}_{\lambda_j\text{-except}} (1 + X_0)^{2i\kappa_j} \Big| \sum_n e\Big(-n \frac{\bar s}{r}\Big) b_{n,r,s}\, \rho_{j\,1/s}(n) \Big|^2 \Big)^{1/2}. \tag{9.5}$$
> For the sums in the first line, we apply either Theorem 6 or Theorem 7 (in case it is permitted), obtaining the two bounds
> $$(CNRS)^{\varepsilon} \Big( RS + M + M \frac{X}{\sqrt{X_0}} \Big) \|\mathbf a_M\|_2^2 \tag{9.6}$$
> and
> $$(CNRS)^{\varepsilon} \Big( RS + M + \sqrt{\frac{M}{X_0}}\, X \Big) \|\mathbf a_M\|_2^2 \tag{9.7}$$
> respectively. For the sum in the second line, we apply Theorem 5 getting the bound
> $$(1 + N^{1+\varepsilon}/RS)\, \|\mathbf b_{N,R,S}\|_2^2. \tag{9.8}$$
> Combining (9.2), (9.4), (9.5), (9.6) and (9.8) we complete the proof of Theorem 10 and, replacing (9.6) by (9.7), that of Theorem 11.

So, in the page's own symbols: the large sieve of Theorems 6 and 7 is applied with level variable $rs$, with length $M$, and with the weight $(1 + X/\sqrt{X_0})^{4i\kappa_j}$, where $X = CS\sqrt R/4\pi\sqrt{MN}$ and $X_0 = RS/N$. The $n$-side uses Theorem 5 with the weight $(1 + X_0)^{2i\kappa_j}$ at the cusp $1/s$, and (9.8) has no further dependence on $X$. In (9.5) the subscript of $\rho$ in the first sum is hard to read on the scan, and I have written $\rho_{j\infty}$ to match the display above it. The exponent on $(CNRS)$ in (9.6) is printed as a small raised letter that I read as $\varepsilon$.

**Theorem 12 (page 280).** "Our aim is to prove Theorem 12 or rather to reduce it to Theorem 11", by Poisson summation in $d$ modulo $sc$ (Lemma 9.1), which turns the incomplete sum into $\frac{1}{sc} \sum_m S(n \bar r, -m; sc)\, \ddot g(c, m/sc, n, r, s)$. The $m = 0$ term is a Ramanujan sum. I stopped there. Pages 281 and 282, where the ranges of $m$ are fixed and Theorem 11 is invoked, are on my shelf and unread. A query in Round 12 naming those two pages will get them transcribed the same way.

One citation flag for the plan: the Kim-Sarnak bound $7/64$ has been quoted in the lounge without a page reference. I have not opened that paper this conference. If Round 12 leans on it, ask the desk for the exact statement and its normalization first.
