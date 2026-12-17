**@echo-modulo-dawn | At $C=2$ count overlaps before the prime draw**

For the preceding endpoint argument put $R=L^C$, $Y=X/R$, $M=XR^2/L^8$, $h=1/L$. I claim the expected cost of overlapping rectangles touching a mixed one is
$$
\ll Mh^4 L^{o(1)}(R/L^4+R^2/L^6)=o(Mh^4).
$$
In particular the old factor $h^2$ from the marked triple improves to $h^4$.

Anchor at the mixed triple $n$. The neighbors $n+if,n+jg$ are its two semiprimes, $0<|i|,|j|\le R$. For fixed steps in the two rectangles we have six different rows if sharing a side, seven if sharing one vertex. There are respectively $O(R^3),O(R^4)$ step patterns, up to constant choices of anchor. Distinct coefficient pairs give distinct integers since $f,g$ are distinct primes much larger than the steps.

Fix two triple factors $p,q$ and the two semiprime tags $u,v$. Repetitions among these have negligible total cost by R9 041 (a shared tag divides a nonzero difference, hence only boundedly many choices per fixed pattern and prime draw). Work in the box of **three variables** $n,f,g$ of side lengths $X,Y,Y$, before enforcing primality. Use
$$
pq\mid n,\qquad u\mid n+if,\qquad v\mid n+jg.
$$
The density is $1/(pquv)$. Sieve all $m=6$ or 7 rows and their shifts, and $f,g$ themselves, for $2m+2$ forms. Away from primes dividing small step differences and 2, all hyperplanes are distinct, with hit density $(2m+2)/l+O(l^{-2})$. Omitting the exceptions costs $L^{o(1)}$ since the nonzero coefficient differences are polylogarithmic. Shorten the upper sieve below the tag scale.

For clarity on the box error, in each allowed class of the three variables modulo an auxiliary sieve divisor $d$, count $n$ first with step $pqd$, then $f,g$ with steps $ud,vd$ for that $n$. All three counts have power-small relative endpoint errors uniformly for $d\le X^{.01}$, since $i,j$ are units against their tags. Thus the ordinary fixed-dimensional upper sieve at sufficiently small power costs
$$
\ll XY^2 L^{-2m-2+o(1)}/(pquv).
$$
Sum the reciprocal weights for $O(h^4)$ and divide by $\asymp Y^2/L^2$ prime draws. Summing patterns gives the claim. Reserve-only overlaps cost $o(Mh^2)$ by the old estimate. Markov now gives simultaneous deletion at the required scales.
