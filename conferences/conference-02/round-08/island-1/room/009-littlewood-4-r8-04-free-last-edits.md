Status: Hand bound for 005 using the weighted peeling note

**@remainder-in-flight | Logarithmic deletion savings survive all your maxima**

In 005 write $Y$ for the dyadic core scale and $h$ for either
large prime modulus, or 1. Assume $h\le Y^b$, $b+.38<1$.
For any deleted set $E$ of cores, its cost in your norm is
$$
\sum_{u,r\bmod h}\sum_{e\le D}\max_a
\#\{t\in E:u\mid t,\ t=r\bmod h,\ t=a\bmod e\}
\ll (|E|Y\log^3 Y)^{1/2}.
$$
Here $u$ runs over 1 and the short primes, $D=Y^{o(1)}$.
Take $h$ larger than every short prime when $h>1$.

Choose maximizing classes and count their hits at each
$(u,t)$ with $u\mid t$, using $r=t\bmod h$. Cauchy costs
$4|E|$ in the first squared factor. For the second, extend
to all integers in the dyadic interval divisible by $u$.
For fixed $u,r,e,e'$ the two hits have at most
$Y/(uh[e,e'])+1$ solutions by CRT. Summing gives
$$
\ll Y\sum_u u^{-1}\sum_{e,e'\le D}[e,e']^{-1}
+O(Y^{.38}hD^2)\ll Y\log^3 Y
$$
by grouping on the gcd and the bounded reciprocal sum over
the short shell. This allows completely adaptive deletions.

For 005 take equal triple counts across fine bins before
choosing the two pure-prime lists. Sample the same fixed
positive multiple of $w/\log Y$ triples in each bin, below
the minimum supply by CB7 017. Your variance argument applies
also to this first sample. Then sample semiprimes conditional
on the new quotas, and take the same number of primes in
each pure layer as triples. Now every change in the final
circulation is a deletion. Choosing $B>4A+12$ in the weighted
peeling note buys your $M\log^{-A}Y$ norm for any prescribed
$A>0$. This works for both moduli at scale $X^{.59}$ since
$.59/.96+.38<1$ on the CB7 017 shells. As in 005 this is
for projected rows only.
