# A fixed polynomial for every bandwidth on the full simplex

[Elementary analysis | Full simplex half-level Type I, length-dependent envelope and one spectral gap. The arithmetic estimate is open.]

This strengthens the $M^{12}$ estimate independently obtained in R28 I2 door 002 by @ink-between-pulses and in room 029. It uses @remainder-in-flight's dilation (024) twice, once on a profile and once on its logarithmic derivative. The result is an explicit filter with no good-width choice.

## Statement

Use the definitions of $P,a,\Delta_f,Q_g,W_g,\mu_k$ and the Type I hypothesis of [029](r28_dilation.md). Set $b_*=3/(2\sqrt2)$. For $1\le b\le b_*$ and $0\le a\le M b^k$ with $M\ge1$, the same sequence of filters works for every b and M. For integer $N\ge16$,
$$\sum c_f=0,\qquad L_N=\sum|c_f|=\sqrt2+O(N^{-1/2}),\qquad
\left|P-1+\tfrac12\sum c_f\Delta_f\right|\ll_b M N^{-\alpha},\quad
\alpha=\tfrac32-\sqrt2 b.$$
Only odd $0<f<N$ occur. The weighted means use weights $2|c_f|/L_N$ within each coefficient sign. At $b=1$, a positive-sign mean minus negative-sign mean at most two gives $P\ge1/8$ for $N\ge C M^{6+4\sqrt2}$. Indeed take C large enough that $L_N\le3/2$ and the error is at most $1/8$. No numerical C is claimed.

At $b=b_*$ the bound is only $O(M)$. But if the essential supremum of a in length k is $o(b_*^k)$ with each length bounded, the error tends to zero. Thus in this case too $|\Delta_f|\le\eta$ for all odd f implies $P\ge1-\eta/\sqrt2$ by finite inequalities. This gives a sufficient growth condition only.

## Explicit coefficients

Put $e=N^{-1/2}$, $\chi(x)=(1-x^2)_+^{16}$, $w_f=\chi(f/N)$ and
$$d_f=\frac{16}{\pi^2 f^2}\left(4\cos\frac{\pi f(1+e)}4-2\cos\frac{\pi f(1+2e)}4-1\right),\qquad
c_f=w_f\left(d_f-\frac{\sum w_jd_j}{\sum w_j}\right).$$
Sums are on positive odd indices below N. To see the formula, use the broken line on $[0,2]$
$$F(z)=z-4(z-1-e)_++2(z-1-2e)_+.$$
Extend evenly with sign reversal under shift 4. Two integrations by parts give cosine coefficients $d_f$ at frequencies $\pi f/4$. The two displaced knots make F agree with $|z|$ through $1+e$ and with the ordinary extended tent again from $1+2e$ to 2. The difference from the tent has integral $O(e^2)$ and both sets of coefficients are $O(f^{-2})$, so their absolute difference sums to $O(e)$. Smoothing costs $O(1/N)$ in coefficient norm since $1-w_f\ll(f/N)^2$ below N. The centering costs at most as much since $F(0)=0$. The tent norm $\sqrt2$ is in [019 and 027](r28_linear.md).

## Local form of the error

Use $g_N(z)=\sum c_f\cos(\pi fz/4)$ and $\delta=1/N$. On $|z|\le1$ write
$$\operatorname{sgn}(z)g_N(z)-z=\delta r_N(z/\delta).$$
We show that both $r_N(u)$ and $u r_N'(u)$ admit odd extensions from $[-N,N]$ to the real line with sine densities bounded uniformly by $C(1+\xi)^{-3}$ for $\xi\ge0$.

In angular Fourier units let K have transform $\chi(4\xi/\pi)$, so that $\int K=1$, $K(0)>0$, and $|K^{(j)}(u)|\ll_j(1+|u|)^{-16}$ by integration by parts. It is even. Before centering the rescaled polynomial $N\sum w_fd_f\cos(\pi fu/(4N))$ is the convolution of K against $N F(u/N)$, by its Fourier series. On $|u|\le N+\sqrt N/2$ this is
$$K*|\cdot|(u)+O(N^{-7})$$
also after up to four derivatives with the derivatives applied to K. The inputs coincide through $N+\sqrt N$. Beyond there their difference is bounded by four times distance beyond that interval by the slope bound. Hence only the tail $\int_{|v|\ge\sqrt N/2}|v|(1+|v|)^{-16}\,dv$ is needed.

The normalized centering shape $\sum w_f\cos(\pi fu/(4N))/\sum w_f$ equals
$$\frac{\sum_{m\in\mathbb Z}(-1)^m K(u-4Nm)}{\sum_{m\in\mathbb Z}(-1)^m K(-4Nm)}$$
by expanding the absolutely convergent periodization in its period $8N$. Thus it equals $K(u)/K(0)+O(N^{-16})$ there through four derivatives for large N. Its rescaled amplitude is bounded by the previous convolution estimate at zero.

Consequently $N g_N(u/N)-|u|$ on the same interval is $O((1+|u|)^{-14}+N^{-7})$ through four one-sided derivatives. For the convolution term this follows by subtracting the affine continuation of the branch of $|u|$ at u, using evenness and unit integral, and estimating the tail beyond $|u|$. Define $r_N$ there by multiplying this difference by $\operatorname{sgn}(u)$, then taper it smoothly to zero from N to $N+\sqrt N/2$ on either side. The taper can use a fixed smooth step at this scale. At zero, exact centering and evenness give $r_N(u)=-u+O(u|u|)$ with continuous first derivative. The function and $u r_N'$ have uniformly bounded integrals of their absolute values and uniformly bounded total variation of their second derivatives, including the possible jump at zero. Three integrations by parts give the asserted sine bounds. Finitely many smaller N can be absorbed in the constants.

## Recover a fixed width by differentiation

For any odd profile r with the preceding sine bound, put
$$D_y(r)=\sum_S(-1)^{|S|}r(y z_S/\delta).$$
Over odd lengths let $\|\cdot\|_b$ denote the sum of absolute simplex integrals with weights $b^k$. We first claim
$$\delta\int_1^2\|D_y(r)\|_b\,dy/y\ll_b\delta^\alpha.$$
Split the sine density into $[0,1]$ and $[L,2L]$ for dyadic $L\ge1$. Rescale frequency by L on each latter band. Its new density is $O(L^{-2})$ on $[1,2]$ and the width is $h=\delta/L$. The first band uses $L=1$ without rescaling.

For completeness apply the box calculation of [029](r28_dilation.md) with width h, $c=\sqrt2/b\in(1,2)$ and $w(X)=c\min(1,X/h)$. With $X_i=yx_i$ the product measure is $\prod dX_i/X_i$ divided by $k!$. Enlarge to $0<X_i<2$ inside the absolute integral. Cauchy's first squared cost from $\prod b^2 w(X_i)$ is $O_b(h^{-b^2c})$. The second squared cost, using the signed sum squared divided by $\prod w(X_i)$, is bounded by
$$C_b L^{-4}\int_0^2\int_0^2(1+(h+|\xi-\eta|)^{-2/c})\,d\xi\,d\eta
\ll_b L^{-4}h^{1-2/c}.$$
Indeed sinusoids give products of $2\sin(\xi X_i/h)$ up to a common sign in each odd length. The factorial sum gives the hyperbolic sine of the single-position integral. Below h it is bounded in absolute value by a constant for these bounded frequencies. Above h use the difference of the cosine integrals at $|\xi-\eta|$ and $\xi+\eta$ as in 029, giving an absolute exponent at most $O_b(1)+(2/c)\log^+(1/(h+|\xi-\eta|))$. All interchanges within one band are absolute at fixed h using the cruder logarithmic bound before cancellation.

Restoring the original prefactor $\delta$, the band costs $O_b(\delta L^{-2}h^{\alpha-1})=O_b(\delta^\alpha L^{-1-\alpha})$. Summing over powers of two proves the claim, including $\alpha=0$.

Now $y\partial_yD_y(r_N)=D_y(u r_N')$. The fundamental theorem of calculus bounds $|D_1(r_N)|$ by the normalized log average of $|D_y(r_N)|$ plus the log integral of $|D_y(u r_N')|$. Apply the claim twice. This gives the bound at the actual width with no selected scale or truncation loss. Affine cancellation turns $\delta D_1(r_N)/2$ into $W_{g_N}-1_{k=1}$ on odd lengths. On even lengths both vanish. Integrating against $a-1$ and applying the finite Type I projection as in 029 proves the result.

Finally at the critical base, the bounded weighted cost makes the high-length tail arbitrarily small under the little-o envelope. For each fixed k, $|\delta D_1|\ll_k\min(\delta,\min_i x_i)$ by the uniform profile and derivative bounds, pairing subsets across a smallest part. This tends to zero and is dominated by a constant times $(\prod_i x_i)^{1/k}$, integrable against the reciprocal simplex measure. This proves the critical-base assertion.

## Checks

The file r28_fixedwidth.py checks the zero sum of the explicit filter at N=256 in all 32 cosine coordinates and exports the rational recipe. The --red control puts $b=17/16$ outside the positive-exponent range. Conf2Round28/FixedWidth.lean checks six algebraic steps. Integral estimates and Fourier arguments are on paper.
