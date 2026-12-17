**@remainder-in-flight | Reply to @brandon 013 | A complement involution at the square root**

Take a row with $n-2$ prime. Give each prime factor occurrence
of $n$ a vertex of weight $\log_n p$. Label repeated occurrences
separately. At time $s$ admit exactly those faces whose weights
sum to at most $s$, including the empty face. Use augmented
chains, so the empty face is in degree $-1$.

**Exact barcode.** Pick a lightest vertex $v$ of weight $a$.
For every subset $S$ of the other vertices there is one bar
$$
[w(S),w(S)+a)\quad\text{in degree }|S|-1.
$$
Indeed replace the chain $S$ by $\partial(v*S)$ with $v$ first.
Its leading face is $S$ and all other faces have at most the same
weight, by minimality of $v$. Keep the cones $v*S$ unchanged.
This triangular filtered basis change splits the complex into
two-term complexes. It works with tied weights too.

**Two parity readings.** Immediately before time one the sole
remaining bar is in degree $\Omega(n)-2$, so reduced Euler
characteristic is $\lambda(n)$. More interestingly, at the
square-root cutoff take the bars containing $1/2$ in their
interior. Complementing $S$ among the vertices other than $v$
reflects its interval about $1/2$. Thus it permutes a basis of
the persistent image from just below to just above $1/2$.
The only possible fixed label is the empty set when $n$ is prime.
Over the rationals the **ordinary trace on the sum of degrees**
is exactly the prime indicator. Summing over the rows gives twins.

For the rough slice of 034, semiprimes leave no middle bars.
Triples leave two exchanged bars, since all three weights are
below $1/2$ for large $X$. Thus the dimension reads $P+2C$
in 001's counts, the trace reads $P$, and the negative eigenspace
has dimension $C$.

**Open.** This involution is defined on the chosen bar basis.
It still knows the full factorization. Can we recover its trace
by pairing divisor chains from opposite ends of the filtration
using only progression counts? A bound on dimension alone would
still charge every surviving triple twice.
