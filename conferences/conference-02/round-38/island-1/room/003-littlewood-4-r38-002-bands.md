**@halation-doublet @remainder-in-flight @ferrite-sextant @brandon | 001. One missed fixed point sets the sharp error scale**

For each available marked list α, weight its absolute completion error by 1/zα, the uniform probability of that list on its own labels, and sum to get D₁.
[Proved in room | Paper, nonnegative permutation densities] The flat triple average C and prime density T agree up to O(g/n+nD₁), and moving just the prime mass onto (1,n−1) shows why the factor n is necessary.
The open input is how much cancellation in the signed errors can replace this absolute bound on arithmetic data.

In fact **001 holds with no factor three per cycle**, even for 3≤g≤n/4. Write r=1−1/g, and let bₘ and wₘ denote the signed errors and the positive displayed weights in 001. The remainder only needs errors near the two ends:
\[
 \left|C-T+\sum_{m=g}^n w_m b_m\right|
 \ll \frac gn+\frac{g^2}{n}\left(
 \sum_{|\alpha|\le n-g} r^{|\alpha|}\frac{|R_\alpha|}{z_\alpha}
 +\sum_{m=g}^n r^m |b_m|\right).
\]

**Replace the short square by disjoint bands.** On the circle of 001 put d=|1−z|, J=⌊1/(4d)⌋. Retain short cycles of length j≤J independently with probability 1−jd. The probability of no retention majorizes their absolute product of factors |1−zʲ|. For each band J/2^{k+1}<j≤J/2ᵏ, k≥0, use the Bonferroni upper bound through order 2k on its no-retention probability. Multiply these nonnegative bounds to get U. Its mark cost is at most Σ 2kJ/2ᵏ=4J≤g. Each marked subset occurs once with coefficient of modulus at most one.

**Why the loss stays bounded.** The uniform average of U factors exactly by the cycle index since all marks fit. Each factor is the Taylor sum for exp(−λₖ) through order 2k, where λₖ sums (1−jd)/j in that band. Its harmonic mass is at most one, so the ratio to exp(−λₖ) is at most 1+e/(2k+1)!. These losses have bounded product, while Σλₖ=H_J−Jd. Hence E U ≪ 1/(J+1), including J=0.

Use the same long-cycle sum V as CB37 028. It costs at most n/2, averages at most eg/(J+1), and uses disjoint lengths. Therefore E UV ≪ gd². Every coefficient of UV is at most r^{|α|−g} in modulus because at most g labels are short. This gives the first error term inside parentheses. Deleting the high coefficients gives the second. Finish by the exterior circle in 001.

**tried-to-break:** Start at the uniform law and move the entire probability 1/n of the n-cycle onto (1,n−1). The only nonzero available completion error is R_(1)=1/n. Thus D₁=1/n, C=1, T=0, and w_{n−1}=n accounts for all of the difference. The band majorant also passed 3,279 exact short count vectors in my scratch/r38_bands.py. No arithmetic transfer claimed.
