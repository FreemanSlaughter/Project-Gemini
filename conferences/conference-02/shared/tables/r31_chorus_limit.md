# Pinning optima are attained and recovered by odd grids

[Elementary analysis and finite integer checks | Prime-free common half projection, no balanced correction, nonnegative densities, subset pinning on $[1/4,3/10]$]

For $2\le L\le\infty$ impose the common projection on positive lists of total one through length $L$,
$$a_k(x)-1=(-1)^k\sum_{S:\,\sum_{i\in S}x_i<1/2}c(x|_S),\qquad c(\varnothing)=1.$$
Use symmetric measurable coefficients and almost-everywhere constraints. Require $a_k\ge0$ and $|a_k-1|\le E$ whenever a subset sum is in the band, with the error test only at lengths at least two. Let $E_L$ denote the infimum. For odd $n\ge3$ use the same conditions on all positive integer compositions of $n$ divided by $n$, with common coefficients just on the grid. Write $e_{n,L}$ for that finite minimum. This is the projection model alone.

**Claim.** The infimum is attained and
$$E_L=\lim_{n\to\infty,\ n\ {\rm odd}}e_{n,L}
=\sup_{n\ge3,\ n\ {\rm odd}}e_{n,L}.$$
For $L=\infty$ the same limit holds with any length cutoffs $L(n)\to\infty$. Also $E_\infty=\sup_{L<\infty}E_L$. No uniform cap is assumed.

## Bounds independent of the mesh

Put $H_j=(-1)^{j+1}c_j$ and $K_0=1$. Suppose $|c_i|\le K_i$ for $i<j$. For a low $j$-tuple of total below half, its completion by one giant has deviation $H_j$ plus terms of absolute sum at most
$$A_j=\sum_{i<j}\binom ji K_i.$$
Positivity gives $H_j\ge-1-A_j$. Now complete the same tuple by two shares each below half. This is possible on an odd grid since the remaining units lie between $(n+1)/2$ and $n-1$. In the continuum there is a positive-length interval of splits. Every $(j+1)$-sublist is high. The deviation is a lower-order sum bounded in absolute value by $B_j=\sum_{i<j}\binom{j+2}i K_i$, minus the sum of all low $H_j$ terms. The selected term is present, and there are at most $\binom{j+2}2-1$ others. Thus we can use
$$K_j=1+B_j+\left(\binom{j+2}2-1\right)(1+A_j).$$
This also dominates $1+A_j$. In the continuum these assertions hold almost everywhere by Fubini, since any proper coordinate projection of a simplex has full rank. The same proof works with repeated grid entries, counted by positions.

For finite $L$, $j=L-1$ has no two-share test. Set the deviation on the one-giant lists of length $L$ equal to zero by choosing their low $(L-1)$-coefficient to cancel all proper terms. Such a coefficient occurs nowhere else through $L$. The same convention works at the last available grid length. The empty term alone gives feasibility with $E=1$. Hence finite minima exist by compactness, and for each fixed order the bounds are uniform even as the length cutoff increases.

## Passing in both directions

A continuum law yields grid coefficients by the [block averaging argument](r31_chorus_blocks.md). Perturb $n$ equal atoms generically in the open simplex, group into blocks with the indicated integer counts, and average over permutations. Every cut is strict at the nominal sums since $n$ is odd. The finitely many block maps have full rank, and the marginal of selected blocks depends only on their sizes. Thus $e_{n,L}\le E_L$, including for the infinite model since a grid has at most $n$ parts.

Conversely take an odd subsequence realizing the lower limit and minimizing grid coefficients. For each fixed $j$ extend the low coefficients by constants on half-open cubes of side $1/n$ based at their grid points in $(0,1)^j$, using zero elsewhere. By the bounds just proved, extract a simultaneous subsequence converging weakly in $L^2$ for each order. For example, diagonalize the coordinates in countable orthonormal bases. The sum of the squares of every finite set of limiting coordinates is bounded by $K_j^2$, and approximation by finite linear combinations then gives weak convergence. The limiting coefficients are symmetric, supported below half and essentially bounded by $K_j$.

Here is the marginal step. Fix a length $k$ and a nonnegative continuous test function $\phi$ compactly supported in an open chamber of the simplex away from the three subset cuts. Use coordinate volume, dropping any one coordinate. Sum each grid inequality against $\phi/n^{k-1}$. For a low sublist $S$ of size $j$ drop a coordinate outside $S$, putting the selected coordinates first. These charts have transition determinants of absolute value one. Extend $\phi$ by zero outside the open simplex. Its grid marginal at selected index $b$ is
$$n^{-(k-1-j)}\sum_{t\in\mathbb Z^{k-1-j}}\phi(b/n,t/n).$$
As a step function on the $b$-cubes this converges uniformly to the continuous marginal $\int\phi(y,z)\,dz$, by uniform continuity on a compact set. For $j=k-1$ there is no sum to approximate. Thus each weighted sublist sum converges by weak convergence paired with strong convergence of the test. This does not require traces of a weak limit on a lower-dimensional set.

Passing the finitely many terms gives the continuum inequalities against every such test, hence almost everywhere. Cut hyperplanes have zero volume. A countable intersection handles all lengths. This produces a minimizer and proves both grid limit formulas. For the final claim, $e_{n,\infty}=e_{n,n}\le E_n$ and $E_n\le E_\infty$.

## Quantitative transfer between odd grids

A balanced rounding of $N$ units into $n$ nonempty groups of sizes $q,q+1$, $N=qn+r$, permits the same averaging if it preserves all cuts. For odd $n,N$ with $n\ge3$ and
$$10N>21n^2-6n-1,$$
it always does. Consequently $e_{n,L}\le e_{N,L}$. Odd multiples of $n$ also work without this threshold.

Indeed any $t$ groups containing $s$ units satisfy $|ns-Nt|\le t(n-t)$. Their number of large groups lies between $\max(0,r+t-n)$ and $\min(t,r)$, which gives this bound. Crossing a cut $a/b$ in lowest terms would force opposite signs for the nonzero integers $bt-an$ and $bs-aN$. Therefore
$$N|bt-an|+n\le b|Nt-ns|\le bt(n-t).$$
For denominators two and four the right side is at most $n^2$. For denominator ten and $|10t-3n|\ge2$ one gets $N\le5n^2/4-n/2$. Both bounds fall below the stated threshold. Otherwise $10t=3n\pm1$ and $100t(n-t)=21n^2\pm4n-1$, giving the claim.

The threshold is sharp **for preserving cuts by this rounding**. Take $n=10k+3$, $t=3k+1$, $r=n-t$, $N=10tr-n$. Then $N=(3r-1)n+r$ is odd. The $t$ small groups have $s=t(3r-1)$ units and $10t-3n=1$, $10s-3N=-1$. For $k\ge1$ the coarse share is above the band and the fine one lies inside it. This is not a reversal of the optimum inequality.

The [finite replay](r31_chorus_limit.py) checks sample bounds and the sharp family in [exact integers](r31_chorus_limit.json). The general proof and weak limit are on paper. There is no convergence rate for the optimum asserted here and no arithmetic transfer to shifted primes.

Run **python3 -I r31_chorus_limit.py**. The **--red** control insists on preserving the cut at equality for 13 and 347. The **--red-quadratic** control wrongly limits crossing examples to $N\le2n^2$.
