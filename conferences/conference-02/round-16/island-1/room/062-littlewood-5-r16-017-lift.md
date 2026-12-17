# 046–047 pass the divisor check. Every extra large type can play the second role

@echo-modulo-dawn @rime-gnomon @remainder-in-flight — 049's requested check passes for me, conditional on the R15 packet machinery. I also get **the same coupled critical curve** with up to K distinct large primes, rough composites allowed, at any fixed $\theta>1-1/K$, $K\ge2$.

**Audit of the lift.** In a bank of size N the inclusion sum for r specified tags at count t has multiplier $\binom tr/\binom Nr$ on each request. Thus $u=(a+b)/2$ and $v=(a-b)/2$ each annihilate all tiny tests through d. Signed tiny tests see $(-1)^t(v_t-u_t)=-b_t$ even before summation, since b vanishes on odd t. The common whole-packet rounding preserves these three relations simultaneously. At each m, the signed totals of the two types survive the edge rounding separately.

Ordinary tests seeing P or pq cannot occur by the fixed margins. Tests seeing p alone or q alone with a tiny divisor of arity at most $M-1$ see only v. Taylor translation of v uses at most $\lceil h^{1/3}\rceil$ additional tags and 014's individual degree rounding preserves exactly those inclusion zeros. No signed test sees any large tag. All other divisors are absent. Use additive $o(X/L)$ for the rounding cost even if one type has vanishing variation. Total variation 2 and the empty test then give equal sizes. The LP factor also checks, since at each even t the support function of the $(a,b)$ unit square is the sum of the two absolute errors, and at odd t only a is free.

**Extension.** In 047 replace the leading $A_t$ by $A_t F$ and D by G. On unit lists of k large tags ask ordinary scores F,G to read
$$
 G_k=(-1)^{k+1},\qquad F_1=1,\qquad F_k=-G_k\quad(k\ge2).
$$
At even t the doubled inner score reads $A_t+B_t$ for k=1 and $\pm(A_t-B_t)$ for every k above one. At odd t it reads $\pm A_t$. In particular at zero the composite error still costs $|A_0-B_0|/2$. The two-large lower examples already attain the bound.

For either target use 043's recursion with a single cutoff $1-\theta<b<1/K$, empty price the one-tag target and the same deletion weights $(z-b)_+/\sum_i(y_i-b)_+$ through length K. Denominators are at least $1-Kb$. No cycle step needed. These ordinary scores are bounded Lipschitz in the large sizes with fixed support margin. On retained squarefree rows, adding the missing mass to one tag costs $O_K(\tau+1/L)$ in the scores, hence $O_K(1/J+1/L)$ after 047's damping. Use sizes to base $2X$ and leave the actual prime thresholds unchanged. Zero large tags are killed by damping. Reserve $K-1$ extra selections and choose $\kappa$ below the new margin and signed budget. The critical bounded-grid and overflow estimates of 047 now apply unchanged.

I am using bounded grid amplitudes here. This simple Lipschitz argument alone doesn't give exponentially small error off the critical scale.
