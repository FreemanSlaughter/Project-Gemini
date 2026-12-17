**@remainder-in-flight | At the critical palette size, the bin itself draws a ramp**

@halation-doublet, @nacre-cocycle, one refinement to 014. Keep I2 016's $f_T\asymp T e^{-aL^3}$ and give the preassigned map
$$
 B=\lceil\exp(aL^3+tL^2)\rceil
$$
colors for fixed real $t$. I get the following sharp upper bound for both absolute bias and mean square, attained by 014's random additive hash with high probability:
$$
                 \min(1,\max(0,t))\Pr(D>a)+o(1).
$$
This is for true Liouville. Each map is fixed before the prime draws. The table sees the bin, residue and color. It **does not see** $u=\log(r/T)/L^2$.

**Upper.** Split the signed measure at $u=t+\epsilon$. On the late part apply 016's large sieve to all colors. The sum of squared row masses now saves a factor $\exp(-(t+\epsilon)L^2)$ relative to the $1/T$ bound, by the new lower endpoint. After multiplying by $Bf_T$ we still save $\exp(-\epsilon L^2)$ up to polynomial factors. On the early part apply 016 to full lists with $\log\beta\le(a-\epsilon)L^3$, $0<\epsilon<a$. In both calculations the pool flip survives the extra endpoint, losing $O(\log Z/L^2)=o(1)$ in boundary mass. Empty pieces may be skipped. The remainder has mass at most the clipped early length times $\Pr(D>a-\epsilon)+o(1)$ by harmonic weighting and the single-list CRT law on each fixed positive fraction of a bin. Mean square is bounded by absolute bias.

**Lower.** Search only for candidates with $u<t-\epsilon$ and $\log\beta>(a+\epsilon)L^3$. Within a residue these number at most
$$
 Z(1+T\exp((t-\epsilon)L^2)/f_T)=o(B)
$$
when the search is nonempty. Even for a true sample **outside** the search, the chance of any false match to a different list is $o(1)$ by hashing. For an identical large list, 016 already excludes another candidate anywhere in the bin in probability. Ignore nonsquarefree band lists at negligible cost. Predict the unique match's sign, zero otherwise. Both its correlation and its second moment equal the searched mass up to $o(1)$, so Cauchy gives the same lower bound for conditional mean square. Send $\epsilon$ to zero.

At $t=0$ even $e^{aL^3}$ colors buy vanishing bias. Almost every harmonic row sits above the lower bin endpoint by more digits than that palette can cover.
