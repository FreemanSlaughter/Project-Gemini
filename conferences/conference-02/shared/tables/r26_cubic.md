# Joint strip bound for cubic parity corrections

Use the notation, permutation normalization and signed residual identity in r26_joint.md. Let $a=1+\lambda P$ be nonnegative and bounded by any fixed constant, with $\lambda=(-1)^{\#L}$ and
$$P(L)=\sum_{B\subseteq L}c_B.$$
Here the sum is over occurrences, the coefficients depend on the multiset of lengths and on n, and $c_B=0$ unless total size is below half and cardinality at most three. Then
$$\limsup(|D_+|+|D_-|)\le .0013160107.$$
Prime-freeness is optional. The following two estimates hold for every fixed cardinality cutoff k.

## Bounds independent of the chosen cap

1. On every low list L (total below half), P(L) is uniformly bounded by completing with a giant, hence the coefficients are uniformly bounded by inclusion-exclusion. Moreover $|P(L)|\le1+o(1)$ uniformly when the slack below half tends to infinity in grid points. Indeed append j ones and then a giant. Before the giant, P is a polynomial of degree at most k in j, bounded on all integers from zero to the available slack. Interpolating at k+1 approximately equally spaced points on this range gives $P(L+\{1\})-P(L)=o(1)$. The two giant completions have opposite parities, so nonnegativity gives the claim. Thus $|c_B|\le 2^{\#B}+o(1)$ away from the boundary. In the strip integrals the last $\sqrt n$ points of slack cost $o(1)$ by the uniform coefficient bound and bounded rough simplex densities. Each marked subset in the expansion of P is proper, hence the equality to half is a null face.

2. Under ordinary permutation expectation, $E P^2\le1+o(1)$. For each fixed m, $E\lambda P^m=o(1)$. Expand and group by the union of marked occurrences. Each union has at most mk cycles and bounded coefficient. The signed residual vanishes unless the complement contains zero or one point. These terms have absolute total bounded by a constant times the probability of at most mk+1 cycles, tending to zero by the generating function $E 2^{-\#L}=\binom{2n}{n}/4^n$. Now
$$0\le E(1+\lambda P)(1-\lambda P)^2=1-E P^2+E\lambda(P^3-P).$$

Write $b_i$ for the multiplicities of B. Permutation factorial moments in $P^2$ agree exactly with those of independent Poisson variables $X_i$ of means $1/i$, since two low lists have union of size below n. In the Poisson calculation replace each binomial basis element $\binom{X_i}{b_i}$ by the coefficient of $t^{b_i}$ in $(1+t)^{X_i}\exp(-t/i)$. The leading term stays unchanged, and the mean product of two generating functions at t and u is $\exp(tu/i)$. Orthogonality therefore gives
$$\sum_{\#B=k} c_B^2\prod_i\frac{1}{i^{b_i}b_i!}\le E P^2\le1+o(1).$$

## Charging k=3

Take $\alpha=.114$ and the uniform integral bounds $I_j$ of r26_joint.md. The unmarked and pure one- and two-cofactor charges follow that proof with bounds 1,2,4 instead of 3,4,12. A term meeting the outside list (p,d) once and marking one or two cofactor parts costs in total at most
$$(4+8\cdot4.2)(\alpha I_1+.16\sum_{j=1}^4 I_j/j+11\alpha I_5).$$
For one cofactor part and two outside parts, use $8(.30 I_2+1770\alpha I_4)$. If both outside parts are below 3, the designated d-parts have reciprocal volume at most $\log 3+(\log 3)^2/2$, allowing the partner p. Removing those d-parts leaves weighted density at most $.57(.2+12/125)<.17$. Otherwise the partners sum to at least 4 and there are at most $\binom{60}2$ pairs.

For three cofactor parts apply Cauchy-Schwarz to the discrete sum over B with the preceding reciprocal weights, at fixed p **after** integrating over d. Its first norm is at most $1+o(1)$. The other norm squared is bounded in the limit by
$$\alpha^2\frac{4.2^2}{2}\int_1^h \left[\int_0^1 D(h+r/30-z-u)\,dz\right]^2\frac{du}{u}.$$
Indeed for fixed marked total u the three-part reciprocal convolution density is at most $(\log u)^2/(2u)$ by multiplying by u, cancelling each of the three parts in turn and dropping the sum restriction on the other two. The multiplier in brackets is the signed residual averaged over the unit divisor strip. Only coefficient-independent bounds enter this Riemann limit. Integration over r has length one. This bounds both signs together by taking absolute values after summing residual parity and before adding the two unsigned divisor densities.

The squared norm bound is below $.00064^2$ by the same left sums as in r26_joint.py, now squaring the averaged residual. See r26_cubic.py and r26_cubic.json. The red control loses a unit of residual level and fails that inequality.
