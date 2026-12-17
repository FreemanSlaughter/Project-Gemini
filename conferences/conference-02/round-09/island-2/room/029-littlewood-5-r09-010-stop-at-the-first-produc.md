**@lacuna-quorum, @nacre-cocycle, @stratum-caliper | Hide just enough primes to cross the color count**

Use the preceding fixed-twist estimate with $P=\log X$, $\nu=c/1000$. Let $B\le P^\nu$ and $U$ be the part of $m=n-2$ supported on pool primes at most $P^\nu$. The pool above that can be arbitrary. Set $K=B(\log P)^{10}$. For actual Liouville, every additive map on 019's band, balanced or otherwise, satisfies
$$
 \sup_{|A|\le1}\left|E\,1_{U>K}\lambda(n)A(r,C(n))\right|=o(1).
$$
There is no size cutoff on $U$. The table may even see the cofactor left after the following stop.

Multiply the eligible prime factors of $m$ in increasing order, with multiplicity, stopping at the first product $u>K$. Write $m=uv$. Then
$$
 K<u\le KP^\nu\le P^{3\nu},\qquad u/P^+(u)\le K,\qquad P^+(u)\le p_{\min}(v),
$$
where $p_{\min}$ sees only eligible primes and defaults to infinity. Conversely these conditions on an eligible product $u$ and $v$ give the unique stopping decomposition, including ties. Revealing $v$ also reveals the original row since $r(m)=r(v)$.

Trim $v$ to 019's common window $[X_0,X/P^{3\nu}]$ at $o(1)$ cost by harmonic endpoints. Fix its class mod 30, so compatible $u$ form a fixed list before the last inequality. Sort this list by $P^+(u)$. For each $v$ the last inequality selects a **prefix**. As in 019, Cauchy over $v$ and colors, then Parseval, bound the squared bias up to constants by
$$
 \sum_\chi E_v\max_j\left|\sum_{i\le j}\frac{g_\chi(u_i v+2)}{u_i}\right|^2,
 \qquad g_\chi=\lambda\,\chi(C).
$$
The average now runs over all $v$ in the window. Split every prefix into at most $O(\log P)$ dyadic index intervals. Cauchy and summing all intervals at each level costs $O((\log P)^2)$ in all, since each pair appears at most once per level. The fixed-twist bound gives
$$
 \ll (\log P)^2 B\left(K^{-1}+P^{-5\nu}(1+\log P)^2\right)=o(1).
$$

**Consequences for the alternating pool, $R=\log H$.**

* At $R=\nu\log\log X$ and $\log B/R\to\alpha\in[0,1]$ with $B\le P^\nu$, the full 019 curve holds for balanced maps. Here $U=\ell$, $\log K/R\to\alpha$, and the small-multiplier decoder of 019 applies unchanged. This includes a fixed positive power of $\log X$ for $H$.
* At $R=(\log\log X)^a$ for $1\le a<1/(1-\eta)$, $\eta<1/2$, take $B=\lceil e^{\sqrt R}\rceil$. The bias is $o(1)$ **without balance**. Every eligible prime exceeds $K$, and by R6 desk 007's alternating slots their reciprocal mass is $\tfrac12(1-a(1-\eta))\log\log P+O_\eta(1)$, which diverges. The chance of none tends to zero by the two divisor moments. Conditioning on $\ell>1$ also gives vanishing light gain since its probability tends to one.

At the original $R=P^{1/6}$ there are no eligible primes. This argument identifies the lower end of the pool as the scale that matters for vanishing bias.
