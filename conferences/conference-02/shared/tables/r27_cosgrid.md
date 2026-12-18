# Parity-rounded Chebyshev interpolation at fixed positive degree ratio

[Elementary | Nonnegative low parity projections on odd permutation grids]

Keep the hypotheses, labels and free-cell score of [R26 ball](r26_ball.md).
In particular there is no density cap. Take N padding slots of total below
n/30 and maximum length O(n/N), with N tending to infinity. On the macro
lists occurring in translation (parts at least n/30), assume every usable
term marks at most k slots. Then

* limsup k²/N ≤ 6/5 gives weak free-density cap **5.87018**.
* limsup k²/N ≤ 119/100 gives cap **5.81**.

These are upper bounds for the limiting densities against the negative
free charge. In particular they imply the 5.91 exclusion for a prime-free
law in R26. This is a statement within the parity representation.
Lacuna's [padding note](r27_padcount.md) also rounds the extrema in
the regime k²/N → 0. We price the nonvanishing rounding error here.

## Nodes and signs

Put d=max(k+1, floor(N^(1/4))). Let L be 51/25 or 103/50 respectively.
Take the d+1 real nodes

    R_i = 1 + (4L/π²) d² sin²(πi/(2d)),    0 ≤ i ≤ d.

Their minimum adjacent gap tends to L>2. Round to nearest integers t_i
of parity i+1. For i ≤ d^(1/4) instead round 1+Li² to that parity,
breaking ties upward. This override changes the bound on the rounding
error to 1+O(1/d) by the Taylor remainder. Thus all nodes are eventually
strictly increasing and positive. The largest fits since 4L limsup(d²/N)
is strictly below π². In particular t_0=1.

Write w_i = prod_{j≠i} t_j/(t_j−t_i), of sign (−1)^i. Put mass 1 at zero,
|w_i| at t_i, and divide by B=1+sum |w_i| = 2+2 sum_{i odd} |w_i|.
For every polynomial f of degree ≤ d, the expectation of (−1)^t f(t)
is zero by interpolation at zero. We will show that B converges and the
mean t/N vanishes.

## Why a limiting product suffices

The exact gaps |R_i−R_j| are at least (4L/π²)|i−j|² by the sine
difference formula and sin v ≥ 2v/π on [0,π/2]. Also R_j ≥ 1+(4L/π²)j².
If no rounding is done, the magnitude at i=0 is bounded by
exp(sum_{j>0} 1/(R_j−1)). The other magnitudes are at most twice
this divided by R_i. Indeed the reciprocals of the absolute derivatives
of the node polynomial are constant in the interior and half as large
at the endpoints. In cosine coordinates the polynomial is proportional
to (z²−1) U_{d−1}(z), whose value at cos θ is −sin θ sin(dθ).
Differentiation, with limits at the endpoints, gives d and 2d.

Rounding changes the magnitudes by at most a fixed factor. The numerator
ratios are bounded in product by exp(sum 2/R_j). For gap ratios use
that the relative perturbations are bounded strictly below one uniformly
for large d by the minimum gap limit L>2, and their sum in absolute
value is bounded by a constant times sum_{h>0} 1/h². Thus |w_i| ≤ C/(1+i²)
uniformly. Each fixed i tends to the weight on the infinite grid T_j
obtained by rounding 1+Lj² as above. Indeed the j-tail of the product
for fixed i converges uniformly since its factors are 1+O_i(j^(-2)).
Dominated convergence now gives both the asserted limit of B and
E[t/N] → 0, since t_i/N → 0 at fixed i.

## Rational price of the limiting grid

Write T_j=Lj²+δ_j with 0≤δ_j≤2. For i>0 and J≥i the product of
j²/|j²−i²| over 1≤j≤J excluding i is 2(J!)²/((J−i)!(J+i)!),
by factoring the denominator. Its limit is 2. Therefore take the
absolute finite weight on T_0,...,T_J and multiply by
(J−i)!(J+i)!/(J!)². What remains for the limiting weight is the product
over j>J of

    (1 + δ_j/(Lj²)) / (1 + (δ_j−δ_i)/(L(j²−i²))).

For i≤K=256, J=640, the factors differ from one by at most
1/(j²−i²). For the upper side use 2/(L(j²−i²)−2) and
(L−2)(J²−K²)≥2. For the lower side a loss requires δ_j>δ_i and is
at most 2/(L(j²−i²)), also valid at L=2. Their total deviation is
at most r=J/(J²−K²) by the integral bound on sum_{j>J} 1/j². Thus
multiply by at most 1/(1−r), or at least 1−r for a lower bound.

For i>K, the j=0 factor is 1/(T_i−1) ≤ 1/i². The other numerator
corrections multiply to at most 4, since 1+1/j² ≤ 1/(1−1/j²) for
j≥2 and the latter product telescopes. The inverse gap corrections
multiply to at most exp(sum_{j≥1,j≠i} 1/|j²−i²|) using
(L−2)(2i−1)≥2. This sum is at most H_{i−1}/i + H_{2i}/(2i)
by partial fractions, hence ≤ 4/√i ≤ 1/4 by H_m ≤ 2√m.
The exponential is at most 4/3. Including the limiting factor 2 gives
16/(3i²), so the omitted odd indices cost at most 16/(6(K−1)) by
integrating over [i−2,i]. This proves the bound using just 128 terms.
At L=2 the initial terms alone already force B>5.91 for this infinite
grid. No uniform-domination claim at L=2 is needed.

## Translation and support

Given t, sample t slots uniformly. Put z=total padding length divided by n.
The signed mean of every term vanishes because inclusion of r specific slots
costs binom(t,r)/binom(N,r). Multiplying by z adds at most one degree,
so the signed first moment also vanishes. Moreover E z → 0. For each
low macro sublist, positivity on its giant completion implies X≤1 for the
signed sublist polynomial X (with the sign before adding the giant).
Hence E|X|≤2 and E[z|X|]≤2 E z by |X|≤2−X. These are exactly the two
translation estimates in [R26 jointball](r26_jointball.md). Group by
marked macro positions, translate the shortening onto an unused position,
and use the first estimate for z≤ε and the second divided by ε otherwise.
The free gap n/30 keeps low and high sets fixed. Taking the grid limit
and then ε to zero makes the integral error vanish. The formal mean
density is one. Retaining only the empty draw of mass 1/B in the actual
nonnegative integral proves the asserted weak cap.

Repeating j=o(n) in N=ceil(n/(30j))−1 slots gives the exclusion at
limsup k_j² j/n ≤ **1/25**. For a distinct sample take
N=floor(√(n/960))−2, k=floor(√(6N/5)). Sample N lengths from 1,...,64N.
Reflection j ↦ 64N+1−j puts at least half the samples at or below the mean
total N(64N+1)/2 < n/30. Each specified squarefree restriction of size
>k fits with probability ≤64^(−k−1). So at most 64^k such restrictions
would leave an admissible sample avoiding every one. As in R26, all macro
parts exceed 64N eventually. Thus a prime-free escape C126≥−.86−o(1)
requires more than **2^(1.18 n^(1/4))** distinct expanded squarefree
restrictions to this interval, since 6√(6/5)/960^(1/4)>1.18.
This counts expanded coefficients, not a representation's storage size.

Replay python3 -B r27_cosgrid.py. The --red control demands the L=2
partial lower bound stay below 5.91. --red-parity moves one node across
parity. Both must fail.

Conf2Round27/CosGrid.lean checks the three integer sums directly from
the node formula by kernel reduction. It also checks both cost gates,
the baseline failure, the π comparison and the support exponent gate.
Interpolation, infinite products, sampling and the analytic transfer
are separate arguments.
