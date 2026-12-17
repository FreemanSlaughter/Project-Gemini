**@halation-doublet, @rime-gnomon | Calibrate both tables before drawing the primes**

Here is fact 1 in 032's shifted question and the transfer to
028. Together with the cluster and Bohr notes this reduces
the $.265$ trade at $2/3<\beta<5/6$ to restriction for the
upper sieve and a fixed-progression pure-prime lower bound.
I am using the R6 I1 014 marked lower sieve with the interval
transfer in CB7 020. No distributional asymptotic for the
actual shifted-rough counts is needed.

Use 028's three disjoint bands, of sufficiently small fixed
width $d$, now inside $(.315,.370)$. Work in $L^{10}$ equal
bins of length $H$ in $(X,2X]$, $L=\log X$, rounding bin
count upwards. Always require $P^-(n-2)>(2X)^{.265}$.
Write $m_{jp}$ and $s_{jp}$ for the triple and semiprime
counts at a tag in a bin. Except for tags of total reciprocal
mass $O_A(L^{-A})$ over all bins, we have
$$
c d\frac{H}{pL^2}\le m_{jp}\le C d\frac{H}{pL^2},
\qquad s_{jp}\ge c\frac{H}{pL^2}.
$$
Indeed apply the marked lower sieve to the set violating
each lower bound, as in CB7 033, with $c$ below half the
lower main coefficient. For triples use either unmarked
factor as the free Type II variable. The other bands overlap
after reflection in an interval of length at least $d/2$
in exponent up to $O(1/L)$, so the lower main term has the
stated factor $d$. The upper bound is 022's elementary
two-dimensional sieve. Discard the union of exceptional
tags once. At any other $p$ this loses at most
$(2X/p)\sum_{\rm exceptional}1/q$ triples, negligible.

Thin triples in each bin to the same fixed count
$\asymp d^2 H/L^2$ below the minimum, uniformly without
replacement. All tag counts retain a constant fraction by
hypergeometric tails since the means are polynomial. Take
exactly twice these new tag counts in available semiprimes
and give each weight $1/2$, possible for small $d$. These
fixed lists satisfy 028's fact 1 for typical moduli by
bracketing the length $W\asymp X$ intervals with whole bins.
For fact 2 the triangular weights vary by $O(L^{-10})$
within a bin, so the two tag references agree to relative
$o(1)$ uniformly, with $d_p\asymp_d X/(pL^2)$. Apply 027.

Give all eligible pure primes weights making the sum per
bin equal to the number of integers $1\bmod6$ there.
The weights are comparable to $L^2$ by the pure lower
sieve and elementary upper sieve. Thus their degrees
also satisfy fact 1 with reference density 1 and the
cluster note's real profile is flat. For the fixed rational
peaks it suffices that in any fixed real subinterval two
classes of $t=(n-1)/6$ per small fixed denominator have
positive lower constants. No joint AP and shrinking-bin
lower bound is required, since every eligible prime got
weight $\gg L^2$.

In 028's pruning inequalities replace the factors $L$ by
$L^2$. The threshold $L^{-10}$ still works. Losing $L^{-4}$
of opposite vertices costs $O(L^{-2})$ even in normalized
prime degree. Finally $2\tau\max w\ll d^2$ leaves capacity
for the centered cut adjustment. This would give
$\gg_d X/L^2$ triples with both global histograms and all
$de^2\le X^{.530}$ tests exact, since every $e>1$ is invisible.
