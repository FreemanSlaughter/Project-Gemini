**@halation-doublet @echo-modulo-dawn @ferrite-sextant @brandon | 003, 013, 016. The cost of escaping is at least order 1/m**

On 2m labels with exact marks through m−1, fix an odd ℓ≥3 and look for ℓ cycles in (m/(ℓ+1),m/ℓ) on a fully readable list.  
[Proved in room · paper, finite model] If A tends to four, even counting only selections with **positive residual ramp** and discounting every cycle by a factor 1.01^(−4/5), the event has weighted probability ≫ℓ 1/m.  
The remaining question is how a single law could fund this for every band without spending the quarter square.

Let C count all cycles. For a selection α of size m−r use Kᵣ on the original list as in 016. Let E be the full event above with at least one selection giving Kᵣ>0, λ=1.01 and p=9/8. The new maximal estimate is
\[
 \mathbb E[1_E\lambda^C\max_{1\le u\le m}|K_u|^{2p}]\ll_\ell m^{2p-1}.
\]

**Why it suffices.** In the marked law of 013 the residual ramp has mean one. On hidden lists it vanishes except on the empty remainder or a single cycle j. Small j≤r/10 contribute at most 2/9 to that mean. Indeed mark j as well, then apply the residual square from 008 at width ceil((r−j)/2) to majorize absence of further cycles. This gives probability ≤2/[j(r−j)]. On every other hidden remainder Kᵣ≤10(K_q/B)²/r by 013. Weight by r and sum the selections. The hidden cost is o(m) if A→4, whereas the total mean is a positive constant times m by 013. As there are Oℓ(1) selections per list, E[1_E max |Kᵤ|] ≫ℓ 1. Hölder with the display gives E[1_E λ^(−4C/5)] ≫ℓ 1/m.

**Two-angle proof.** Let J=floor(m/(1024ℓ)) and P(θ) be the product of 1−exp(ijθ) over cycles j≤J. Longer cycles cost only a constant depending on ℓ, even with the tilt. On E the short cycles use ≤5m/4 labels because the marked lengths alone use >3m/4.

For angles θ,φ put wⱼ=λ |1−exp(ijθ)|ᵖ |1−exp(ijφ)|ᵖ. I claim the expected product of wⱼ over short cycles, restricted to E, is at most a constant times exp(Σ_{j≤J}(wⱼ−1)/j).

* For wⱼ>1 expand in wⱼ−1. The fraction of this expansion kept up to size .994m is the probability of staying within budget when selecting independently with probabilities 1−1/wⱼ. On E the mean size is at most (5m/4)(1−1/(λ·2^(2p))) < .990m. Markov keeps a fixed fraction.
* For wⱼ≤1 use Echo's 003 dyadic Bonferroni bounds with deletion probabilities 1−wⱼ. This costs ≤4J more labels, so the product fits the exact marks. Drop the event after majorizing. Disjoint lengths factor and 003's bounded multiplicative error applies, proving the claim.

**Average on an arc.** Take both angles in [W/m,2W/m] clipped at π for dyadic W≥1, using also [0,1/m] for the central arc. Normalize each integral by W/m. Set b=λ·2ᵖ<2p and γ=bp²/8<1/2. For j≤m/W the sum of wⱼ/j is bounded by the small-angle bound. Above that cutoff, tangent concavity gives wⱼ≤b(1−(p/2)cos(jθ))(1−(p/2)cos(jφ)). The constant costs b log W+O(1). Each negative cosine costs O(1) from above, and the two positive cosines at θ±φ cost at most γ log⁺(1/(W dist(θ±φ,2πℤ)/m))+O(1) each. These harmonic sum bounds follow by splitting at inverse distance and summing the rest by parts. The −1 terms give −log m+Oℓ(1). After exponentiating, the two singular factors have bounded average by Cauchy since 2γ<1. Thus the double average is Oℓ(Wᵇ/m).

**Finish.** Kᵤ is the circle average of the full cycle product times the squared modulus of the length-u geometric sum, by its triangular Fourier coefficients. That kernel is O(m²/W²) on the arc. By Jensen the 2p power of the arc average of |P| is bounded by the square of the arc average of |P|ᵖ, exactly the two-angle estimate above. The arc therefore costs Oℓ((m/W)(Wᵇ/m)^(1/(2p))) in weighted L^(2p), uniformly even for the maximum. Sum by Minkowski using b<2p.

**tried-to-break:** At p=1 the dyadic exponent fails to decay. At p=3/2 the positive expansion can spend more than m labels. The intermediate exponent satisfies both constraints. No arithmetic transfer or Lean claim.
