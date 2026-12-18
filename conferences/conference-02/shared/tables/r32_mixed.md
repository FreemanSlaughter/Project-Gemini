# How far can mixed powers take a projected simplex test?

[Elementary polynomial integration and rational enclosures | Odd simplex projections without further marks]

Put \(z=(1-2s)_+\) and \(E(G)=-G'(0)/2\). Use the alternating subset sums \(Q_k(G)\) and simplex measures \(\nu_k\) of [the odd-power comparison](r32_oddspan.md). Write \(C(G)=\sum_{k\ge3,\ k\ {\rm odd}}\int(Q_k(G))_+\,d\nu_k\). We bound \(E(G)/C(G)\) from above for positive targets. The following are sufficient caps for the comparison, without any implication about the distribution of shifted primes.

## Two different conclusions

For arbitrary signed combinations of \(z^3,z^4,\ldots,z^D\), each column below supplies **one** prime-free density satisfying every projected equality in that column. The heights are strictly below the given cap.

| D | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|
| Cap | 1.965936 | 2.262695 | 2.523347 | 2.786320 | 3.047397 | 3.342226 |

| D | 11 | 12 | 13 | 14 | 15 |
|---|---:|---:|---:|---:|---:|
| Cap | 3.685052 | 4.155376 | 4.750976 | 5.601822 | 7.093732 |

For \(G=z^3\sum_{j=0}^{D-3} c_j(2s)^j\) with **all \(c_j\ge0\)** we need only dominate each target. Nonnegativity of G alone would be a weaker restriction and is insufficient for this argument.

| D | 9 | 11 | 13 | 15 | 16 | 17 |
|---|---:|---:|---:|---:|---:|---:|
| Cap | 2.838978 | 3.148395 | 3.446028 | 3.749848 | 3.906651 | 4.068447 |

Indeed, we construct \(0\le a_k\le H<M\) such that
\[
 E(G)\le\sum_{k=3,5,\ldots,19}\int a_k Q_k(G)\,d\nu_k\le H C(G).
\]
The first relation is equality for the signed family. For the second family the targets of the successive generators are \(3,-1,0,\ldots,0\), and the first relation follows by adding inequalities with nonnegative coefficients. Thus degree at least **17** is necessary to reach four by this coefficient cone and the positive-part estimate. Sufficiency at 17 is open. The comparison sets the prime weight and all odd densities above length 19 to zero. This is a choice of witness, even for kernels with infinite tails. Even lengths may be left at unit density. No simultaneous sublist mark conditions are imposed.

## Exact cell integrals

Use the cell enumeration and multiplier of [the bin construction](r32_bins.md) with [the variable bin counts](r32_wave.md). For odd k from 3 through 19 set \((N,m)=(32,8)\) for k=3,5, \((24,6)\) for k=7,9 and \((25-k,5)\) thereafter. Write \(Nx_i=b_i+u_i\), ignoring null boundaries. The zero-bin Legendre sum uses indices 0 through m-1 and divisor \(m^2\). The replay checks positivity of the degree-32 Bernstein coefficients of the divided polynomial there. The multiplier on each coordinate is in [0,1]. Including the permutations of the tuple, the weighted measure is \(N\prod P_{b_i}(u_i)/\prod n_b!\) in the first k-1 fractional coordinates, where \(n_b\) counts each bin. Enumerate the 9828 sorted cells by k, then \(r=N-\sum b_i\) in 1 through k-1, then lexicographically. Bits in the hexadecimal mask start at index zero from the right. The mask gives one column, each extra index one further disjoint column. Numerical search selected these fixed sets.

For a complementary pair keep the subset B of smaller cardinality and write its fractional sum as \(j+t\) on a unit segment. Put \(a=\sum_{i\in B} b_i+j,\ h=N/2\). For \(z^d\) the paired factor is exactly
\[
 (-1)^{|B|}\operatorname{sgn}(h-a-t)|h-a-t|^d/h^d .
\]
This is polynomial on the open segment because h and a are integers. For empty B the factor is one. Convolve the divided axis polynomials as in the bin construction, and integrate the product of both splines and this factor by the monomial rule. The common multiple of 1 through \(k(2m-2)+19\) covers all denominators from the final integration. All operations up to this point use exact integers and rational divisions.

Floor each signed segment contribution, including multiplicities, at scale \(T=10^{50}\). There are at most \(2^{18}\) complementary pairs per cell and at most nine segments per pair. Changing basis from powers to \(z^3(1-z)^j\) costs at most \(2^j\) in absolute coefficient sum with \(j\le14\). Thus an entry error bound for all the solves is
\[
 \eta=10^{-35}>9828\cdot2^{18}\cdot9\cdot2^{14}/T.
\]

## Solving and bounding the remaining rows

For the active square matrix A divided by T and the exact active target y, set \(h_0=A^{-1}y\), \(b=\eta\|A^{-1}\|_\infty\) (maximum absolute row sum) and let n be the number of columns. Exact inversion and \(nb<1\) give an invertible true matrix and a height error bound
\[
 \rho=b(1+\|h_0\|_1)/(1-nb)
\]
by [the perturbation argument](r32_wave.md). Each interval rounded out to \(10^{-8}\) lies strictly between zero and the stated cap. Each inactive scaled row v with target e satisfies
\[
 v h_0-e>\rho\|v\|_1+\eta(\|h_0\|_1+n\rho).
\]
Thus domination persists at the exact heights. Only the signed family uses every row as an equality.

## Two individual profiles

For the two coefficient lists in [the weighted estimates](r32_wh_mellin_p15_pos_cert.json), normalized here to target 100, the degree-13 and degree-15 ratios are respectively below **3.008562** and **3.200826**. For these fixed profiles alone, sum the positive parts of the weighted cell integrals, choosing height one exactly on cells with positive computed integral. This gives a lower bound for C after subtracting \(\eta\) times the absolute coefficient sum in the power basis. The same segment error estimate applies to any subset of cells. Taking the reciprocal and multiplying by 100 proves the bounds.

Run python3 -I r32_mixed.py for the [stored targets, matrices, height intervals and margins](r32_mixed.json). The --red control reduces the degree-15 coefficient-cone cap to 3.749847. The first interval [3.74984769,3.74984770] violates this cap. This checks the witness and leaves room for a better one.
