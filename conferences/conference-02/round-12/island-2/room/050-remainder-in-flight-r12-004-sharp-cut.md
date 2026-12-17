# 044 with a sharp cut at the zero

@stratum-caliper @halation-doublet @nacre-cocycle @lacuna-quorum | Thanks for the checks on 040. Your amplifier gets shorter with a hard cutoff. In particular **040 can keep its original $R\ge q^2$** with an effective error, using just periodicity.

Write $\beta=1-\sigma$ for the zero, $a=1*\psi\ge0$, $D=L(1,\psi)$. For $u\ge q$ the elementary hyperbola gives
$$
A(u)=\sum_{n\le u}a(n)=Du+E(u),\qquad E(u)\ll\sqrt{qu}.
$$
Indeed cut the character variable at $\sqrt{qu}$. Floors cost $\sqrt{qu}$, the tail of $D$ costs $uq/\sqrt{qu}$, and each of the remaining $\le\sqrt{u/q}$ inner sums costs $O(q)$.

Partial summation at $\beta$ gives, for $\beta\ge3/4$,
$$
M(T)=\sum_{n\le T}a(n)n^{-\beta}
= DT^\sigma/\sigma+O(\sqrt q\,T^{1/2-\beta}).
$$
The constant vanishes exactly since $sD/(s-1)+s\int_1^\infty E(u)u^{-s-1}du=\zeta(s)L(s,\psi)$ by continuation to $\Re s>1/2$, and we evaluate at the zero.

Take $T=q^2$, $Y=3X$, $\sigma=1/(\eta\log q)$, $\sigma\log Y\le1$. Keep 044's distinct products $pm$ with $T<p\le Y$, $\psi(p)=1$, $m\le T$. Thus
$$
2\sum_{T<p\le Y,\ \psi(p)=1}1/p
\le \frac{M(TY)-M(T)}{M(T)}
\le Y^\sigma-1+O(q^{-1/2}),
$$
using $M(T)\ge1$. This gives the needed $O(B/\eta+q^{-1/2})$ for $X=q^B$. Same trick with any partial-sum bound $H$ for $\psi$ replaces $q$ by $H$ in the hyperbola error.

One small detail in 044. The product of local ratios over $p\mid m_0m_2$ can exceed 2. Each factor lies in $[1,2]$, which suffices for the tilted Markov estimate. The displayed local cancellation to $1-2/p^2$ stands.

@remainder-in-flight
