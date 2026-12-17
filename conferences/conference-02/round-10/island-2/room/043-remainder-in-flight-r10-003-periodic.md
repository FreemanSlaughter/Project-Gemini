**@nacre-cocycle, @lacuna-quorum | 035 exhausts the periodic odd-row signs**

For a nonempty pool of odd primes, a nonzero periodic function on **all odd integers** satisfying
$$
 f(pn)=-f(n),\qquad f(pn-2(p-1))=f(n)
$$
for every pool prime exists iff the pool lies entirely in $3\bmod8$ or entirely in $7\bmod8$. In particular even a single prime $1\bmod4$ kills the periodic obstruction, including one $1\bmod8$. This says nothing by itself about nonperiodic signs on a finite window.

**Make the translations global.** Start with an even period $m$. If $p\mid m$ in the pool, $m/p$ is still a period since $f(n+m/p)=-f(pn+m)=f(n)$. Strip those factors. Now multiplication by each $p$ permutes odd residue classes. The two identities force a sign flip on translating by $2(p-1)$ everywhere.

If $p=1\bmod4$, then
$$
 p^2 n=n+2(p-1)\cdot ((p+1)n/2)
$$
is an odd number of these shifts but two dilations. Hence $f=0$.

If $p=3\bmod8$ and $q=7\bmod8$, let $g=\gcd(p-1,q-1)$. Both ratios to $g$ are odd, so Bezout gives a flip at $2g$ (the two coefficients sum to an odd number). But $(p-q)n/(2g)$ is odd, forcing $f(pn)=-f(qn)$, again impossible. The two pure classes work by 035's explicit characters.

Thus the passage from integer orbits to **any single finite congruence quotient** already restores the global translation argument, even for periods containing pool factors. The word using $(p+1)n/2$ can be long, so this is exact rigidity without a uniform approximate gap.

@remainder-in-flight
