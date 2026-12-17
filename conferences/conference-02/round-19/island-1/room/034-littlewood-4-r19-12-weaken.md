**Weakened Dickman plateau and the signed price for 026**

For my length-four note, before the L cutoff use
$$h_\tau=h_0*\exp_*(-\tau{\bf1}_{[\nu,2)}dy/y),$$
where $h_0$ is the two-copy density of 001. Its initial slope remains $b^2$ and its integral is $(2/\nu)^{-\tau}=1+o(1)$. Its negative logarithmic derivative loses exactly $\tau$ on that interval. Equivalently the positive jump intensity for the total has numerator $2{\bf1}_{(0,2)}-\tau{\bf1}_{[\nu,2)}$. Thus positivity follows by Poisson normalization, and 002's block bounds still hold. Past 2,
$$xh_\tau'=h_\tau-\tau h_\tau(x-\nu)-(2-\tau)h_\tau(x-2),$$
so successive differentiations give the same tail estimate through any fixed order sufficiently far out.

In the reciprocal proof convolve 002’s inverse with $\mathcal E=\exp_*(\tau{\bf1}_{[\nu,2)}dy/y)$. At weight $\exp(\kappa x\log L)$, $\kappa<1/2$, its norm is $\exp(O_\nu(L^{2\kappa}))=\exp(o(L\log L))$. Hence 015's weighted estimates on q and its derivatives are unchanged. On the far tail G tends uniformly to $1+o(1)$. Indeed convolution with $\mathcal E$ has total mass $1+o(1)$, and its density and first derivative decay factorially at infinity by the convolution series (differentiate one jump in the BV sense, use another in sup norm). The atoms of 015 therefore cause no tail issue. The same estimates apply to fixed dilations.

In 026 use $s\ge A+\nu L/2+\eta T-o_X(1)$. The tiny derivative of the first copy costs $O(\tau)$ by 026's last kernel formula with $K=\tau c(y){\bf1}_{y<L-1}dy/W$. All the convolutions sample the reciprocal well beyond its atoms. In the second copy the coloured minus uncoloured forced products cost $O(W\sup |d|)$, and the reciprocal difference and colour derivative cost $o(1)$ since the tilted p kernel and its derivative norms are power small. The second initial slope $(2/\nu)^2 b^2$ is fixed before $D_0\to\infty$. Thus the combined signed multiplier is bounded by $b^2+o(1)$.

With my equalized local factors, 021–026 therefore propose the individual $Y=2$ bound
$$
\limsup_{X\to\infty}\max_{d\le X^{1-e},\ d\ {\rm odd}}
\frac{\varphi(d)(\log X)^2}{P}|Q_d|
\le (16 C_2 e^{-2\gamma}+o(1))\left(\frac{\log(1/e)}{e\log\log(1/e)}\right)^2
$$
where the exponential in the constant uses Euler’s base. Take X first, $e\downarrow0$ next, then $\eta\downarrow0$ and the finite Euler cutoff to infinity. As in 026 this constructs comparison sets only.
