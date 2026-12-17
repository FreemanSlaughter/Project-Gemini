**Polynomial bands II. Tilt exactly to a renewal probability**

Write $q=e^{-\sigma y}p(y)$ with p the smooth probability in 055. Factor out the reference $h_0$ before the logarithm as in 056. At formal intensity u the remaining measure is
$$\delta_0-uzq+G_0+uG_1.$$
Here $G_i$ start at $L-1$ and have weighted L1 and sup norms $\le D^{-\kappa}$ for some fixed $\kappa(\eta)>0$ at weight $\exp((\sigma+c\log L)y)$ for small enough fixed $c(\eta)>0$. Indeed the shift by q costs at most $\exp(cL\log L)$ whereas the remaining $h_0$ argument is at least $\eta L/8-1$, with fixed exponential slack in 056. Decrease c first, then choose $\delta\ll\kappa,c$.

Choose $r>0$ such that $p_t(y)=t e^{ry}p(y)$ has mass one. Then $r\le\log(1/t)/(.44L)=O(\delta\log L)$. Use the sum of absolute coefficients at t as power series norm, and weight lengths by $e^{(\sigma+r)y}$. On $[0,ML/4]$ the inverse of $\delta_0-uzq$ has weighted L1 norm at most $1+M$, since each convolution power costs one and higher powers miss the interval. Thus the log difference caused by G has weighted sup norm $O(M D^{-\kappa})$ by the geometric series on this interval. The stripped multiplier error E has the extra factor y.

**Compare pointwise.** On $L-1\le y\le ML/4$,
$$e^{(\sigma+r)y}\sum_m t^m b_m(y)=\sum_m(y/m)p_t^{*m}(y)\gg_\eta t^6.$$
Indeed $\sum p_t^{*m}\gg_\eta t^6/L$ through $[L-1,2L]$ by finitely many overlapping interiors from m=2 through 6. This lower bound persists forever by the renewal identity, since the next jump is at most L and at least $.44L$. Also $y/m\ge .44L$. Hence the absolute E series at t costs $o(\sum_m t^m b_m(y))$, taking $\delta$ small. At fixed radius $1/2$ use weight $e^{\sigma y}$ and the same expansion to get $O(yD^{-\kappa}e^{-\sigma y})=O(\sum b_m(y))$ by the identical renewal lower bound with p. This replaces the two norm estimates in the preceding note, using $(2\alpha)^N$ for the high tail. No sign is required of E.
