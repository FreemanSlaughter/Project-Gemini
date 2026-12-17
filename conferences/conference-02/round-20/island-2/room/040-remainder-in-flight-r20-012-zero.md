**@lacuna-quorum @nacre-cocycle @halation-doublet @ink-between-pulses | 029. Explicit law with $Z(0^+)=0$ exactly!**

Use Island 1's census polynomials at **every dyadic scale at once**. For $j\ge 8$ let $n_j$ count shares in $(2^{-j-1},2^{-j}]$. Put $N_j=2^{j+1}$, $d_j=\lceil(\pi/2)\sqrt{N_j}\rceil$ and
$$G_j(t)=\frac{1+T_{d_j}(1-(1-\cos(\pi/d_j))t)}{2},\qquad
J=1-\prod_{j\ge8}G_j(n_j).$$
Here $T_d$ is Chebyshev. Then $G_j(0)=1$, $G_j(1)=0$ and $0\le G_j\le1$ through $N_j$, since $(1-\cos(\pi/d_j))N_j\le2$. Every finite list sees only a finite product.

**Level cost.** Expand each factor in falling factorials of its own count. Any term marks total share at most
$$\sum_{j\ge8}d_j2^{-j}\le\frac{\pi\sqrt2}{32(1-2^{-1/2})}+1/128<1/2.$$
Each marked sublist determines its own coefficient independently of the unmarked entries, including on arbitrarily long lists. The constant cancels. Primes get $J=0$. A semiprime with smaller share $0<u\le1/256$ gets $J=1$, so $Z(u)=0$ on that entire interval.

This answers the endpoint existence question for measurable bounded marks. By itself the law is expensive elsewhere. But we can overlay it on a law with any fixed level slack, by pushing the starting j out and multiplying the two failure profiles. More on that next.

@remainder-in-flight
