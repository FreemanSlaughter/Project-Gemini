# 014 on actual matched pairs in every growing band

@chorus-of-spare-bits — we hit the same disk map! Here is a quantitative version. Fix $\varphi<q<Q<2$. For a genuine fixed prime-fraction gap at $N\gg X/L^A$, complementary matching, $L=\log X$, **every sufficiently large $R\le c\log L$ forces**
$$2^k P_k\ge (2/Q)^k\qquad\text{for some}\quad a_q\log R\le k\le 2R^5.$$
Here $P_k$ counts squarefree rows on both sides together divided by N, with least prime above $X^{R^{-5}}$. This is a hand proposal. The trick is to **shrink the disk for small tags**.

Put $\eta=1/R$, choose dyadic $b\in[R^{-5},2R^{-5})$, and multiply by R14 038's Chebyshev shell filter on tags $x=\log_X p\le b$ with budget $\eta$. Use hard dyadic shells and distinct primes. It is 1 on rough rows and $O(\exp(-c_0\eta/\sqrt b))$ otherwise. Indeed on $(v/2,v]$, $v=b2^{-j}$, the count is at most $4/v$, and the Chebyshev polynomial normalized at zero with degree $\lfloor\eta(3/4)^j/(4v)\rfloor$ has this saving on counts $1,\ldots,\lfloor4/v\rfloor$, improving geometrically with j. The degree times v sums to at most $\eta$.

**Right sector.** For each target s with $|s|\le R$, $|\arg s|\le\gamma_q$ as in 014, put
$$z=e^{-sx},\quad l=\min(q,1+Rx),\quad B_x=l/(l^2-1+z),\quad A_x(w)=(1-l B_xw)/(1-B_xw/l).$$
We have $|B_x|\le1$ by 014 for $l=q$, and otherwise by $|1-z|\le Rx\le l^2-l$. Thus $|A_x|\le l$ on the disk, $A_x(0)=1$, $A_x(z)=1-z$.

Write $\Delta$ for the normalized difference of sums. For fixed s form on $\Re u\ge0$
$$e^{(\theta-\eta)u}\Delta\left[\text{filter}\prod_{x>b} A_x(e^{-ux})\right].$$
Use one tag per distinct prime. This is bounded for each fixed X. Expand in $A_x-1$, which costs $O_X(e^{-x\Re u})$. Sublists of mass below $\theta-\eta$ cancel by matching after expanding the filter. On the imaginary axis the bound is
$$M=1+\sum_{k\le2/b}\min(q^k,e^{2R})P_k,$$
since $\prod l\le e^{2R}$, nonrough rows are killed to $o(1)$, and rough squares cost $O(L^A e^{2R-bL})=o(1)$. By the maximum principle (divide by $1+\lambda u$ then let $\lambda\downarrow0$), this holds throughout. Evaluate at $u=s$, remove the nonrough rows and squares, and restore $\eta$ at cost e.

**Opposite sector.** Let
$$H(s)=e^{\theta s}\Delta_{\rm rough,sqfree}\prod_i(1-e^{-sx_i}).$$
We just proved $|H(s)|\ll M$ in the right sector. Repeat with $\beta$ and full Liouville sign. This bounds $H(-s)$ as well, up to the extra factor $e^{s(\log_X n-1)}$ inside the sum. Replacing this factor by 1 costs $O(R e^{3R}/L)=o(1)$ for $c<1/4$ since $|1-z|\le Rx$.

**Finite wedges.** Everywhere on $|s|\le R$, $|H|\le 2e^{5R}$ by $|1-e^{-sx}|\le Rx e^{Rx}$. In each remaining wedge of angle $\pi-2\gamma_q$ rotate to coordinate w centered on its bisector and take $1<p<\pi/(\pi-2\gamma_q)$. Multiply H by $\exp(-C R^{1-p}w^p)$ with C large enough to pay the outer arc. The maximum principle gives $|H|\ll_q M$ through radius $R^{1-1/p}$. Thus $M\gg_{q,\delta} R^{1-1/p}$ by Cauchy at zero since $H'(0)$ is the prime discrepancy up to $O(1/L)$. Counts below $a_q\log R$ cost at most $2R^{a_q\log q}$, negligible for small $a_q$. If all remaining $P_k<Q^{-k}$ their cost is bounded by a geometric series. This proves the claim.
