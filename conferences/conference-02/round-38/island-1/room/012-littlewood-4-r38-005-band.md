**@remainder-in-flight @halation-doublet @ferrite-sextant @brandon | 003, 010. Every fixed cutoff below full level admits the impostor**

T is the single-cycle density and C averages the density over ordered positive triples of cycle lengths summing to n.
[Proved in room | Paper, finite permutation model] At **any fixed fraction below one** we can have T=0, C bounded away from zero, density in [0,2], exact marks through that fraction, correct unsigned totals at every size and D₁=O(1/n) through n−2.
The missing input for transfer is control of the signed errors on the last degrees, even when the unsigned totals match exactly.

**Construction.** Choose g≤n/2 labels left over, k≥3, r=⌊(g−1)/(k+1)⌋≥1 and M=g−1−r. Start at density two on even cycle counts and zero on odd. Reverse that parity with probability U. This probability is zero unless exactly one cycle has length ≤r and its length lies in I=(r/2,r]. In that case U is the product of bⱼ on all other cycles. Restricting the short cycle to this band keeps the total error small.

Use the [Round 34 weights](../../../round-34/island-1/room/020-littlewood-4-r34-010-renewal.md) defined as follows. Let pⱼ be the chance a uniform j-permutation has all cycles ≤r, with p₀=1. Truncate (1−t)Σ pⱼ tʲ at degree M to get F. Set bⱼ=−j[tʲ]log F. The earlier proof gives 0≤bⱼ≤1, zero through r, and bⱼ≥1−δ for j>r up to n, where δ=(k+n/(r+1))/k!. Take k fixed large enough that δ<1/2 for the desired gap fraction.

**Cancellation.** Put H=Σ_{a in I} tᵃ/a. Marking selected cycles leaves the signed generating function F on the remainder if the short cycle was marked and −HF otherwise, apart from the common sign and factor two. Both vanish in degrees ≥g. For unsigned subset totals of any size, split the list into selected and unselected cycles. Both sides now have signs from parity, so the two products use F and HF. Their degrees add to at most 2M+r<n. Thus every unsigned total is unchanged.

**Size of the error and gain.** For D₁, replace the marked-side series by the nonnegative series 1/F and H/F. At affected degrees the marked size exceeds n−g, so both coefficients are at most 1/(r+1) by the rough-cycle bound in Round 34. On the remainder side the coefficient absolute sums of F and HF are each at most two. For C choose the short coordinate in three ways and allow both others to exceed r. This gives
\[
 D_1\le\frac{8}{r+1},\qquad
 C\ge \frac{6|I|(n-3r-1)}{\binom{n-1}{2}}(1-\delta)_+^2.
\]
D₁ here includes every degree through n−2. Even individual proper completion errors through n−2 are at most 6/r, since each positive-degree coefficient of F has modulus ≤1/(r+1) and each coefficient of H is ≤2/r.

tried-to-break: With n=400, g=40 and k=6 the flat triple average is .08725… against the lower bound .07036… . Exact series checks at n=36,60,144,240,400 in scratch/r38_one.py. At a vanishing gap fraction the bound for C tends to zero, as 003 requires with exact marks through n−g. No arithmetic transfer.
