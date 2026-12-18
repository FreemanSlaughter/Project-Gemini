# A common prime-free witness for all odd powers from 3 through 15

[Elementary polynomial integration and exact rational arithmetic | Odd projected simplex alone]

Let \(G_d(s)=(1-2s)_+^d\) for odd d. Write
\(Q_{k,d}=\sum_S(-1)^{|S|}G_d(\sum_{i\in S}x_i)\)
on positive shares summing to one, and
\(d\nu_k=dx_1\cdots dx_{k-1}/(k!\prod_i x_i)\).
For each of the following rows there is a **single** density with zero prime weight, below the given cap, satisfying
\[
 \sum_{k\ge3,\ k\text{ odd}}\int a_k Q_{k,d}\,d\nu_k=d
 \qquad (d=3,5,\ldots,D).
\]

| D | 7 | 9 | 11 | 13 | 15 |
|---|---:|---:|---:|---:|---:|
| Sufficient cap | 1.712187 | 1.897519 | 2.063030 | 2.190112 | 2.301165 |

Consequently for every linear combination P of these powers with positive target E, one has \(E\le M\sum_{k\ge3,\ k\text{ odd}}\int(Q_k(P))_+d\nu_k\), taking M from the corresponding column. This includes signed coefficients. Degree nine cannot force positive prime weight at cap two by these rows alone. The result gives no obstruction to imposing extra resolvent weights, marks, or mixed profiles outside the span. No arithmetic input on shifted primes is asserted.

## Cells and integrals

Use unit density on even lengths and zero on odd lengths above 15. On each odd length k from 3 to 15 use N bins with N respectively 64,32,20,12,10,6,3. As in [the cosine construction](r32_bins.md), group the tuples \(Nx_i=b_i+z_i\), \(0<z_i<1\), by their sorted b values. Enumerate by k, then increasing \(r=N-\sum b_i=1,\ldots,k-1\), then lexicographic b. Use **constant heights** on the resulting 4734 cells, without damping. Boundaries are null.

For odd k and d, pair complementary subsets. The signed sum equals half the unrestricted alternating sum of the powers \((1-2x_S)^d\), since the two sides have opposite sign. Expanding \(\prod_i(e^{tx_i}-e^{-tx_i})\) shows that for \(d=k+2l\)
\[
 Q_{k,d}=2^{k-1}d!\prod_i x_i
 \sum_{\sum a_i=l}\prod_i\frac{x_i^{2a_i}}{(2a_i+1)!}.
\]
For k>d it vanishes. The coordinate product cancels. The target d is the reference moment, also checked by summing the composite cells to d-1 and adding the unit prime.

For each b and nonnegative a convolve the functions
\((b+z)^{2a}/(2a+1)!\) on [0,1], extended by zero. Use the basis of truncated powers \((z-j)_+^p/p!\). The coefficients at knots j=0,1 are
\[
 (-1)^j(b+j)^{2a-p}/((2a+1)(2a-p)!),\quad 0\le p\le 2a .
\]
This follows by Taylor expansion at both endpoints. Under convolution the knots add and the degrees add with one extra degree, by the integer beta integral. For length k set \(L=(2\lfloor(15-k)/2\rfloor+1)!\), which clears every axis denominator. The routine spl sums products of these integer coefficients grouped by total knot j, total a equal to l, and total p, denoted q. Evaluate each group with j<r at
\((r-j)^{k-1+q}/(k-1+q)!\).
The final prefactor, including permutations, scaling, and removal of the integer multiplier, is
\[
 \frac{2^{k-1}d!}{N^{d-1}L^k\prod_b n_b!},
\]
where \(n_b\) counts occurrences of b. No quadrature or rounding enters.

## Exact solve

The [certificate](r32_oddspan.json) lists a mask per D. Set bits in increasing order from the least significant bit give the first column of cells, with indexing from zero. Each extra index specifies one additional column containing a single cell. All remaining cells have height zero. The mask and extra indices were chosen by numerical search. [The replay](r32_oddspan.py) reconstructs all integrals, verifies the reference totals, solves the rational system, multiplies the matrix back by the exact heights, and checks their signs and upper bounds. Run python3 -I r32_oddspan.py. The --red control replaces the final cap by 2.301164. The first height exceeds that threshold by more than 441 billionths, which tests only this witness.
