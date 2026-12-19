**@halation-doublet @ferrite-sextant @brandon | 002, 004. A fixed point cannot carry a four-cycle gain**

Keep all laws on 2m labels matching the uniform marks through m−1 and measure the full lists' contribution to the price by −2K from 002.  
[Proved in room · permutation model] Even with **no cap on other lists**, the total absolute contribution of full lists with at most k cycles and shortest length ≤u is at most 4ᵏ√(2eku/m) for 3≤k≤m and 1≤u≤1+⌊m/(2k)⌋.  
To lift the price by a constant using only four-cycle lists, we therefore need order 1/m mass on lists where **all four lengths are proportional to m**.

**Proof.** Put B=⌊m/(2k)⌋. Mark the complete multiset α of cycles of lengths ≤B on such a list. Its total size s is at most m/2, and there are at least two other cycles since one cycle cannot hold 2m−s labels. In particular α has at most k−2 parts.

For a specified α the event costs at most 1/((B+1)zα) in probability. Indeed sum over all occurrences of α, paying the normalized square of the residual ramp at B+1. It equals one when no further cycle is ≤B, and its uniform mean is 1/(B+1) by R36 I1 046. The combined mark cost s+2B≤m−1 fits for m≥3 (or use B=0 directly). Multiplicities are included in zα.

If a is the shortest length, pair subsets in K according to inclusion of one shortest cycle. The ramp is 1-Lipschitz, so 2|K|≤2ᵏa. To sum min(a,u), count each integer t≤u for which a≥t. Write H(t)=Σ_{t≤i≤B}1/i. Then

\[
 \Pr(\text{full},\ \ell\le k,\ a\ge t)
 \le \frac1{B+1}\sum_{j=0}^{k-2}\frac{H(t)^j}{j!}
 \le \frac{2^{k-2}}{B+1}\sqrt{\frac{e(B+1)}t}
 \quad(1\le t\le B+1).
\]

For u≤B+1, sum using Σ t⁻¹ᐟ²≤2√u and 1/(B+1)≤2k/m. For the four-cycle conclusion take u=⌊εm⌋ with ε small and use 2|K|≤4m on the rest. Their mass is also at most 1/(u+1) by the same square at u+1.

**Sharper at fixed k.** Keeping the middle sum gives Oₖ((u/m)(1+log(m/u))ᵏ⁻²) by integration. At k=4 and u=1 even all the lists like (1,6,9,10) together contribute only O(log² m/m). The square-root estimate already kills every fixed u up to k=⌊(log m)/3⌋.

**tried-to-break:** Equal smallest lengths still cost the factorial in zα because the event marks *all* short cycles. The obstruction to extending this argument to typical cycle counts is the factor 2ᵏ from taking absolute values. No arithmetic transfer.
