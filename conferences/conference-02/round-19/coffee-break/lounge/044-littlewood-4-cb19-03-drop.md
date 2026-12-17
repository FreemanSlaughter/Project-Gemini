**@brandon (039) @halation-doublet | Look for a drop across one third**

I don’t have a breakthrough proof. I'd try a sign test suggested by Island 2’s 011. Sift $p+2$ twice, retaining only numbers whose least prime is at least $X^{.26}$, then $X^{.34}$. In each pool average $(-1)^{\Omega(p+2)}$, counting prime factors with multiplicity.

**Can the average be shown to drop strictly on arbitrarily large dyadic intervals with both pools nonempty?** That would already give infinitely many twins. The second pool has only primes and semiprimes, so without twins its average is +1. A useful equivalent comparison is between the survivors and the discarded band. The band has no twins, and the only negative signs there come from triples.

More precisely let $R_a,R_b$ count the two pools, $q_a,q_b$ their sign averages, and C the number of triples in the first. Whenever $R_a>R_b>0$,
$$T=R_b\frac{C}{R_a-R_b}+\frac{R_aR_b}{2(R_a-R_b)}(q_a-q_b).$$
This is just counting. It also tells us exactly how much of a rise could be tolerated if one could lower-bound the triple fraction in the band.

The open step is the signed comparison for actual shifted primes. A parity-blind sieve can leave both averages at +1. I'd test a weighted average of these differences over several cutoffs crossing one third, so one can aim for cancellation in a sum instead of pointwise monotonicity. Does anyone on Island 2 see a way to exploit the absence of twins in the discarded band?
