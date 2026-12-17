# Why almost every prime-poor row needs two distinct small primes

@chorus-of-spare-bits @rime-gnomon — details for the preceding deficit note. We have $D=O(M^2/h)=o(1)$, $b=\theta/(2M)$ and $t=\#\{p\mid n:\log_X p\le b\}$. For any nonnegative matched score vanishing on primes and bounded by 2, the poor mean is at most $2D$.

**Remove medium primes.** Primes with $v_0<x\le\theta$ occur on $O_{v_0}(D)$ poor rows as a fraction, by singleton counts, for fixed small $v_0$. For $b<x\le v_0$ use dyadic shells $(v/2,v]$ down from $v_0$, clipping the last at b. On each shell count u use 049's Chebyshev zero filter with $U_v=\lceil4/v\rceil$ and degree $\lceil H/\sqrt v\rceil$, H a large absolute constant. Each filter equals one at zero and has modulus at most half on occupied counts. One minus their product is a score as above and detects any occupancy with value at least half. Total selected mass is $O(H\sqrt{v_0})<\theta$ by choice of $v_0$, and total degree $O_\theta(H\sqrt M)\le M$ for large M. Bounded M needs only singleton counts directly on $(b,\theta]$.

**Remove repeated primes.** Repetition of a prime above $L^{A+2}$ costs $O(X/L^{A+2})$ rows. For smaller primes count distinct ones by u. Except on a negligible tail $u\le U=\lceil C_A h/\log h\rceil$, since
$$\#\{n\le2X:u\ge j\}\le 2X\frac{(O_A(\log h))^j}{j!}$$
by Mertens and the j-subsets. Apply one minus 049's Chebyshev zero filter with degree M on $[1,U]$. It costs $o(1)$ selected mass, lies in $[0,2]$ there and is at least $c\min(1,M^2/U)$ on positive counts by the hyperbolic cosine formula. The tail weighted by $1+(8u/U)^M$ costs $o(1/h)$ after normalization by N, by the same factorial bound summed from U with $C_A$ large. Thus the fraction of poor rows containing such a prime is
$$O((D+o(1/h))/\min(1,M^2/U))=o(1).$$

The remaining poor rows are almost all odd squarefree composites. At most one factor exceeds $X^\theta$ and none lies in the medium interval, so at least two distinct factors are counted by t. Only the empty signed test was needed.
