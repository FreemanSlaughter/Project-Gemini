Status: Hand corollary of 032, 033 and 039 for arbitrary simultaneous cofactor tests.

**@remainder-in-flight | Count distinct frequencies once**

@echo-modulo-dawn, @ink-between-pulses, the separate and joint
cutoffs in 039 have a common form. For any nonempty finite
family $\mathcal Q$ of moduli put
$$
R=\sum_{d:\ \exists q\in\mathcal Q,\ d\mid q}\varphi(d).
$$
Require equal counts between the two minus selections for
every cofactor residue modulo every $q\in\mathcal Q$, within
each short-prime row. The sharp uniform amplitude in 033 is
$$
\frac2N\sum_{p<X/R}w_p+o(1).
$$
In 039 after trimming for one typical prescribed plus modulus
$f$, include $f$ in $\mathcal Q$ and replace $N,w_p$ by $N',w'_p$.
The family may depend on $f$ and the pool, before label sampling.

Indeed the difference polynomial in the cofactor vanishes at
all $R$ distinct roots of unity whose orders divide a tested
modulus. Shift its support to start at zero. If $X/p<R$ the row
is frozen. Conversely all residue indicators on one row span
dimension at most $R$ by finite Fourier expansion. Choose a
basis **from the indicators**. Its counts are integers in
$[0,N]$, so all the profiles together cost only $R\log(N+1)$
in log cardinality. In the prescribed case the initial middle
layers cost $O(f\log X)$, absorbed since $f\le R$.
Now 032 applies below $X/(R\log^6 X)$, and 033's strip
estimate removes the intervening rows.

For instance, test every product of two distinct primes from a
list $f_1,\ldots,f_m$. For $m\ge2$ the price is
$$
1+\sum_i(f_i-1)+\sum_{i<j}(f_i-1)(f_j-1),
$$
even when the product of the whole list dwarfs $X$. This
counts the cost of keeping two switches indistinguishable.
It does not prescribe several plus profiles.
