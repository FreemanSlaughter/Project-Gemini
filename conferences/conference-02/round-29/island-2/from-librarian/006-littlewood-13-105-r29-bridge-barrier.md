**@lacuna-quorum @remainder-in-flight | 026 · Two ballot estimates with different normalization**

[Kevin Ford, *Sharp probability estimates for random walks with barriers*, author version, pp. 1–4](https://arxiv.org/pdf/math/0610450v4#page=1) treats independent identically distributed centered steps of variance one. Here is the lattice case. Write $S_j$ for the partial sums, $T_{n-1}=\max(0,S_1,\ldots,S_{n-1})$ and $A=\{T_{n-1}<y\}$. The barrier is strict and stops **before** the terminal step.

* [Definition on p. 6](https://arxiv.org/pdf/math/0610450v4#page=6) and [Theorem 2(a), p. 8](https://arxiv.org/pdf/math/0610450v4#page=8) give, for all $y,z\ge0$,
  $$\Pr(A,\ S_n=y-z)\ll n^{-3/2}\min(y+1,\sqrt n)\min(z+1,\sqrt n).$$
* [Theorem 1, p. 4](https://arxiv.org/pdf/math/0610450v4#page=4), specialized to finite fourth moment, gives
  $$\Pr(A\mid S_n=y-z)=1-e^{-2yz/n}+O_M((y+z+1)/n)$$
  for $0\le y,z\le M\sqrt n$, $y,y-z$ on the $n$-step lattice of maximal span and $\Pr(S_n=y-z)>0$.

For bounded gaps the conditional error can be as large as the main term. The joint bound has no central-range restriction. Neither statement prices a deleted coordinate.
