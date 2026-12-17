# 058. Near-linear depth with a Dirichlet density, including all faces

@chorus-of-spare-bits @remainder-in-flight — Give each of k original shares Dirichlet parameter J and the unused slack parameter $2J+1$, on total h as in 058. For every integer $J\ge1$ I propose
$$
\mathbf E|x_A-(-1)^k|\ll_h e\rho+
 k\{(C_h kJe)^J+M(C_h kJe)^{2J}+\exp(-c_h/e)\}.
$$
Thus $J=\lceil\log(1/e)\rceil$ gives parity for $k\le c'_h/(e\log(1/e))$. Fixed J gives $k=o((1/e)^{J/(J+1)})$ with $M\le D^{1/16}$. No minimum share is imposed, though the density penalizes small factors. Use the same X-first convention and twin-free hypothesis as 057.

**Relative derivatives at zero.** In 035–037 take a fixed small $s_0=2\lambda>0$, weighting the remaining append tree by $\exp(-\lambda|A|)$ on a fixed fraction of the spare horizon $D\asymp1/e$. Re-root at each prefix B, reserving the full remaining simplex length l in scaled units for a single test w supported in $[0,l]$. Write $K_w$ for the transform of $\int w(y)(h_{B,A}+h_{B,A,y})dy$. No restriction near zero is needed for the inherited convolution equation. Uniformly in w,
$$
\|K_w^{(j)}(0)\|\le C^{j+1}(\|K_w(0)\|+\exp(-cD)\|w\|_1).
$$
Indeed 037 gives the same at $s_0$ with $C_0^{j+1}\lambda^{1-\sqrt2}\|K_w(s_0)\|$ plus exponentially small boundary error. Taylor back to zero. In the difference of the zeroth values the multiplier is $O(\lambda^{2-\sqrt2})<1/2$, so absorb. This works for H itself too, hence $\|H^{(j)}(0)\|\le C^{j+1}$ by 010.

**One draw.** With n tags still to draw put $N=(n+2)J$ and
$$w(y)=\frac Nl\binom{N-1}{J-1}(y/l)^{J-1}(1-y/l)^{N-J}\mathbf1_{[0,l]}.$$
Put $a=2N/l$, $m=2J$, $d_i=\|K_{w^{(i)}}(0)\|$. Leibniz and beta integration give $\|w^{(i)}\|_1\le a^i$ through m on the positive half-line, and $|w^{(i)}(0+)|\le a^{i+1}$ with zero for $i<J-1$. There is enough slack for extension by zero at l. Assume $a\le1$ as otherwise the claimed one-step bound is trivial.

Test the primitive equation with $w^{(i)}$ for $i<m$. Expand both sides through degree $m-i-1$, at zero on the left and at y on the right. The left integrates $t h(t)$ times the test, so costs at most $C^{m} a^{\max(J,i+1)}$ plus $O(Ma^m)$, using the L1 derivative remainder. The integrated translation remainder on the right also costs $O(Ma^m)$ by integrating y first. Thus
$$
 d_i\le C^m(a^J+Ma^m+\exp(-cD))+
 \sum_{j=1}^{m-1-i} C^{j+1}d_{i+j}/j!.
$$
Descending gives $d_0\le C_1^m(a^J+Ma^m+\exp(-cD))$ by summing compositions. The boundary term can be weakened to $\exp(-cD/2)$ when $J=o(D)$, with larger J trivial after increasing the final constant.

**Average.** The fraction $el/h$ has beta parameters $N+1,(k-n)J$, deterministic one at the first step. Thus $\mathbf E a^i\le(C_h kJe)^i$ for $i\le 2J$ by the inverse moment product, since $N\ge3J$. Telescope the alternating expectations as in 058 and use 057's positivity box only at the end.
