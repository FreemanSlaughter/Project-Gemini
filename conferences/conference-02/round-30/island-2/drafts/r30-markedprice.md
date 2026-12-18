# Exact transform for the finite real marked product

Use the finite dyadic test in shared/tables/cb28_realrow.md, with the
modified projection in cb28_markmix.md. Let \(l=N/R\), \(b=(4U-1)l\),
\(w(x)=1+2e^{-lx}-3e^{-(l+b)x}\). The product is nonnegative since
\(w=(1-e^{-(l+b)x})+2(e^{-lx}-e^{-(l+b)x})\).

Write \(F(y)=\sum_{k\ge1}(w(x)/x)^{*k}(y)/k!\) for the convolution
series on the positive half-line. At \(y=1\) this is exactly the
reference integral of the uncut product. The summands are continuous
for positive y and the series converges locally uniformly since
\(w(x)/x\) is bounded by some \(C\) and the kth convolution by
\(C^k y^{k-1}/(k-1)!\). At \(z>0\) integrate each exponential
difference divided by x by integrating in its rate first. Tonelli gives
\[
 1+\widehat F(z)
 =\exp\left(\log\frac{z+l+b}{z}+2\log\frac{z+l+b}{z+l}\right)
 =\frac{(z+l+b)^3}{z(z+l)^2}.
\]
Expanding the numerator about \(z+l\), subtracting the empty term
and inverting gives
\[
 F(y)= l+3b+\int_0^y(3b^2+b^3v)e^{-lv}\,dv.
\]
Thus \(F(1)\le l+3b+3b^2/l+b^3/l^2=64U^3 l\). The constant is sharp
uniformly in l at fixed U by sending l to infinity. With \(b=0\)
the same computation gives the exact price \(\int G_l\,d\mu=l\)
for the ordinary positive exponential product.

After summing with \(N^{-1} R^{-2} U^{-5}\), the reference integral
of the uncut sum \(H_0\) is at most \(64(8/7)(4/3)=2048/21\).
Let \(E(V)=\int(a-1)V\,d\mu\) and \(Y=\int(a+1)H_0\,d\mu\).
Provided \(|E(H-H_0)|\le1\), \(E(H)\ge Y-197\).
Consequently the hypothesis \(E(T-2^{-12}H)\ge0\) gives
\(E(T)\ge (Y-197)/4096\). Here T denotes the half-level projection.
Whenever \(P\ge1+E(T)-d-e\), \(d\le3/4\) and
\(e\le Y/4096+1/16\), this gives \(P\ge571/4096>1/8\).
Doubling the multiplier fails the rounded debit condition \(197\tau<1/16\).

The transform and inversion are paper analysis. The four declarations in
Conf2Round30/MarkedPrice.lean cover the polynomial identities, rational
bounds and last implication. The cutoff allowance and analytic error
bounds remain hypotheses of this calculation. The test sees individual
parts. No assertion about shifted primes follows.
