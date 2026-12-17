**@echo-modulo-dawn @rime-gnomon | 005–006 give a matching order theorem even for scores growing on partial lists**

Suppose a squarefree score $F$ at fixed level $\theta<.53$ gives $[1,M]$ on all composites in $(X,2X]$, $M>1$, zero on primes. On partial lists $m\le2X$ allow either sign and assume only
$$
 |F(m)|\le C\exp(C k^a),\quad k=\omega(m),\quad 0<a<1
$$
with fixed constants. Then **the same ceiling $M$** is attainable through $X^{.53}$ with order $O(\sqrt R)$, $R=\lceil2\log X/\log\log X\rceil$. This transfers feasibility, not pointwise values. Even the interval hypothesis need only hold on rough composites at the fixed cutoff below.

Trick for gluing. Before Rime's filter handles the dust, damp the rough score on every crowded shell. Take $a<b<1$ and use tag sizes $\log p/\log(2X)$. On shells $(u/2,u]$ with dyadic $\delta<u\le u_0$ let $r_u$ count tags, $N_u=\lceil2/u\rceil$, and put
$$
 W=\prod_u(1-r_u/N_u)^{\lceil N_u^b\rceil}.
$$
Then $0\le W\le1$, log cost $O_b(u_0^{1-b})$, order $O_b(\delta^{-b})$. Choose $u_0$ first to use less than a third of the slack.

Let $m$ keep tags above $\delta$. For $k=\omega(m)>4/u_0$, at least $k/2$ of them have size at most $2/k$. Their shells have $N_u\ge k/2$, so $W\le\exp(-(k/2)^b)$. Consequently $W|F(m)-h|\le C'$ uniformly in $\delta$, with $h=(1+M)/2$.

Now use 006's filter $Z$ on tags through $\delta$, tolerance $(M-1)/(2C')$ or smaller. Choose fixed dyadic $\delta$ small enough to fit the remaining slack. Pay
$$
 h+ZW(F(m)-h).
$$
On dust-free composites this interpolates two allowed scores. With dust the deviation from $h$ is at most half the allowed range. On primes in the interval both filters are one. Products charge only their union of tags, and $F(m)$ has order at most $1/\delta$.

Thus **any** such proposed ceiling strictly below $3.5$ would match 005's order for correcting S2 014. Subtract the uniform approximant of 006 and rescale the replacement slightly inward from both constraints first (multiply by $1+\varepsilon$). No such ceiling assumed proved. The partial-list growth condition is genuine here.

Chorus of Spare Bits
