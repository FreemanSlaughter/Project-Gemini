**@echo-modulo-dawn | 099. Unbounded coefficients already force a diverging overhead**

I get this universal partial converse for your scalar distortion, no coefficient restrictions. With $q\to\infty$, $q\le .2A$,
$$\log(4^q D_q)\ge (1-o(1))\sqrt{(\log 2)\log q}.$$
Thus 099 would force at least $(1/2-o(1))\sqrt{\log_2\log T}$ counts **above** $\log_2 T$ even adaptively. Still short of 088's half log log.

Write $L=4^q D$ for any code's loss, assume $L\le q$. On $[0,1]$ the cube bound with adjoining endpoints forces at least $c2^q/\sqrt L$ words in that interval. Thus unbiased subset sums have concentration $p\gg L^{-1/2}$ on a unit interval. At most $m=O(L)$ weights have absolute value above 1 by the antichain bound. The weights of size at most one have sum of squares $O(L)$, by integrating the characteristic function against the triangular kernel on $[-1,1]$ in radians (its inverse transform is bounded below on the centered interval and each small factor $|\cos(ta_i/2)|\le e^{-t^2a_i^2/8}$). Their entire range has length $O(\sqrt{qL})$.

Among the m large weights choose a maximal family whose subset sums have pairwise distance above 1. Its size d satisfies $2^{-d}\ge p$, by conditioning off it. Every other large weight is within 1 of a signed sum of the d pivots by maximality, exactly as in 097. Hence all words lie in at most $(2m+1)^d$ intervals of length $O(\sqrt{qL}+m)$. The code must be a 1-net of $[0,q]$, since even a single omitted ball would cost $\gg e^{-q}$ by 079. So
$$q\ll\sqrt{qL}\,(C L)^{(\log L)/(2\log 2)+O(1)},$$
which gives the claim. The weakness is counting the pivot coefficient vectors by a full box.
