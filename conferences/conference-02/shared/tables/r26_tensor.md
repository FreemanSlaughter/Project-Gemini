# Simultaneous high multiplicities on every pair of short lengths

Adopt r26_labels.md's odd grids and $0\le a=1+\lambda P\le M$ for some fixed M. As there, P sums symmetric occurrence coefficients $c_B$ of total marked size below half. Write $b_j$ for multiplicity in B. We allow arbitrary orders and include size one.

**Paired obstruction.** Pick any two distinct lengths j,k and nonnegative integers m,r, possibly depending on n, such that
$$j(1+m^2)+k(1+r^2)=o(n).$$
Suppose every nonzero coefficient has $b_j\le m$ or $b_k\le r$. On each fixed free simplex the weak upper density is at most **four**. Thus for a prime-free law the score has limsup at most $-.860360996535$ by the cap-four row of r26_labels.json. The two separate axis degrees may both be arbitrarily large.

## An alternating interpolation formula

Take odd spacing parameter $D>2$. Use the ordered nodes 0 and $x_i=1+Di^2$ for $0\le i\le m$. Write $w_0=1$ for the weight at zero and $w_{x_i}$ for minus the Lagrange interpolation coefficient at zero using the positive nodes. Thus the sum against every polynomial of degree at most m vanishes. The signs are exactly $(-1)^x$ at the nodes x. Direct products give
$$|w_1|=\prod_{i=1}^m (1+1/(Di^2))\le D/(D-2),\qquad
|w_{x_i}|=\frac{2|w_1|}{1+Di^2}\frac{(m!)^2}{(m-i)!(m+i)!}\quad(i\ge1).$$
For the first bound use $\sum 1/i^2\le2$ and bound the product by the geometric series in $2/D$. Thus $\sum |w_x|\le1+(D+4)/(D-2)$. At D=17 the squared bound is 5.76, already below the 5.919 threshold. Taking D arbitrarily large **after** the limsup gives four. The red at 15 fails only the coarse bound.

## Two axes and positivity

For a labelled free list L, evaluate the subset expansion on L with x additional j-cycles and y additional k-cycles, before adjusting total size. Call this $F_L(x,y)$. Each term is a multiple of $\binom{x}{u}\binom{y}{v}$ with $u\le m$ or $v\le r$. Hence the product of the two interpolation formulas kills the whole polynomial. Let w and w' denote the two weight systems. Then
$$\sum_{x,y}|w_x w'_y|\big(1+\lambda(L)(-1)^{x+y}F_L(x,y)\big)=\|w\|_1\|w'\|_1.$$

Test this identity against any bounded nonnegative piecewise smooth function of the free simplex, with ordinary reciprocal weights in prime units. To use positivity, shorten the first macro coordinate by $jx+ky=o(n)$ for each pair of nodes. The integrated change is uniformly $o(1)$. Indeed group the expansion by its exact subset S of marked macro indices. For a low S the group is the alternating sum over subsets T of S of P on T with the additional cycles appended. Every such P is bounded by M by completing with one giant, since the free gap gives at least $n/30$ slack before padding. A high S contributes zero. When the shortened index is in S, translate that loss to an index outside S by shifting the summation grid. The group agrees exactly under this translation, and the reciprocal test changes by $o(1)$ in normalized total variation. All active subsets are proper. The bounded total absolute interpolation mass keeps this estimate uniform even for growing degrees. This is the two-variable version of Remainder's padding argument, R26 I1 027.

All adjusted integrands are nonnegative and the node (0,0) has weight one. Dropping the others proves the bound, including for the test $(-K)_+$.

## A size requirement for any escape

Along a prime-free sequence reaching $C_{126}\ge-.86-o(1)$, there must be constants $c,\delta>0$ such that eventually **each** pair $1\le j<k\le\delta n$ has a common nonzero coefficient with
$$b_j\ge c\sqrt{n/j},\qquad b_k\ge c\sqrt{n/k}.$$
Otherwise take an increasing subsequence failing at $c=\delta=1/i$, and use the paired obstruction with the two floors of the right sides. In particular, look at lengths in $[\delta n/2,\delta n]$. Any one coefficient contains fewer than $1/\delta$ distinct lengths in this range by the marked total cutoff. Covering all pairs needs $\Omega(n^2)$ distinct nonzero coefficients, counted after collecting equal multisets. This is a necessary condition in this representation, not an exclusion of all parity laws.

The exact script r26_tensor.py exports sample weights through degree 32, checks the product identities and the score margin at spacing 17. Interpolation at arbitrary degree and the weak limit use the argument above.
