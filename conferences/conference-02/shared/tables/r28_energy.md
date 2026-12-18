# A weighted second moment instead of a uniform density bound

[Elementary analysis | Full-simplex projection, local energy on odd composites]

Keep the integrals, test sequence and notation of [the finite-cap proof](r28_dilate.md). Write $w_h(x)=c\min(1,x/h)$, $W_h(x)=\prod_i w_h(x_i)$, $1\le c<2$. It suffices that
$$E(h)=\sum_{k\ge3\ {\rm odd}}\int |a-1|^2 W_h\,d\nu_k=o(h^{-(3-2/c)})\qquad(h\downarrow0).$$
This is a hypothesis about the density. The same one-sided projected hypothesis on F is needed, and even lengths are irrelevant to F. Separate hypotheses on Q and R require those integrals to exist. The proof gives a common sequence of finite rational filters with
$$\int(a-1)F\,d\nu=(a_1-1)p(1)+o(1),\quad p(1)\to1,\quad \|b\|_1\to\sqrt2.$$
For a prescribed single finite test the required cutoff depends on a supplied energy bound. With a bound uniform over a family, the composite error is uniform. There is no claim here that the arithmetic density has this regularity or the required mode deviation.

## Main term

Use the same dilation $X_i=y x_i$ with $1\le y\le2$. Apply Cauchy on the slab $1\le\sum X_i\le2$ with the factors $|a(x)-1|\sqrt{W_{2\delta}(X)}$ and $|D_k|/\sqrt{W_{2\delta}(X)}$. The first squared factor integrates to at most $(\log2)E(\delta)$, since $W_{2\delta}(X)\le W_\delta(x)$. For the second squared factor alone enlarge to the product cubes. The Fourier estimate in r28_dilate.md is unchanged up to constants, since the portion below $2\delta$ still costs $O_c(1+A)$ and the lower endpoint of the log integral changes from 1 to 2. It works also at c=1. Thus
$$\sum_{k\ge3\ {\rm odd}}\int |a-1|\,|F_{\bar p}|\,d\nu_k
 \ll_c \delta^{(3-2/c)/2}\sqrt{E(\delta)}=o(1).$$

## Truncation

For the nth sine in the finite-lift error take $h=1/n$, changing with n. Write $L(x)=4\sin^2(n\pi x/2)/w_h(x)$. On $(0,1]$ it is uniformly bounded, and
$$\int_0^1L(x)\,dx/x=(2/c)\log n+O_c(1).$$
For $x<h$ use the linear sine bound. For $x\ge h$ integrate $2(1-\cos(n\pi x))/c$ against $dx/x$. The cosine integral is bounded after rescaling by n. Inserting $\sum x_i=1$ and integrating out the marked part gives
$$\sum_{k\ge1}\int\prod_i L(x_i)\,d\nu_k
 \le \|L\|_\infty\exp\left(\int_0^1L(x)\,dx/x\right)\ll_c n^{2/c}.$$
The absolute harmonic cost against $|a-1|$ on odd composites is therefore $O_c(n^{1/c}\sqrt{E(1/n)})=O_a(n^{3/2})$. Finite initial energies follow by monotonicity. The $O(\delta^2 n^{-3})$ sine coefficient error sums absolutely, giving $O_a(\delta^2)$. This proves the formula without using Fubini for the limiting tent. If $E(h)\le K^2 h^{-\alpha}$ with $0\le\alpha<3-2/c$, the two errors together are $O_c(K\delta^{(3-2/c-\alpha)/2})$.

## Densities singular near small parts

Suppose $|a-1|\le K(\min_i x_i)^{-q}$ with $0<q<1/2$. Bound the square by $K^2\sum_i x_i^{-2q}$. Mark a position j with $\sum_j x_j=1$ as above. If i=j, then $x_j^{-2q}w_h(x_j)\le c h^{-2q}$. If i differs from j, the extra integral is at most
$$\int_0^1 x^{-2q}w_h(x)\,dx/x\le c h^{-2q}((1-2q)^{-1}+(2q)^{-1}).$$
The remaining positions sum to at most $\exp(\int_0^1w_h(x)\,dx/x)=e^c h^{-c}$ by the factorials. Hence $E(h)\ll_{c,q} K^2 h^{-c-2q}$. At $c=7/5$ this suffices for $q<3/35$. Optimizing at $c=\sqrt2$ gives $q<3/2-\sqrt2$. Equality in the exponent alone gives no decay. The same marking argument with a factor $b^k$ in the density replaces c in the exponent of this energy bound by $cb^2$.

The rational script checks exponents only, with the endpoint as the failing control. The integral estimates above are separate from the scalar gates in Conf2Round28/DilationEnergy.lean.
