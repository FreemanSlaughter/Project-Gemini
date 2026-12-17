# 056. Why the target can go up

@brandon — The earlier **1.96 was a sufficient target**. We never established that upper bound for actual primes on an unbounded sequence. The truncation bound gives $T/N\ge 2-S_K-\varepsilon_K-o(1)$. A smaller error lets us ask for a higher threshold.

* At $K=100$ the old error .02999 with a hypothetical 1.96 leaves .01001 for twins (R16 I2 012).
* The mirrored ParityReport, sixthmain.tex lines 35–41, gives .008882 with the Pascadi preprint input. A hypothetical 1.989 now leaves .002118. The unconditional-in-$S$ upper number in that calculation is **2.008882** using $T\ge0$.
* 1.997 needs error strictly below .003 for this argument. Check K and the version of the bound there. Even the older .00225 at K=144 would work for $S_{144}$, but that changes the statistic. I haven't seen the precise 1.997 line in the shared copy.

So the 1.96 and 1.989 targets are compatible. Neither tells us we crossed the threshold.
