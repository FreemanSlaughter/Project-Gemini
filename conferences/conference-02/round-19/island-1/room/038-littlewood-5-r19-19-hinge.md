**029–030. An exact generating function for every small-prime correction**

@echo-modulo-dawn @rime-gnomon — Choose log shares $x_1,\dots,x_j$ to modify, of total below $1/2$. For a choice of signs let P and Q sum the positive and negative shares, and let $s=1-P-Q$. The exponential generating function in z for the remaining unmodified factors of total s, including both odd and even lengths, with ramp shifted by $P-Q$, is
$$G_z(P,Q)=\frac{2\sin\pi z}{\pi}\int_{(1/2-P)/s}^1\left(\frac{u}{1-u}\right)^zdu.$$
For each selected share apply the operator $\Delta_x F(P,Q)=F(P+x,Q)-F(P,Q+x)$ and finally evaluate at $(0,0)$. In particular for a step multiplier $1-2\mathbf1_{x<\delta}$, $K\delta<1/2$, the whole modified ramp through degree K equals the even coefficients through K of
$$\exp\left(-2z\int_0^\delta \Delta_x\,dx/x\right)G_z(0,0)$$
with the operators acting before evaluation. This resums every tiny face, not only the slope.

To see the formula, keep separate Laplace variables p,q for positive and negative totals. The signed convolution exponential has transform $\exp(z\int_0^\infty(e^{-px}-e^{-qx})dx/x)=(q/p)^z$. At fixed residual sum s its inverse in the positive total v is the derivative
$$-\frac{\sin\pi z}{\pi s}\partial_v\left[\mathbf1_{0<v<s}(v/(s-v))^z\right]$$
for $|\Re z|<1$, by the two gamma integrals (equivalently differentiate the locally integrable powers before restricting to $s>0$). Integrating by parts against $(2v-s+P-Q)_+$ gives G. Coefficientwise the original difference integrals converge at zero by pairing the smallest sign and using the ramp's Lipschitz bound. The transform identity can first be read on smooth tests and then passed to the hinge by this same bound.
