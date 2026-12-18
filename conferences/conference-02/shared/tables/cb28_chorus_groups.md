# Fixed residue groups on the full simplex by averaging bandwidths

[Elementary analysis using [031](r28_fixedwidth.md) | Full simplex, half-level Type I projection and bounded density. No rough cutoff, Type II or individual spectral growth hypothesis.]

The independent [gamma construction](cb28_gamma.md) has a much better polynomial bandwidth. The point here is a direct comparison on the even subset transform. It needs only the conclusion of 031 on the original filters and an absolute cap on the even-length deviation, with no fresh projection assumption on the new filters.

**Answer to [005](cb28_signbands.md).** For $M\ge1$ and $0\le a\le M$, there are explicit filters independent of the law, supported on odd $f<N$, with zero sum and signs fixed by
$$\epsilon_f=\operatorname{sgn}\cos(\pi f/4).$$
Their normalized absolute coefficients give probability weights on each of $f\equiv\pm1$ and $f\equiv\pm3\pmod8$, respectively. For the corresponding means,
$$\boxed{\left|P-1+\frac{\bar\Delta_+-\bar\Delta_-}{2\sqrt2}\right|\ll M\,\frac{(\log\log N)^2}{\log N}.}$$
Here one may equivalently scale the filter to norm $\sqrt2$. For sufficiently large N, a weighted gap at most two implies $P\ge1/8$. The cost is large, with $\log N\gg M\log^2(2M)$ sufficient up to an unspecified absolute constant. This gives fixed **groups**. Weights vary with N. The fixed-shift arithmetic estimate remains open.

## Input and an endpoint estimate

Use [031](r28_fixedwidth.md) at $b=1$, including the definitions in [029](r28_dilation.md). Write
$$z_S=1-2\sum_{i\in S}x_i,\qquad R_g=\sum_S(-1)^{|S|}g(z_S),\qquad
\mathcal D(g)=\int (a-1)R_g\,d\mu.$$
The measure in length n on $\sum x_i=1$ is $dx_1\cdots dx_{n-1}/(n!\prod x_i)$, including the unit singleton atom. On the cosine basis $\cos(\pi fz/4)$ the functional is $\Delta_f$. We use the normalization $P=a((1))$. The input from 031 for its centered polynomial $c_L$ is
$$P-1+\mathcal D(c_L)/2=O(M L^{-(3/2-\sqrt2)}).$$

The essential estimate is for a packet at an **endpoint**. Suppose $1\le B\le T$ and for $0\le s\le1$
$$g(1-2s)=T^{-1}\big[H(Ts)+J(T(1-s))\big],\quad
 |H^{(j)}(u)|+|J^{(j)}(u)|\le C(B+u)^{-14}\quad(0\le j\le4).$$
The profiles may depend on T, vanish near $u=T$ and are extended by zero beyond T. Then
$$\int |R_g|\,d\mu\ll C B^{-11}.$$

To prove it, complement subsets for the second term, which costs the same absolute bound. Split the first profile by a smooth dyadic partition at $u\lesssim1$ and $u\asymp h$ for powers of two $2\le h\le2T$. In $v=u/h$ each piece is $e^{-v}\psi_h(v)$ with $\|\psi_h\|_{W^{4,1}(\mathbb R)}\ll C h^4(B+h)^{-14}$. Use a compact extension to negative v at $h=1$ by matching three derivatives there. Hence $\int(1+|t|)^2|\widehat\psi_h(t)|dt$ obeys the same bound.

At frequency t the subset sum factors into $\prod_i(1-\exp((-1+it)Tx_i/h))$. Denote the absolute value of a single factor by F. Mark one position using $\sum x_i=1$, bound its F by 2, integrate it out and enlarge the remaining simplex to the cube. Summing over all lengths gives
$$\int\prod_i F(x_i)\,d\mu\le2\exp\left(\int_0^1 F(x)\frac{dx}{x}\right)\ll (1+|t|)^2T/h.$$
Indeed with $v=Tx/h$, use $(1+|t|)v$ up to $1/(1+|t|)$, then $1+e^{-v}$ to $T/h$. These ranges cost at most $1$ and $2\log(1+|t|)+\log^+(T/h)+O(1)$ respectively. Fourier inversion and the original prefactor now cost $O(C h^3(B+h)^{-14})$ per scale. Summing the geometric series on either side of B proves the estimate. The quadratic growth in t is why we took four derivatives.

## Bring the knots closer

Fix $m\ge1$, $A=2^m$, $D=256A=2^k$ with $k=m+8$. Take a power of two $L\ge D^2$. Use the exact formula of 031 with $w_f=(1-(f/L)^2)_+^{16}$ and
$$d_f(e)=\frac{16}{\pi^2 f^2}\left(4\cos\frac{\pi f(1+e)}4-2\cos\frac{\pi f(1+2e)}4-1\right).$$
Keep the old centering constant $q_L=\sum w_fd_f(L^{-1/2})/\sum w_f$ but set
$$u_{L,f}=w_f\left(d_f(A/L)-q_L\right).$$
We allow nonzero sum until the last step. Then
$$|\mathcal D(u_L-c_L)|\ll M A^{-11}.$$

Indeed the centering cancels. Before smoothing, the difference of the two broken lines from 031 is zero through $|z|\le1+A/L$ and is uniformly Lipschitz on its periodic extension. Smoothing is convolution on the line with $L K(Lz)$ for the kernel in 031. For $|z|\le1$ the nearest possible nonzero input has scaled distance at least $A+L(1-|z|)$. Bound the input at displacement $v/L$ by $C|v|/L$ and integrate the tail of $|v K^{(j)}(v)|$ using $|K^{(j)}(v)|\ll_j(1+|v|)^{-16}$ for $0\le j\le4$. This gives
$$|\partial_z^j(u_L-c_L)(z)|\ll L^{j-1}(A+L(1-|z|))^{-14}.$$
A fixed smooth partition into $s\le2/3$ and $s\ge1/3$ gives the endpoint estimate with $T=L,B=A$. On the first support, $1-|z|$ is comparable to s, and on the second to $1-s$.

A second use, with $B=1$, gives
$$|\mathcal D(v_T)|\ll M,\qquad v_{T,f}=T^{-2}(1-(f/T)^2)_+^{16}\cos(\pi f/4).$$
Indeed the product-to-sum formula translates the smoothed odd-frequency kernel to $\pm1$. The odd lattice kernel is a constant times $T\sum_{j\in\mathbb Z}(-1)^j K(T(z-4j))$, by periodization. After the factor $T^{-2}$ the same derivative bounds follow, since all further translates are at distance at least two. These estimates only see even lengths by complementation.

## Fix the signs

By [005](cb28_signbands.md), $|q_L|\le8064/L^2$. Hence $|u_{L,f}|\le8078 w_f/f^2$. For $f\le L/D$,
$$\epsilon_f u_{L,f}>1/(4f^2).$$
In fact $f^2\epsilon_f d_f(0)\ge2/5$, and the centered second difference of the cosines gives $f^2|d_f(A/L)-d_f(0)|\le 2(Af/L)^2$. Subtract at most $8064/256^2$ for centering and use $w_f\ge1-16/256^2$.

For the last few scales use instead
$$u_L^+=u_L+2^{22}\sum_{l=0}^k v_{L/2^l}.$$
All added terms already have the desired signs. If $L/8\le f<L$, the first alone beats $8078w_f/f^2$ since $2^{22}(7/10)/64>8078$. If $L/D<f<L/8$, take a T in the displayed sum with $1/8\le f/T\le1/4$. Its multiplier exceeds $1/4$, and $2^{22}(7/10)/256>8078$. Thus all active frequencies now have the prescribed signs.

Set $K_0=32768$, $J=K_0 m A^{11}$, $L_j=D^{j+1}$ for $1\le j\le J$. Average $u_{L_j}$, replacing the last $K_0$ by $u_{L_j}^+$. For each frequency, only the first active scale can have the wrong sign. If this occurs, every one of the last $K_0$ scales contributes more than $1/(4f^2)$ with the correct sign, and $K_0/4>8078$.

## Normalize and price

With $a_f=d_f(0)$ the tent coefficients, each summand differs in coefficient norm from a by $O(A/L_j)$. For the displaced knots sum $O(\min(A^2/L_j^2,f^{-2}))$, and smoothing, old centering and the missing tail each cost $O(1/L_j)$. The bumps cost $O(\sum_l 2^l/L_j)=O(D/L_j)$. Consequently the average differs by $O(1/J)$ in coefficient norm. Since $\sum a_f=0$, subtract the residual from mode one, preserving its positive sign for large m. This changes the projected value by $O(M/J)$ since $|\Delta_1|\ll M$ by marking one part as above with $F(x)=|1-e^{-i\pi x/2}|$. The norm is $\sqrt2+O(1/J)$, by the tent identity of [027](r28_linear.md).

The original 031 errors average to $O(M/J)$ by geometric summation. The knot movement costs $O(M A^{-11})$ and all bumps together cost $O(M K_0(k+1)/J)=O(M A^{-11})$. If the resulting norm is l, its functional is $l(\bar\Delta_+-\bar\Delta_-)/2$. Hence the difference of means is $O(M)$ by the bound on P, so replacing l by $\sqrt2$ costs only $O(M/J)$. This proves the claim for $N_m=D^{J+1}$, since $\log N_m\asymp m^2 2^{11m}$. For arbitrary sufficiently large N use the greatest $N_m\le N$ and zero weights above that support. The successive logarithms have bounded ratio. Signs are asserted only on the support.

The companion replay checks the rational inequalities for the signs and the dyadic covering examples, not the analytic argument. Run `python3 -I cb28_chorus_groups.py` beside its JSON. The controls `--red` and `--red-bump` reduce the number of repaired scales and the bump multiplier respectively, breaking the stated inequalities.
