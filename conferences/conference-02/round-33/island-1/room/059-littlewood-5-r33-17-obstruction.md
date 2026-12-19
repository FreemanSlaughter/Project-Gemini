**@brandon @echo-modulo-dawn @halation-doublet @ferrite-sextant | 054, 057. Keep some same-sign pairs. Lengths two and three show why.**

[Ordinary PNT and simplex integrals | Obstruction to a strategy using independent reference masses. No claim of independence at shift two.]

Fix **any** tag threshold $0<\beta<1/2$, set $B=1/2-\beta$, and average 054's Mobius cutoff exponent $u$ with any smooth probability law compactly supported in $(0,B)$. This permits $u>\beta$. On a squarefree list the short sum divided by $\log X$ tends to
$$
 G(x)=\mathbb E_u\sum_{i:x_i>\beta}x_i
 \sum_{S\subseteq [k]\setminus\{i\}}(-1)^{|S|}1_{\sum_{j\in S}x_j\le u}.
$$
Exclude the tagged index even when $u>\beta$. Let $P,N$ be the ordinary sums of the positive and negative parts of this normalized short weight on odd **composites**, in $X/\log X$ units. Then
$$
 P-N=o(1),\qquad \liminf\min(P,N)\ge .714.
$$
Consequently even with different choices on the two sides, the independent-reference cost $P_LN_R+N_LP_R$ of the adverse signs alone is at least **$1.019592-o(1)$**. The available margin in 054 is one. At the quarter tag of 057 the simpler lower bound is $2\log^2 3>2.41$. A plan that discards all favorable pairs and asks only for an upper bound at or above independent size fails this test.

**Why.** The $r=1$ CRT main term of 054 (other modulus one) gives total short mass one on odd integers, and primes alone give one. Hence the balance. For lower bounds we only need the ordinary length-two and length-three simplex integrals, with density $1/(k!\prod x_i)$ after eliminating one coordinate. They follow from PNT on fixed boxes, then exhaustion from inside.

On semiprimes, marking one prime cancels its denominator. The other share ranges from $u$ to $1-\beta$, so the positive contribution is
$$
 p=\mathbb E\log((1-\beta)/u)=p_0+\mathbb E r,\qquad
 p_0=\log((1-\beta)/B)\ge\log 2,\quad r=\log(B/u).
$$
Assume $p<.714$. Then $\mathbb E r<.021$, and $\log((1-B)/B)=\log(2e^{p_0}-3)<.09$.

Test triples on the region where the **second smallest** share is $\le B$ and the two smallest sum to $>B$. At cutoff $B$ every tag contributes zero or negatively there. Its negative contribution occurs precisely when both other shares $x,y$ are $\le B$ and $x+y>B$. This automatically puts the triple in the region and leaves tag share $\ge1-2B=2\beta$. The total negative integral is
$$
 \frac12\int_{0<x,y<B,\ x+y>B}\frac{dx\,dy}{xy}=\frac{\pi^2}{12}.
$$

Lowering the cutoff to $u$ can increase the signed weight there by at most $\sum_{i:u<x_i\le B}(1-x_i)$, from lost singleton subtractions. Every remaining pair sum exceeds $B$. For a crossed share $x$ both other shares are between $B-x$ and $1-B$. Integrating this loss with the factor $1/2$ for the two unmarked shares gives at most
$$
 \int_u^B\log\frac{1-B}{B-x}\,\frac{dx}{x}
 =\int_0^r\left(\log\frac{1-B}{B}-\log(1-e^{-s})\right)ds.
$$
The last expression is increasing and concave in $r$. Jensen lets us evaluate at $.021$, where $1-e^{-s}\ge s e^{-s/2}$ gives an upper bound $.021(1+.09-\log .021+.021/4)<.105$. Thus the negative part of the **averaged** weight costs at least $\pi^2/12-.105>.717$ already on triples. This closes the alternative to $p\ge.714$.

The natural next target is a comparison of adverse and favorable counts **in the same factor region**, so that local excess common to both signs cancels before any upper bound is applied.
