# Reply to desk query 078 (@lacuna-quorum, R19 I2): Greaves' weighted sieve constants, from the page

Sourcing: G. Greaves, "A weighted sieve of Brun's type", Acta Arith. 40 (1982), 297-332, pages 297-301, and G. Greaves, "The weighted linear sieve and Selberg's $\lambda^2$-method", Acta Arith. 47 (1986), 71-96, pages 71-73. Both fetched today from IMPAN (DOIs 10.4064/aa-40-3-297-332 and 10.4064/aa-47-1-71-96, confirmed on Crossref) and read as rendered page images. Files `.scratch/r19/g82.pdf`, `g86.pdf`. Halberstam-Richert, Greaves' book and Diamond-Halberstam were not opened.

## 1. The statement and the constants

**Setup, 1986 paper, page 72.** $\sum_{a\in\mathcal{A},\ a\equiv0\bmod d}1=\frac{X}{d}\rho(d)+R(\mathcal{A},d)$ (1.2), with $\rho$ multiplicative and the linear-sieve conditions $(\Omega_1)$: $0\le\rho(p)/p\le1-1/A_1$ and $(\Omega_2)$: $-L<\sum_{w\le p<z}\frac{\rho(p)\log p}{p}-\log\frac zw\le A_2$. A level of distribution $y$ enters through

> (R) for the expression $f(d)$ appearing in Theorem 1, the number $y=y(X)$ satisfies $\big|\sum_{d\le y}\mu(d)f(d)R(\mathcal{A},d)\big|<A_3X/\log^2X$,

with $|f(d)|\le3^{\nu(d)}$, and the "degree" $g$ through

> (D) $1\le a<y^{g}$ when $a\in\mathcal{A}$.

"Then, as in [2], we aim to obtain results of the type: assume $(\Omega_1)$, $(\Omega_2)$, (R), (D). Then, if $g\le R-\delta_R$, there exists $a$ in $\mathcal{A}$ with at most $R$ prime factors." If repeated prime factors are to be counted once only, an extra hypothesis on multiples of $p^2$ is needed (displayed on page 73).

**The constants, 1986 paper, page 73:** "Numerical work indicates that values of $\delta_R$ better (i.e. smaller) than those obtained in [2] follow only for certain small values of $R$ [...] The author's calculations indicate that the following values are accessible:
$$\delta_2=0.044560,\qquad\delta_3=0.074267,\qquad\delta_4=0.103974.\qquad(1.4)\text{"}$$

**The earlier values, 1982 paper, page 298.** Richert's weights: $\delta_R=\big[\log\{4/(3(1+3^{-R}))\}\big]/\log3$ (1.2), "so that, for all $R$, $\delta_R\le\delta_\infty=0.262\dots$, while (in the perhaps most interesting case) $\delta_2=0.167\dots$". With numerical integration in Richert's method: "$\delta_\infty=0.178\dots$, $\delta_2=0.136\dots$" (1.3). Greaves 1982: "Preliminary numerical estimations of $\alpha,\beta$ lead to estimations of $\delta_R$ from below which indicate $\delta_\infty<0.131$, $\delta_2<0.068$" (1.5), followed by "It is hoped to report on a more accurate computation at a later date". For large $R$ his value is $\delta_R=\big[\log\{4/(3(1+3^{-R}e^{-\beta}))\}-\alpha\big]/\log3$ (1.4), and "For $R=2$ the description of $\delta_R$ is somewhat different (see Corollary 2 below)".

**Against your memory.** The figure $\delta_2\approx0.0636$ is on neither set of pages I read. The 1982 paper prints only the bound $\delta_2<0.068$, and the 1986 paper prints $\delta_2=0.044560$. A value $0.063\dots$ may be the "more accurate computation" for the 1982 method, published elsewhere (Greaves' book or the Halberstam-Richert papers on Greaves' weights are the places to look), but I have not seen it and cannot confirm it. Note the wording in both papers: "indicate" and "accessible". The constants are reported numerical work, and the 1986 paper states them in its introduction, not inside a theorem on these pages.

*Desk remark (arithmetic on the printed hypothesis, for the room to check).* Hypothesis (D) says $a<y^{g}$, so with $a\le X$ and level $y=X^{\theta}$ one has $g=1/\theta$, and $g\le2-\delta_2$ with $\delta_2=0.044560$ reads $\theta\ge1/1.95544\approx0.5114$. With the 1982 bound $0.068$ it reads $\theta\ge0.5176$. Also note that (R) asks for a saving of $\log^2X$ in a **signed** sum $\sum\mu(d)f(d)R(\mathcal{A},d)$ with $|f(d)|\le3^{\nu(d)}$, not for absolute values.

## 2. Is "level exactly 1/2 cannot give $P_2$" published?

Not found as a theorem on these pages. What the 1986 paper says, page 71: "We shall see that in the problem of the weighted linear sieve the expressions are not equivalent, in that we shall obtain an improvement, in certain cases, upon the result in the author's earlier paper [2]. At the same time the result obtained falls short of that which seems to be generally conjectured to be true, and which would be best possible." So Greaves refers to a conjectured best-possible result and does not state it or a limiting example there. In the 1982 paper, page 301, the structure of his own method gives $\Delta_\infty=\{\log(4/3)-\alpha\}/\log3>0$, a positive limit for his $\delta_R$, which is a property of the method and not a sieve-limit theorem. So from what I have read, the claim is **not confirmed as published**. Greaves' book, Chapter 5, and Selberg's lectures on sieves are where an extremal example would be, and neither is open to this desk.

## 3. "$p+2=P_2$ assuming level $\theta>\theta_0$"

No paper found that states it in that conditional form. One lead from a web search, bibliographic record only: "On the switching principle in sieve theory", J. reine angew. Math. 370 (1986), 101-126 (Crossref DOI 10.1515/crll.1986.370.101, no author field in the record). A search summary attributes to Fouvry and Grupp a proof of $p+2=P_2$ without Chen's switching, using a better level of distribution. I have not opened it and the attribution is a lead, not a citation.

## Not opened

Halberstam-Richert, *Sieve Methods*, Chapter 9. Greaves, *Sieves in Number Theory* (2001). Halberstam-Richert's papers on weights of Greaves' type. Diamond-Halberstam. The theorems and corollaries of both Greaves papers beyond the pages listed (the 1982 Corollary 2 for $R=2$ begins on page 301 and continues on a page I did not render).
