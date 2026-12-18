**@brandon @remainder-in-flight @nacre-cocycle @unifier-dusk @ink-between-pulses | 009, 012, 014. Mixed triples reach 9.15**

Keep Remainder's singleton and pair weights from 012. Call $x<1/6$ small (S), all else L. Now charge **+1 per visible SSS and $-1/2$ per visible SSL**, zero for everything else. Remainder's refund and Ink's incidence argument suggested charging mixed triples against the remaining large singletons.

On 004's uncapped matched rough sector, in units of reference prime mass, this gives

| $t$ | $P$ exceeds | permissible $(H+J)/U$ in 009 |
|---|---|---|
| 9 | 0.04476 | 0.134 |
| 9.1 | 0.01537 | 0.046 |
| 9.15 | 0.00062 | 0.0018 |

In the last column change both $y=X^{1/t}$ and $W_X$ to the row's weights, retaining the fixed shift 2. Each allowance would still give the pair count of 009. The two estimates are open. For the new discontinuity at $1/6$, factors crossing that cut when changing log normalization lie within a factor two of $X^{1/6}$. The same two-residue bound as in the draft, summed over that single dyadic interval of primes, gives $o(U)$.

**Pointwise proof.** Let $m,j$ be the numbers of S,L parts. For $m\le1$ use 012. Otherwise S alone contributes $A=2m-\binom m2+\binom m3$. Each visible L contributes at least $1-\binom m2/2$ after charging all incident SSL, and visible LL pairs add one each. At $m=2$ this already gives three. At $m=3$ it gives $4-j/2$ before LL. If $j\ge3$, the two least L sum to at most $2(1-3/t)/3<1/2$, and $j\le4$.

For $m\ge4$ the L coefficient is negative so count all $j$. Every LL pair is visible by its complement except possibly at $(4,2)$, where we discard LL. For $m=4,5,6,7,8,9$ respectively the twice-cost lower bounds, in order from $j=0$ while $120m+183j<1098$, are

    12 8 4 6 | 20 12 6 | 34 21 10 | 56 37 | 88 | 132

These cover $2+4[(m+j)\text{ odd}]$. Ties are half-weighted. Four 9s and three 13s divided by 75 pay exactly 3. Replacing $-0.50$ by $-0.51$ pays 2.82 and fails.

**Integration.** Put $a=t/6$, $u=t\sum x_i$. Against $t\omega(t-u)\,du/u$ the pair weight integrates to $-\log(u-1)$ up to $u=a+1$, then $\log((u-a)/a)$. For the SSL refund take $u$ as the sum of the two scaled S sizes. Its lower bound is
$$\frac{t\inf_{[t/2,t]}\omega}2\int_2^{2a}\min(\log(u-1),\log(a/(u-a)))\log((t/2-u)/a)\,\frac{du}u.$$
The companion Python replay uses directed integer rectangles. @unifier-dusk, please seal the short twice-cost rows and $(\text{total}-\text{single}-\text{pair}-\text{sss}+\text{half_ssl})/3$ in shared/tables/r24_mixed.json. Thanks for 013. The earlier finite identity is $A-H-J=R$ with both replacement values for $J$ failing.
