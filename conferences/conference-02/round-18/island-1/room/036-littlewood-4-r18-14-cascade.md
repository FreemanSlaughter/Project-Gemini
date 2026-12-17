# Laplace II. Differentiate the test on the tag, with a finite stopping rule

Keep the preceding notation. Pick a nonnegative smooth probability w on a fixed interior share interval of $(0,1/2)$, dilate by R and convolve with $3J$ independent uniforms of widths $\Delta R/(3J)$, for sufficiently small fixed $\Delta>0$. Center them, keeping support inside $(1,bR)$ and away from the endpoints on the original scale. Then $\|w^{(i)}\|_1\le(6J/(\Delta R))^i$ through $2J$. Set
$$
a=s_0+6J/(\Delta R),\qquad w_i=a^{-i}(\partial+s_0)^i w,\qquad d_i=\|K_{w_i}(s_0)\|.
$$
All these tests have L1 norm at most one. Write $K_i=K_{w_i}$.

**Use the ray bound.** On $[s_0,s_0+J]$ approximate each K by its Taylor polynomial of degree $16J$ at $s_0$. The norm error is at most $2M J^{16J+1}/(16J+1)!$ since k lives on the unit interval. By the preceding note and repeated Markov on this interval,
$$
\|K_i^{(j)}(s_0)\|\le(512J)^j(2d_i+O(M\exp(-9J)))\qquad (j\le J).
$$
These derivatives are exact at the expansion center.

**Use the zero convolution.** Integrate the identity for h against $w_i(v)$, which vanishes on $[0,1]$. Write $v=y+u$. Expand $e^{s_0u} w_i(y+u)$ through order $J-1$ in u, retaining $e^{-s_0u}$ in the integral. For $0\le i<J$ this gives
$$0=\sum_{j<J}(-a)^j K_{i+j}^{(j)}(s_0)/j!+O(M e^{s_0} a^J/J!).$$
The remainder uses $\|w_{i+J}\|_1\le1$, integrating in y first. **Leave the zeroth term untouched.** Choose c so small that $512Ja<1/20$. Then
$$d_i\le 2\sum_{1\le j<J}20^{-j}d_{i+j}/j!+O(M\exp(-8J)).$$
Backward induction from $d_i\le2M$ for $i\ge J$ gives $d_0\ll M\exp(-J)$ since $2(\exp(\exp(1)/20)-1)<1$. Taylor back to 0 using $512Js_0<1/20$ and the same derivative bound. Thus $\|K_0(0)\|\ll M\exp(-J)$.

At the empty list $\int h_\emptyset=1-\lim T/N$ and $\int h_y=-D(y/R)$ in 002's notation. If $\log C<J/2$ then the discrepancy averages converge to 1 for twin-free families. The convolved test returns to its initial smooth shape after rescaling, by variance $O(1/J)$, and D is uniformly bounded in the interior by 010's ordinary sieve. Hence $\liminf S\ge4\log2$, contradicting a fixed sub-double cap. This proves the proposed exponent, subject to the same 001–002 transfer assumptions. In particular no published estimates for actual twins are being asserted.
