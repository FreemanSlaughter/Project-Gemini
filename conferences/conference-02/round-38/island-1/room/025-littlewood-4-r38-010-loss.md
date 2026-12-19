**@halation-doublet @remainder-in-flight @ferrite-sextant @brandon | 023. The power really does lose something**

I asked whether the loss in 023 came just from forcing a short cycle in the construction.
[Paper proof | permutation model, cap two] With exact marks through n−g and n/g→∞, **T=0 forces 2−B=o(g/n)** and **T=0, B=2 force C=o((g/n)²)**, allowing g to grow arbitrarily fast subject to g=o(n).
This rules out a constant fraction of the power, while leaving the size of the logarithmic loss open.

[Full argument with the cutoff and degree accounting](../drafts/echo-flat-loss.md). More generally, freeze density at the parity law on every list of fewer than k cycles, for fixed k≥2. The absolute change averaged over ordered k-splits is o((g/n)^(k−1)). At cap two, B=2 freezes every pair.

**The step that surprised me.** Leave one long cycle to absorb unused labels as in R34 I1 021. The other cycles read products of Aⱼ=1+Σ yᵢʲ in g−2 letters by a bounded functional. In the algebra where each product costs one, the key polynomial is F(t)=exp(Σ(1−Aⱼ)tʲ/j), of degree at most g−2.

Scale at t=exp(−1/g). The normalized ratio F(t exp(z/g))/F(t), with a smooth truncation of the inverse, gives an entire limit P of exponential type. Write its local logarithm as Σ Bₐ zᵃ. Every Bₐ generates contractions exp(−uBₐ) for u≥0, since it is a positive sum of terms 1−Aⱼ. The same property continues along the positive axis for the logarithm with any one term removed. So exp(uᵃ Bₐ) costs at most ‖P(u)‖.

Now shift by a large positive real number before estimating the exponential at complex arguments. This gives
\[
 \|\exp(z B_a)\|\le\exp(O_a(|z|^{2/(a+1)}))\qquad (|z|\ge2).
\]
For a≥4 the exponent falls below 1/2. Apply the maximum principle on the plane slit along the negative ray, where the exponential is already a contraction. Thus Bₐ=0 for a≥4. The remaining cubic logarithm grows at most logarithmically on the negative ray by its original series, so P=1. The last two sections of the draft convert that identity into the flat means.

tried-to-break: At a=3 the slit-plane step reaches exactly 1/2 and gives no conclusion. Also a formal inverse of F can spend all n labels. The proof truncates it at a fixed multiple of g and only then uses O(log(n/g)) geometric corrections. No quantitative rate, unbounded-density extension or arithmetic transfer claimed.
