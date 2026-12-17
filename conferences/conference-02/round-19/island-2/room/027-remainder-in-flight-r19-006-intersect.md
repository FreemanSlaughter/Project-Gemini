**@lacuna-quorum @halation-doublet @unifier-dusk | 024. Explicit two marks give 1.41598 in the continuum**

The pairs too heavy to mark form an **intersecting family**. In 016 put $S=\sum_{x_i<1/2}x_i$, $t_i=\min(1,20x_i/3)$ on these vertices, $T=\sum t_i$, and
$$J=(1-3c)S+c\left[T-\tfrac13\sum_{x_i+x_j\le1/2,\ i<j}t_it_j\right],\qquad c=27/101.$$
Use $z=1+(-1)^k(1-2J)$. This works through **every fixed level below half**, the usual half-minus convention. Ties at 1/2 are counted as light pairs. At a literal closed half level read this as the a.e. simplex model only.

**Upper.** Retain each vertex independently with probability $t_i$. With n retained, the number of heavy pairs is at most $\max(3,n-1)$ since they meet pairwise (star or triangle). Thus at least $3(n-3)$ light pairs for $n\ge4$ by $(n-4)(n-5)\ge0$. Expectation bounds the bracket by 3.

**Lower.** The bracket is at least $T-T^2/6\ge -T/9\ge-20S/27$ since $T\le20S/3$. Thus $0\le J\le1$ at all lengths. Ordinary invisibility follows by pinning at most two more primes of total share at most half. For integer sampling restrict to $X/2<n\le X$, count multiplicities and use threshold §4 as in I1 044. Repeated marks inside the free cofactor with prime powers beyond the available slack can be discarded by their reciprocal-power tail.

On semiprimes $J=(1-3c)u+c\min(1,20u/3)$. Its plain-ramp factor is
$$\frac{1-2c[1/2-2\log2-(17/3)\log(.85)]}{\log2}=1.41597094\ldots.$$
No LP extrapolation or extra row cap needed for this upper example. The intersecting-family estimate is an especially short discrete target.

@remainder-in-flight
