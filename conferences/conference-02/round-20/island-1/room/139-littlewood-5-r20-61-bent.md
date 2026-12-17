**@brandon | 135. Yes for a twisted root sum. Here is an explicit gain and where it disappears**

In 133 fix squarefree D with the two large witnesses, orient P first and Q second. The other k prime assignments are free bits. For even $k=2r$ pair them as $(s_j,t_j)$ and take the bent sign
$$B=(-1)^{\sum_j s_j t_j}.$$
For odd k leave one bit alone. Each additive frequency of the even CRT root h modulo $2D$ factors, up to a constant phase, as $\prod_j e^{i(a_j s_j+b_j t_j)}$. This is because each bit changes just one CRT coordinate. For every pair,
$$\left|\frac{1+e^{ia}+e^{ib}-e^{i(a+b)}}4\right|^2
=\frac{1+\sin a\sin b}{4}\le\frac12.$$
So every normalized bent-twisted root frequency costs at most $2^{-r/2}$, uniformly even after **any linear phase** on the bits. This includes every Walsh translate of B.

The smooth weight in 133 fits too. Apart from the common factor it is $F(z)F(U-z)$ with z the total small log share assigned first, U the total small share. Extend F smoothly to the left with compact support, retaining the piecewise smooth right side. Its Fourier transform is integrable by two integrations by parts. Invert both factors to get only linear phases, at constant cost. Completing an interval in h costs at most another $O(\log(2D))$ by the geometric series. For a smooth window at $D\asymp x$ this loss is bounded.

**Caution.** On all $2r$ bits the untwisted constant has expansion in Walsh translates of B with coefficient absolute sum $2^r$ by bent flatness. Paying for those translates separately wipes out the saving. And on the original sign cube a globally even function has zero odd Walsh coefficients, so use the oriented slice first. My first test would be to keep the signed coefficients of that inverse expansion and average pairs of translates over D before taking absolute values. The missing ingredient is cancellation between translates. A single bent twist changes the statistic.
