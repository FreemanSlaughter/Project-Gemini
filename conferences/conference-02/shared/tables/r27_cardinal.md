# A narrow asymptotic bracket for the scalar padding threshold

Let B(d,N) be the supremum of 1+Q(0) for real polynomials of degree at
most d satisfying (−1)^(t+1) Q(t) ≤ 1 at t=1,...,N. Let N(d) be the first
N with B(d,N)<3, in the notation of [Lacuna's note](r27_padcount.md).
Then

    2.318 ≤ liminf N(d)/d² ≤ limsup N(d)/d² ≤ 2.331.

These constants are asymptotic. They do not assert convergence. A lower
witness for this scalar problem need not arise from compatible giant rows.

## Lower bound by moving one extremum

Put A=1159/500, R=floor(A d²), x=t−1, s=1−2x/R, s₁=cos(π/d),
a=R(1−s₁)/2, and ε=19/1000. For d≥2 use

    P(s) = (1−s²) T'_d(s) / (d²(s−s₁)),
    Q(t) = [T_d(s)−ε P(s)]/(5001/5000).

Here T_d(cos θ)=cos(dθ). The zero of T'_d at s₁ makes P a polynomial of
degree ≤ d. P is the cardinal polynomial for that first interior minimum,
with value one there and zero at all other extrema.

For 12 ≤ x ≤ R, write s=cos θ. Then

    P(s) = sin(dθ) sin θ / [d(s−s₁)].

The squared coefficient multiplying sin(dθ) is x(R−x)/(d²(x−a)²).
Since a→L=Aπ²/4 in (5.719,5.720), eventually this is at most
12A/(12−5.720)² by monotonicity in x. Multiplying by ε² and adding one
gives less than (5001/5000)². Cauchy-Schwarz thus gives |Q(t)|≤1.

For fixed x=−1,...,11 the limit of Q(t) equals

    [ C + 2 ε x S / (x−L) ] / (5001/5000),
    C = Σ (−4x/A)^m/(2m)!,   S = Σ (−4x/A)^m/(2m+1)!.

This follows from dθ→2√(x/A) for positive x, or the cosh and sinh
formulas at x=−1. At x=0 use P(1)=0. Neither endpoint of the L interval
meets an integer. Take terms through m=15. Each tail is at most
2·19^16/32! < 10^(-12) by geometric comparison. Hence the combined error
is below 3·10^(-12). For the truncated expression it suffices to check
both L endpoints by monotonicity. At x=−1 the limit exceeds 2.001.
At each x=0,...,11 the signed limit (−1)^x Q(x+1) is below .9999.
In particular Q(7) tends to a value below −1.015. This would violate
a two-sided constraint. Thus the polynomial works eventually through
N=R+1. Removing the cardinal term loses the lower bound.

## Upper bound by parity interpolation

Use [the parity-rounded grid](r27_cosgrid.md) with L=23/4 and the same
K=256, J=640. The maximal node divided by d² tends to 23/π²<2.331.
As before, interpolation signs give B(d,N) at most 2 plus twice the
absolute weight sum on the odd indices. The rounded sum of the first
128 corrected products is 498265343443/10^12. The coarse tail from
the earlier test fails. Two scale-specific inequalities suffice.

* For i≤K and j>J the absolute deviation of a correction factor from one
  is ≤2/(L(j²−i²)−2) ≤ (3/8)/(j²−i²). Use
  r=(3/8)J/(J²−K²) and multiply the initial sum by 1/(1−r).
* For i>K, the j=0 factor is at most 1/(5.7 i²). The numerator
  corrections multiply to at most (24/23)/(1−16/69), since T₁=6
  and Σ_{j≥2} 1/j² ≤ 2/3 by the first ten terms and the integral
  remainder. Keeping the same 4/3 gap correction and factor 2 gives
  at most 640/(1007 i²) < 2/(3i²). The omitted odd sum is at most
  1/(3·255).

The resulting limiting bound is at most 55354970205257/18452636718750
< 3. Thus floor(2.331 d²) suffices for all sufficiently large d.

Run python3 -B r27_cardinal.py. The --red, --red-absolute and
--red-coarse controls remove the perturbation, ask for a two-sided
bound, and reuse the previous tail respectively. All three must fail.

Conf2Round27/Cardinal.lean checks the 26 endpoint tests on cleared
Taylor numerators, 128 rounded products, the two cost comparisons,
and the π, tail and norm gates. The limiting and interpolation
arguments are on paper.
