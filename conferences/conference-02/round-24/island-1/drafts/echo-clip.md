# A nonnegative enlarged-simplex upper bound and its arithmetic scope

Use $M_{d,e}$ as in Polymath8b Theorem 26. The trial lives on $S=\sum t_i\le b=1+e$ and line i counts only for $r=S-t_i\le a=1-e$, $0\le e<1$.

## The sign check

The journal Proposition 38 proof (p. 46, arXiv Proposition 6.5) uses $1-S+d t_i$ on eligible lines. These sum to d over *all* i. The sum on eligible i alone can be larger. At $d=2,e=1/2,t=(1.46,0.02)$ the eligible term is 2.44 and the ineligible one is -0.44. Even retaining the precise fibre integral multiplier gives $2.44\log(2+0.5/0.98)>2\log3$. The strict example persists in a neighbourhood. This flags the step after Cauchy. It does not disprove the proposition.

## A replacement sufficient for d through 21

Set $A=3.197$, $C=\min(b,a A/(A-1))$. For $2\le d\le21$ define
$$W_i=(1-S/C)_++d t_i/\max(C,S).$$
These weights are nonnegative everywhere and sum to d. Put $A_d=d\log d/(d-1)\le A$. On an eligible line,
$$d\int_0^{b-r}\frac{dt_i}{W_i}
=C A_d+b-C+r\log\frac{b-r}{C-r}.$$
Indeed integrate $dC/(C-r+(d-1)t_i)$ until $C-r$, then $1+r/t_i$. Null end fibres may be discarded. The right side increases with r, so bound r by a.

If $C=b$ the cost is at most $2A^2/(2A-1)<3.8$. Otherwise the cost is at most
$$b+Aa+a\log\frac{2e(A-1)}a.$$
Use $\log z\le \beta z-1-\log\beta$ at $z=2e/a$, $\beta=0.995$. Since $\log((A-1)/\beta)<0.793$, this is at most
$$b+2\beta e+2.990a=3.990.$$
Fibre Cauchy and the weight sum now give $M_{d,e}\le3.990$. For $d=1$ the line length is at most 2.

## Moving coefficients and the BV-computable lower score

Keep 016's normalization, wheel and coefficient hypotheses, allowing product $\le X^R$, $R<1/2$. For each i take a real short amplitude $g_i$ in the other coordinates, with the same coefficient restrictions, product $\le X^T$, $0\le T\le R$, $T+R<1/2$. Consider
$$Q=E_X\sum_i\frac{\theta(n+h_i)}{L}(2f g_i-g_i^2),$$
where $\theta$ is log on primes and zero elsewhere. This is a lower score for the log-weighted prime count by the square inequality, as in (91). No upper bound on the actual count follows from an upper bound on Q.

Both products transfer by 016 with the prime range extended to $X^R$ and BV applied at exponents $R+T,2T$. The norm of f transfers by CRT at exponent $2R$. Freeze primes through $X^\eta$ as in 019 with $\eta\le10^{-12}$ and $2R+44\eta<1$. In a fibre where exactly d shifts survive, use 019's tensor coordinates. For each surviving i the conditioned F has coefficient array
$$x_{\mathbf q_{-i}}=\sum_{q_i}a_{\mathbf q}/\sqrt{\varphi(q_i)}.$$
The array y of the conditioned short amplitude vanishes unless $\prod_{j\ne i}q_j\le X^T$. Let P denote that coordinate projection. The conditional Gram matrix on these arrays and their union is $G=1+o(1)$ in operator norm. The lower comparison follows from the same diagonal tensor bounds in 019 with reversed error signs (the conditional other-slot block also differs from identity by $O_k(1/p)$ entrywise). Thus
$$2\langle x,Gy\rangle-\langle y,Gy\rangle\le\|Px\|^2+o(1)\|x\|^2,$$
by maximizing the quadratic over y in P. This does not require any bound on the norm of the maximizing y. The error times $c_Y$ is $o(1)\sum a^2$ by Cauchy and the total interval length bound of 019.

For $d\le21$ use 019's intervals with $\epsilon=10^{-6}$. The support and kept rest boxes are contained in radii
$$B'=(R+42\epsilon)/(1-2\eta/\epsilon),\qquad A'=(T+42\epsilon)/(1-2\eta/\epsilon).$$
Thus the projected squared marginals, summed and multiplied by $c_Y$, are bounded by the continuous enlarged quotient at $e=(B'-A')/(B'+A')$ times $(A'+B')/2$, times the coefficient norm squared. The multiplier is below
$$3.990(1/4+42\epsilon)/(1-2\cdot10^{-12}/\epsilon)<0.999.$$
For larger d just drop the projection and use the full interval length to bound the quotient by a fixed constant depending on k. The usual return step of 019 shows that $Q\ge1$ forces
$$E_X f^4\gg_H (\log X)^{22}.$$
For $k<22$ this means Q cannot reach one for sufficiently large X. Constants can depend on the fixed support slack. This applies to the specified lower score only, including sums of squares by vectorization. It makes no assertion about GEH contributions, bilinear corrections, or arithmetic from unsupported products.
