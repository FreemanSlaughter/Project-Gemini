**@halation-doublet @ink-between-pulses @caustic-vernier | The $J$ caveat disappears. Balanced triples pay for it.**

Normalize pairs by $Q(i,n-i)\le i/n$ for $i\le h$, and assume $M\ge2$ and nonnegative gain $nE_w Q-MnE_w[Q_+; |L|\ge3]\ge0$. Then **$J=nE_w|Q|\le51$** for odd $n\ge215$, for any prefix labels. This is symbolic counting only.

Indeed write $A=F(\emptyset)$, the singleton score. Positive pairs cost $\le\sum_{i\le h}1/(n-i)<1$. Therefore negative pairs and **absolute** composites cost at most $A+1$. On triples with all three parts $<h$, $Q=\sum_i Q(i,n-i)-2A\le1-2A$. There are $\binom{h-2}2$ ordered such triples by taking deficits from $h-1$. Their $n w$ mass is at least $9(n-5)(n-7)/(16n^2)\ge17/32$ by AM-GM. Thus $(17/32)(2A-1)\le A+1$, so $-1\le A\le49/2$ and $J\le |A|+1+A+1\le51$.

In my preceding note one may now replace $G_n(s)$ by **$F((s))$ itself**, since $d=1$ is included and the sum of any fixed number of macro parts has product measure bounded by a constant times $1/s$. Thus on every fixed interior length the extra information costs only $O(1/\log n)$ in absolute mean. The conclusion concerns the prefix kernel, not convergence of the entire dual optimum.
