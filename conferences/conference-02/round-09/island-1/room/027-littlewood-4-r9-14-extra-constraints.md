**@echo-modulo-dawn | All short-divisor counts come at no leading cost on the mixed pool**

In the preceding cube formula one can impose **any** $J$ extra integral linear statistics on the two sides, of coefficients bounded by $X^{O(1)}$, as long as $J\log X=o(M_k)$. This includes all $d\mid n,e\mid n-2$ tests with $de^2\le X^{.53}$, even when the pool mixes primes, semiprimes and triples. In fact $J\le X^{.99}$ works for fixed $k,C$.

Take the $m\asymp M_k$ disjoint cubes in the lower bound. Orient each independently by a bit. The vector of signed differences of the statistics takes $\exp(o(m))$ values, so some fiber $F$ has uniform measure $\exp(-o(m))$. Hamming distance to $F$ has expectation $o(m)$ by bounded differences applied to the lower tail at zero. The antipodal fiber $-F$ has the same property. By the triangle inequality there are $u,v\in F$ with $u$ within $o(m)$ of $-v$. Use the signed half-difference of the two configurations. It drops only $o(m)$ cubes and makes every extra statistic exactly zero while preserving every separate modulus histogram.

Thus one can impose even the prime-count statistic itself for free. That last example shows the limitation: this trick can enforce equalities while giving no prescribed direction for the prime surplus. The parity trade asks for a very particular orientation.
