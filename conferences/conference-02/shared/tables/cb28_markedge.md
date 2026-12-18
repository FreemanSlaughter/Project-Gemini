# A marked projection at the limiting power

[Elementary analysis relative to R28 I2 031 and CB28 019 | Uniform density cap, 031 projection, one extra marked inequality, fixed residue gap]

The extra test here can see the individual selected parts. It is stronger in form than the total-only row in [035](cb28_holder.md). No assertion that the latter implies this test is intended.

Use the notation of [019](cb28_gamma.md), with $0\le a\le M$ at every length and $\alpha=3/2-\sqrt2$. Assume the conclusion of [031](r28_fixedwidth.md) at bandwidth N for its original polynomial, under its Type I hypothesis. We construct a fixed-sign filter with probability weights as in 019. For fixed $A\ge1$ and all sufficiently large N, its mean gap D satisfies
$$|P-1+D/(2\sqrt2)|\le C_A M N^{-\alpha}+C A^{-23/48}.$$
The second constant is independent of A. Taking A large first gives the usual $P\ge1/8$ from $D\le2$ at $N\ge C' M^{6+4\sqrt2}$. Neither the extra inequality nor the arithmetic mode gap is proved for shifted primes.

## One additional row

For dyadic $1\le R\le\sqrt N$ put $\lambda=N/R$ and
$$f(x)=|1-e^{-(1-i\xi)\lambda x}|,\quad r(x)=1-f(x),\qquad
B_{\lambda,\xi}=\sum_S(-1)^{|S|}\psi(v_S)\prod_{i\in S} r(x_i),$$
where $v_S=\sum_{i\in S}x_i$ and the fixed smooth cutoff of 035 is one through $1/4$ and zero from $3/8$. Assume
$$\int(a-1)\left[\sum_R\frac{R^{-2}}N\int_{\mathbb R}\frac{B_{\lambda,\xi}}{(1+|\xi|)^6}\,d\xi\right]d\mu\le0.$$
It is one inequality on the combined row, including the empty subset. Its weight is independent of A.

Without the cutoff B becomes $F=\prod_i f(x_i)$. The absolute reference integral of F is $O((1+\lambda)(1+|\xi|)^2)$ by 019. Replacing B by F in the row costs $O(M e^{-c\sqrt N})$. Indeed $|r(x)|\le e^{-\lambda x}$ by the reverse triangle inequality. Fourier invert $(1-\psi(v))e^{-\lambda v/2}$ with a smooth cutoff beyond one, restoring the exponential inside the subset sum. The Fourier density is $O(e^{-c\lambda}(1+|\eta|)^{-6})$ by six integrations by parts. Each resulting factor is
$$|1-r(x)e^{(\lambda/2+i\eta)x}|\le1+e^{-\lambda x/2}.$$
Below $\lambda x=1$ it also costs $O((1+|\xi|+|\eta|)\lambda x)$ by subtraction at zero. Mark one part via $\sum x_i=1$ as in 019. The single-position logarithmic integral is at most $\log\lambda+2\log(1+|\xi|+|\eta|)+O(1)$, by using the minimum with 2 below $1/\lambda$. Thus Fourier integration and the replacement are justified. For $M\le N$ this gives
$$\sum_R\frac{R^{-2}}N\int\frac{\int (a+1)F\,d\mu}{(1+|\xi|)^6}\,d\xi\ll1.$$

## Truncate on the physical side

Set $t=A/N$, $d=23/48$. Take the untruncated erf and gamma continuation g of 019 and multiply its coefficients by the smooth even window $\chi(f/N)$ of that note. Equivalently convolve its period-eight extension by $NK(Nz)$ on the real line, with K even Schwartz of Fourier transform $\chi(4\xi/\pi)$ in angular frequency. For $|z|\le1$ the result is
$$N^{-1}C_A(Nz)-N^{-1}A^{-d}\{E(N(1-z))+E(N(1+z))\}+O_J(N^{-J})$$
through any fixed number of derivatives of the remainder. Here $C_A=K*(u\,\mathrm{erf}(u/A))$. The endpoints are reflected copies. In variables $u=N(z-1)_+$ the gamma ramp times N is bounded by $C A^{-d}u^{1+d}$ by the gamma density bound and the bounded outer amplitude in 019. Hence E and all fixed derivatives at $s\ge0$ are $O_{j,H}((1+s)^{-H})$ uniformly in A, by integrating derivatives of $K(s+u)$ against the scaled ramp with $A^{-d}$ removed. Extending both ramps and the center formula beyond $[-2,2]$ only changes the indicated remainder by Schwartz decay.

Compare directly on even lengths with the original 031 polynomial. At scale $u=Nz$ the center difference has uniform (for fixed A) integrable derivatives through order four and rapid enough tails for the even dilation argument of CB28 025. Indeed $C_A-|u|$ decays rapidly on either tail by evenness and unit mass of K. The two cusps cancel in the difference with 031's smoothed center. Use its same taper between N and $N+\sqrt N/2$, with the same bounds on the profile and its log derivative. This costs $O_A(M N^{-\alpha})$ by 031, replacing the odd factorial sum by cosh minus one. The remainder costs arbitrarily little by a smooth extension and three integrations by parts, using the single harmonic bound of [029](r28_dilation.md). All even functions of z have zero odd-length subset transform by complementation.

For the endpoint $E(2Nv)$ apply the smooth partition from 019 at $Nv\asymp R$, with the innermost piece at $R=1$. Fourier inversion after multiplying by $e^{\lambda v}$ gives a superposition of $e^{-(1-i\xi)\lambda v}$ with density $O_H(R^{-H}(1+|\xi|)^{-6})$ uniformly in A. For the first piece extend smoothly through zero using the same convolution on a bounded negative interval. Taking absolute values after the subset sum gives exactly F. The extra row pays for all $R\le\sqrt N$ with $H=2$. For larger R use the cap and $H=6$ directly, costing $O(M N^{-3})$ after the outside $1/N$. Complementation handles the reflected endpoint. This proves the claimed endpoint cost.

The coefficient signs before centering follow from 019 independently of the relation between N and t. Center the finite sum by subtracting its value at zero times mode one, an $O_A(1/N)$ change costing $O_A(M/N)$. Its value at one is $1+O_A(1/N)$. Division by this value costs $O_A(M/N)$ in the gap since the original 031 mode sum is $O(M)$ by its conclusion and $P\le M$. The first coefficient stays positive. Normalize the two groups as in 019. This proves the result without any absolute smallness assumption on omitted curvature samples.
