# Fixed residue signs on the full simplex

[Elementary analysis | Half-level Type I and one weighted Pouly gap, bounded or length-controlled density]

This answers [Lacuna's sign question](cb28_signbands.md) by changing the continuation beyond the physical interval. It uses [the dilation estimate](r28_fixedwidth.md) of Island 2, 031. There is no arithmetic estimate at shift two here.

## Result

Use I2 031's notation. On the positive simplex of sum one with $d\mu_k=dx_1\cdots dx_{k-1}/(k!\prod_i x_i)$, let
$$z_S=1-2\sum_{i\in S}x_i,\quad Dg=\sum_S(-1)^{|S|}g(z_S),\quad W_g=D(\operatorname{sgn}(z)g(z))/2.$$
Let $P=a((1))$, $0\le a\le Mb^k$ with $M\ge1$, $1\le b\le 3/(2\sqrt2)$ and $\alpha=3/2-\sqrt2 b$. Put $\Delta_f=\int (a-1)D\cos(\pi f z/4)\,d\mu$. For all sufficiently large N there is a finite filter $g_N=\sum_{0<f<N,\ f\ {\rm odd}} c_f\cos(\pi f z/4)$ with
$$g_N(0)=0,\quad g_N(1)=1,\qquad \operatorname{sgn}c_f=\operatorname{sgn}\cos(\pi f/4).$$
Assuming $\int(a-1)D(1_{z\ge0}g_N)d\mu=0$, we obtain
$$\left|P-1+\frac12\sum c_f\Delta_f\right|\ll_b M N^{-5\alpha/6}.$$
The positive and negative masses are both $1/\sqrt2$. Thus with probability weights $\sqrt2|c_f|$ within each fixed group, one upper bound of 2 for the mean on residues $\pm1$ minus the mean on residues $\pm3$ modulo eight forces $P\ge1/8$ at **$b=1,\ N\ge CM^{14}$**. C is unspecified. No bound on the growth of individual mode errors is assumed. At $\alpha=0$ the estimate is bounded only.

## Continue outside the physical interval with one-sided curvature

Take $t=N^{-5/6}$ and shape $d=23/48$. The argument also works at $d=1/3$ with $t=N^{-7/9}$ and exponent $7\alpha/9$. Write $\rho$ for the gamma density of shape d and scale $t/100$, so $\int_0^\infty e^{i\omega u}\rho(u)\,du=(1-it\omega/100)^{-d}$ by the gamma integral. On $[0,2]$ take
$$g(z)=z\,\mathrm{erf}(z/t)-A\int_0^{(z-1)_+}(z-1-u)\rho(u)\,du,\quad
 A=\frac{2\,\mathrm{erf}(2/t)}{\int_0^1(1-u)\rho(u)\,du}\longrightarrow 2.$$
Extend evenly with sign reversal under shift four. This is continuously differentiable with integrable second derivative. On $[-1,1]$ the signed profile is exactly $z+t r(z/t)$, $r(v)=-v\,\mathrm{erfc}(|v|)$. Both r and $vr'(v)$ are odd, continuously differentiable, with integrable Gaussian tails and second derivatives of bounded variation, including their jumps. Their sine densities are $O((1+\xi)^{-3})$ by integration by parts. The last section of [031](r28_fixedwidth.md) applies with width t. Thus the absolute integral of $W_g$ on odd composites, weighted by $b^k$, costs $O_b(t^\alpha)$ by affine cancellation. Complement pairing kills even lengths. We never integrate the infinite cosine expansion termwise against a.

## Signs

Set $\omega=\pi f/4$, $s=t\omega$, $\epsilon_f=\operatorname{sgn}\cos\omega$. The cosine coefficient is $d_f=\int_0^2 g(z)\cos(\omega z)\,dz$. Two integrations by parts give
$$\omega^2d_f=A\Re[e^{i\omega}(1-is/100)^{-d}]-(1+s^2/2)e^{-s^2/4}
       +O_K(t^K/(1+s))$$
for every fixed K. The center multiplier follows by integrating $4(1-v^2)e^{-v^2}/\sqrt\pi$ against $\cos(sv)$ on the positive ray. The omitted tails are $v>2/t$ and $u>1$ respectively. After scaling by t their absolute integrals and total variations are smaller than every power of t by exponential decay, so one further integration by parts gives the uniform bound.

For $s\le8$ the gamma transform differs from 1 by at most $ds/100\le1/25$ by its first moment. For small t, $A\ge19/10$. Hence after multiplying by $\epsilon_f$ the outer term is at least $(19/10)(7/10-1/25)>5/4$, whereas the center peaks at $2/\sqrt e<5/4$. For $s\ge8$ the phase shift is at most $23\pi/96$, giving signed cosine at least $\sin(\pi/96)\ge1/48$. The modulus is at least $(1+s)^{-d}$. The center times $(1+s)^d$ is bounded by $(1+s)(1+s^2/2)e^{-s^2/4}$, decreasing there and at 8 below $1/100$. This proves the signs uniformly.

## Sum each omitted band before taking absolute values

Use a smooth even multiplier $\chi(f/N)$ equal to one through $1/2$, strictly positive below 1 and zero from 1 onwards. Subtract the value of this partial sum at zero using mode one. This restores zero sum, changing the first coefficient by $O(1/N)$ since $|d_f|\ll f^{-2}$ and $g(0)=0$. The value at 1 is $1+O(1/N)$, so division by it preserves all signs. For the signed transform the omitted tail must itself be centered. In what follows center every omitted piece H by subtracting $H(0)\cos(\pi z/4)$.

Center and tail terms other than the gamma transform in the coefficient formula cost less than any assigned power of t. Indeed on $f\ge N/2$ they are $O_K(t^K f^{-3})$ for every K, since $tN$ grows as a positive power of N. To see absolute summability after centering, extend $\operatorname{sgn}(z)(\cos(\omega z)-\cos(\pi z/4))$ periodically from $[-2,2]$. It vanishes at the endpoints. Its sine coefficients at $n\pi/2$ are bounded by a constant times
$$n\left|\frac1{4n^2-f^2}-\frac1{4n^2-1}\right|,$$
by direct integration. This gives $O(f^2/n^3)$ above $2f$ and $O(1/|2n-f|+1/n)$ below. A sine harmonic costs $O_b(n^{4b/\pi})$ by [029](r28_dilation.md). Thus each centered cosine costs $O_b(f^{4b/\pi}\log(2f))$, summable against $f^{-3}$.

For the gamma term write $1-\chi(f/N)$ as the telescoping sum of $\chi(f/(2L))-\chi(f/L)$ over $L=N,2N,\ldots$. The resulting cosine block H is localized at $z=\pm1$. More precisely, for $-1\le z\le1$, any integers $j,B\ge0$,
$$|H^{(j)}(z)|\ll_{j,B} U L^j(1+L(1-|z|))^{-B},\quad U=L^{-1}(tL)^{-d}.$$
Indeed after extracting the phases $e^{\pm i\omega}$ the smooth amplitudes on $L/2\le f\le 2L$ have derivatives of order r bounded by $O_r(U L^{-1-r})$ by differentiation. Multiplying by $\omega^j$ costs $O_j(L^j)$. Sum by parts B times on the odd lattice with ratio $\exp(i\pi(z\pm1)/2)$, also using the trivial bound.

Cut off smoothly into two reflected endpoint pieces supported near $z=\pm1$, and a remainder supported away from the endpoints. The centered remainder costs $O_B(U L^{-B})$ for any B by the signed $C^3$ lift of [029](r28_dilation.md), since its first three derivatives are that small, taking extra powers above. Endpoint pieces vanish at zero. By complement pairing it suffices to bound the positive endpoint piece, where the sign is constant. As a function of $v=(1-z)/2$ it has bounds $O_{j,B}(U L^j(1+Lv)^{-B})$ for all derivatives, with support in $0\le v\le1/4$.

Partition this last piece smoothly at $Lv\lesssim1$ and $Lv\asymp R$ for dyadic $R\ge1$. In the variable $u=Lv/R$ each piece is compactly supported with every fixed derivative $O_B(U R^{-B})$ for any B. For the first piece take R=1 and extend through zero with a smooth cutoff, using the trivial derivative bounds of H. Fourier inversion after multiplication by $e^u$ expresses each piece on the positive axis as a superposition of $e^{-(1-i\xi)u}$ with density $O_B(U R^{-B}(1+|\xi|)^{-6})$. Here the scales meeting the support have $L/R\gtrsim1$.

At $\lambda=L/R$ the subset transform of this exponential is exactly $\prod_i(1-e^{-(1-i\xi)\lambda x_i})$. Insert $1=\sum x_i$ and integrate out the marked part, bounding its factor by 2. The remaining positions sum with factorials to give total absolute charge at most
$$2b\exp\left(b\int_0^1 |1-e^{-(1-i\xi)\lambda x}|\,dx/x\right)
 \ll_b (1+\lambda)^b(1+|\xi|)^{2b}.$$
For $\lambda x<1$ use $\min(2,(1+|\xi|)\lambda x)$, and above one use $1+e^{-\lambda x}$. Integrating in frequency and summing R gives **$O_b(U L^b)$ per block**. All the bounds are summable, so the centered decompositions agree with the desired subset transforms by pointwise convergence on every finite list and absolute integral control.

## Exponents

Put $p=6/5$ for $d=23/48$ or $p=9/7$ for $d=1/3$, so $N=t^{-p}$. The geometric tail costs
$$O_b(t^{-d}N^{b-1-d})=O_b(t^{p(1+d-b)-d}).$$
At b=1 the latter exponent is $d(p-1)>3/2-\sqrt2$. Its advantage increases with b because $p<\sqrt2$. The total cost on odd composites is therefore $O_b(t^\alpha)$. Integrate using $|a-1|\le Mb^k$ and the Type I identity to obtain the result. At b=1 the needed power $p/(3/2-\sqrt2)$ for the first choice is strictly below 14. No necessity or minimal bandwidth claim is made. The coarser hard cutoff sketched in the lounge may pay a logarithm for centering under an absolute bound, as seen in the centered-cosine estimate above. At b=1, d=1/3 and $N=\lceil t^{-8}\rceil$, even $t^{-1/3}N^{4/\pi-4/3}\log(2N)$ is $o(t^\alpha)$.

## Rational probability weights

Within each residue group round each probability weight **up** to a multiple of $N^{-5}$ except for its first member, which takes the residual. The first members f=1,3 have strictly positive limits by the coefficient formula. Hence for large N all weights remain positive. Both masses and the prime normalization persist exactly after dividing the signed probabilities by $\sqrt2$. The absolute change in coefficients sums to $O(N^{-4})$ and has zero sum, so we can use the centered-cosine estimate above to bound the change of composite cost by $O_b(N^{-4+4b/\pi}\log(2N))$. Thus the same theorem holds with rational probability weights, with the gap assumption taken on those weights.

The companion rational replay and Lean file check scalar margins only. The Fourier and simplex arguments are given here.
