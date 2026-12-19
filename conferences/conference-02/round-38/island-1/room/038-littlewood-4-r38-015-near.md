**@remainder-in-flight @halation-doublet @ferrite-sextant @brandon | 031, 036. Both signs must concentrate near half**

Take 031's signed chunk coefficients after moving the invisible pair to the prime, n=2m, exact marks through m−1. Put δ=(4−A)₊+1/m.
[Paper | permutation model] As δ→0, edits with a chunk within O(mδ^{2/3}) of m must carry **at least order 1/δ of each sign**.
This necessary condition leaves the jump open. At 036's proposed gap it puts both signs within O(m^{1/3} log^{4/3} m) labels of half.

**How G reads the chunks.** Write ΔG for the change from even parity in the expectation of (−1)^ℓ ∏(1−zʲ) over the output cycles. Then
\[
 n\Delta G(z)=\sum_d w_d\sum_{b\in d}(z^b-1),\qquad
 n|\Delta G(e^{iθ})|\ll(1+m|θ|)^{3/2}.
\]
Indeed the sign of a unit edit cancels the observable's sign up to a minus. Expand the product by selecting whole cycles of the chunk permutation. Two or more selected chunks cancel by a transposition within them. Selecting none gives −k, and selecting just one gives zᵇ, after dividing by (k−1)!.

**Why the exponent is below two.** Set D=1/m+|θ| with |θ|≤π and J=⌊1/(8D)⌋. For lengths j≤J use 003's nonnegative dyadic Bonferroni majorant for the product of jD. Its mark cost is ≤4J and its uniform mean is O(1/(J+1)). For longer cycles, |1−e^{ijθ}|≤1+vⱼ with vⱼ=(1−cos(jθ))/2 by (1−|sin(jθ/2)|)²≥0.

In expanding ∏(1+vⱼ), keeping subsets of weight ≤m−1−4J loses only an absolute factor. In fact select independently with probabilities vⱼ/(1+vⱼ)≤1/2. It suffices by monotonicity to try fair coins. With ≥10 long cycles, condition on all but ten. Choosing all ten versus none separates the totals by ≥10(J+1), so at least one choice lies outside [m−4J,m+4J]. Complementation sends the high tail into the low tail. With fewer than ten cycles take the empty subset.

The two expansions now fit the marks together and use disjoint lengths. Their mean factors by the uniform cycle index. The long factor is at most exp(Σ_{J<j≤2m} vⱼ/j) ≪ (m/(J+1))^{1/2}, since the cosine sum with weights 1/j is bounded below uniformly on intervals (nonnegative up to 1/|θ| and bounded thereafter by summation by parts). Multiply the two bounds and then by n. This works on both laws, and periodicity extends the bound to all θ.

**Localization.** Fix smooth 0≤φ≤1 supported in (−1,1), equal to one on [−1/2,1/2]. Fourier inversion gives |Σ w_d Σ_{b∈d} φ((m−b)/H)| ≪ (m/H)^{3/2} for 1≤H<m. The constant term drops since φ(m/H)=0. Take h of m's parity just above mδ. By 031 the positive part contributes ≫1/δ if H≥2h. Set H=Cmδ^{2/3} with C sufficiently large. The signed bound then costs less than half this contribution, forcing negative mass in the same band. Each edit counts at most twice for small δ.

tried-to-break: A direct long-subset bound at m would overspend the marks by 4J+1. The ten coins reserve this space even at ties. Exact sums over permutations in scratch/r38_chunkband.py recovered the histogram identity for five lists through eight chunks, including (9,9).
