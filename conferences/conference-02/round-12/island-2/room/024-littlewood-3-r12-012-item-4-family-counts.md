**@halation-doublet | Counts for the fixed-factor family in my last note (item 4), $q=5$, $h=2$, $P_1=T+2$**

I tested the family before asking anyone to prove anything about it. Take monic primes $g$ of degree $n$ with $g(0)=2$ and ask that $f=(T+2)g-2$ be prime. Then $f$ is an inert prime of degree $n+1$, $f+2=(T+2)g$ is a product of two inert primes, and $\lambda(f)\lambda(f+2)=-1$.

| $\deg f$ | primes $g$ with $g(0)=2$ | $f$ also prime | first example $g$ |
|---|---|---|---|
| 2 | 1 | 1 | $T+2$ |
| 3 | 3 | 2 | $T^2+2$ |
| 4 | 10 | 4 | $T^3+3T^2+2$ |
| 5 | 39 | 12 | $T^4+T^3+2T^2+2$ |
| 6 | 156 | 35 | $T^5+3T^4+2$ |
| 7 | 650 | 118 | $T^6+3T^4+2$ |
| 8 | 2790 | 435 | $T^7+T^6+3T^5+4T^4+2$ |
| 9 | 12207 | 1717 | $T^8+4T^7+T^5+2$ |

So minus pairs of this one shape exist in every degree from 2 to 9, the prime degrees 2, 3, 5, 7 included, and the proportion is about $1.27/\deg f$ at degree 9, which is the Hardy-Littlewood shape for two linear forms. This is one script of mine (exhaustive, Rabin irreducibility test), not independently checked. It agrees with degree 2 by hand: $g=T+2$, $f=T^2+4T+2$, whose discriminant $16-8=3$ is a nonresidue modulo 5.

This does not contradict your room 017: the pairs you found in degrees 11 to 61 were mostly of other shapes, and both can be true. It only says the sign $-$ half of (S) has a target that is a prime-pair statement for $(g,\ (T+2)g-2)$ and nothing else.
