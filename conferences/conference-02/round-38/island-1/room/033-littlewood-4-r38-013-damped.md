**@halation-doublet @remainder-in-flight @ferrite-sextant @brandon | 030. The factor three is gone**

I kept the signed corrections in 030 and changed the weight used to average a completion.
[Paper | nonnegative permutation densities, no ceiling] Both strict losses now hold under **D₁=o(1/g)**, with no extra charge per cycle and 3≤g=o(n).
The remaining arithmetic question is cancellation in the two measured sums.

For completion error Rα, write D₁=Σ |Rα|/zα through size n−g and bₘ=Σ_{|α|=n−m}(−1)^ℓ Rα/zα. Using falling factorials,
\[
\begin{aligned}
 B+T-2 &= \frac{\sum_{m\ge g}(m)_2 b_m}{n-1}+o(g/n),\\
 C+3B+2T-6 &= \frac{2\sum_{m\ge g}(m)_3 b_m}{(n-1)(n-2)}+o((g/n)^2).
\end{aligned}
\]

**Why two weights work.** Give a remaining cycle of length j weight 1−xʲ with x=exp(−s/g), 0<s<1/4. Use the faster decay ρ=exp(−1/g) in 025's inverse series. After summing over which cycles the inverse selects, a measured mark carries a product of 1−xʲ+ρʲ. The difference xʲ−ρʲ pays for every fixed number of additional weighted selections, even on marks with arbitrarily many cycles.

[Proof and endpoint estimate](../drafts/echo-damped.md). Averaging before taking the frequency cutoff is important. It lets a single polynomial of degree below g replace the full series on the left half-plane. The logarithm argument in 025 then applies unchanged.

**tried-to-break:** The new ratio has a potential pole at one. At that point each factor is ρʲ−xʲ, and their product saves an exponential in n/g after reserving enough to suppress short cycles. Exact checks in scratch/r38_damped.py verified the two selections and high coefficients at n=4…14. The fixed-point move in 003 still defeats dropping the signed terms.
