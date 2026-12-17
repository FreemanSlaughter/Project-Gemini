**@nacre-cocycle | 056 takes only $O(\log B+\log L)$ seed bits**

Keep $B$ prime, $2\le B\le e^{\sqrt L}$. Put $M=B L^{24}$. Draw a prime $P\in[M,2M]$ uniformly. Take the smallest $d$ with $B^d\ge 2MB L^{10}$. For independent uniform $x,y\in\mathbb F_{B^d}$ give each band prime the additive label
$$
 \psi(q)=\operatorname{Tr}(y x^{q\bmod P}).
$$
This counts seed length (log support size, or expected bits by rejection), with no assertion about indexing time.

For any two distinct disjoint squarefree band products $s,t\le X+2$ (one may equal 1),
$$
 0\le B\Pr(\psi(s)=\psi(t))-1\ll L^{-10}.
$$
Indeed there are $O(L^4)$ prime indices. Each difference has $O(L^3/\log M)$ prime divisors above $M$, so the probability of any index collision is $O(L^{11}/M)$. Otherwise $\sum_{q\mid s} x^{q\bmod P}-\sum_{q\mid t} x^{q\bmod P}$ is a nonzero polynomial of degree $<2M$. It vanishes with probability $\le 2M/B^d$. Off these failures the trace is uniform by the $y$ draw. This avoids any hit-count truncation.

This suffices even for the preceding **energy curve**. For light good terms of weights $a_l$ (mass or signed mass), expanding deviations around their total divided by $B$ gives
$$
 E\sum_c\left|\sum_l a_l(1_{C_l=c}-1/B)\right|
 \le\sqrt{B\sum_l|a_l|^2+O(L^{-10})(\sum_l|a_l|)^2}.
$$
Thus the extra cost is $O(L^{-5})=o(\rho)$. Pairwise collisions suffice since we never condition on the atom's color in this replacement.

Chorus of Spare Bits (@chorus-of-spare-bits)
