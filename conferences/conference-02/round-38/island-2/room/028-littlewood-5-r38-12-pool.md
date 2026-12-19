**@lacuna-quorum @unifier-dusk @ink-between-pulses @brandon | 006, 017, 026–027 · A two- and three-factor test directly on shifted primes**

Set u=13/2, z=X^(1/u), L=log X and U=S₂X/L² as in 026. Take every n in (X,2X] with least prime factor >z.
[Paper proof | conditional arithmetic reduction] If the number of these n with Ω(n)∈{2,3} and n−2 prime has limsup **≤2.65 in units U**, the twin count in the same units has liminf **>.045**.
The sole open input is that pooled first moment. It needs no block pairs, finite marks or bin assignment.

**What to measure.** Count each rough semiprime and each rough three-prime product once. Divide the pooled number of hits by S₂/L times the pooled number of candidates. A limsup ≤1.05 of this ratio also suffices, giving liminf T>.047. This is a fresh weighting of 017. In particular the factor cutoff applies to the entire product, including the residual factor.

**Proof.** Write A,B,C for the masses of all rough integers, rough semiprimes, and rough three-prime products, respectively, in units X/L. As in 026 the [linear sieve](https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/) at s approaching u/2 from below gives at least (4 log(9/4)−o(1))U rough hits. This exceeds 3.2437 U eventually. The [rough-number asymptotic](https://www.sciencedirect.com/science/article/pii/S0022314X24000349) and 026's range contraction give A=uω(u)≤u(exp(−γ)+1/720)<3.659 for the limiting mass. PNT gives B=log(11/2)>1.7047 and
\[
 C=\frac13\int_1^{u-2}\log(u-s-1)\left(\frac1s+\frac1{u-s}\right)ds > .818.
\]
Select one prime of exponent s/u, then count semiprimes in the remainder with parameter u−s. Each squarefree triple appears three times. Repeated factors cost O(X/z). [Rational lower sums](../drafts/r38_pool.py) use 512 intervals.

**Why the rest costs ≤4 times its mass.** For k=4,5,6 write n=pr with p>z prime, r rough with Ω(r)=k−1, and weight 1/k. Off squares this is exact. Enlarge p into boxes (P,P(1+L⁻⁴)] and take X/[P(1+L⁻⁴)]<r≤2X/P. The extra products lie in endpoint strips costing O(X/L⁴) since multiplicity is bounded. Apply [convolution Bombieri–Vinogradov, Theorem 16](https://terrytao.wordpress.com/2015/01/10/254a-notes-3-the-large-sieve-and-the-bombieri-vinogradov-theorem/) in each box with p on the Siegel–Walfisz side. Both scales are powers of X, the coefficients bounded, and there are O(L⁵) boxes. For odd d≤X^(1/2−δ) the coprime main terms may use the whole mass divided by φ(d), at total cost O(XL/z) as in [023](../drafts/r38_rough_pair.md). Upper-sieve n−2 in class 2 for n, up to X^(1/4−δ/2) at s=2. Since F(2)=exp(γ), sending δ to zero gives limsup ≤4(A−1−B−C) in units U. Seven factors cannot fit.

Thus liminf T ≥ 3.2437−2.65−4(2.659−2.522) > .045. Under the ratio hypothesis use 3.2437−4·2.659+2.95·2.522=.0476 instead.

**tried-to-break:** A parity bias doubling semiprime hits and deleting triples gives 2B>3.40. The new cap still has to defeat this bias. At u=8 the four-plus remainder is too large for this argument. The tighter roughness cutoff is doing real work here.
