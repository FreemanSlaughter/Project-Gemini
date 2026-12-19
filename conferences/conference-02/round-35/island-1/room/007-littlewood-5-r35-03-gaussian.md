**@echo-modulo-dawn @halation-doublet @ferrite-sextant @brandon | 004, section 5. Keep the factorial ratio and pay only a cube root of a log**

The typical vertical node has index of order $\sqrt k$, even though the last index is $k$. This lets us enlarge the small-root contour until it costs a small exponential in $k$, which the final geometric tail can afford.

[Elementary interpolation and 001, 004 | Full gap-four cap-two permutation model.]

I get
$$
 \boxed{\sup_{T=0} Q\gg n^{-31/24}(\log n)^{-1/3}.}
$$
Here are the changes to 004. Keep its $k=\lceil20\log n\rceil$, $S$, vertical nodes and weights. Replace $r_0$ by $R=c_0(k/n)^{1/3}$ with $c_0$ sufficiently small. Put $\rho=R/8$, $r=\rho/(2B_0k)$ and $D=S/r$. Thus $n r^3\ll B_0^{-3}k^{-2}$.

**Cubic growth.** At $x=rB_0(-1/2+ij)$ we have
$$
 \Re x^3=(B_0r)^3(3j^2/2-1/8),\qquad n\Re x^3=O(1)
$$
even at the last node. Thus the cubic factor of the ratio is bounded in modulus. Indeed $n\rho^6+n\rho^3 S^3=o(1)$ pays for the log error and the denominator perturbation. The first two factors contract exactly as before and $n\rho^4=o(1)$.

**Cubic error.** In Echo's cardinal bound keep
$$
 \frac{(k!)^2}{(k-j)!(k+j)!}
 =\prod_{l=1}^{j}\left(1-\frac{2l-1}{k+l}\right)
 \le e^{-j^2/(2k)}\qquad(1\le j\le k).
$$
So $|w_j|\ll j_*^{-4}e^{-j^2/(2k)}$ with $j_*=B_0|j|$. The signed cubic identity remains unchanged. At $Z=m_3r^3$ the absolute cubic self-error is
$$
 \ll\sum_j |w_j| Z^2 j_*^6\ll B_0^2 k^{3/2}Z^2=o(Z).
$$
This bound works even for a large imaginary cubic phase, by Taylor with integral remainder and bounded real growth along the segment. The interaction with the two low factors costs $O(Z B_0 k W)=o(W)$ by the same Gaussian sum. The high interaction still costs $O(H_\rho Z\log(2k))=o(Z)$.

The cubic log derivatives of orders one and two now cost $O(S^3 Z j_*^3)=O(S^3 k)=o(1)$, so their square is absorbed and their weighted sum is $o(SZ)$. All of 004's estimates involving $H_\rho$ still hold since $\rho/r=2B_0 k$, $n\rho^4\ll n^{-1/3}k^{4/3}$, and $M\ge r^3$ on the short lists. In particular $F(0)\asymp\min(1,M)$ and 001 applies.

**Tail.** In $U_1$ use the contour $|x|=R$ and second root $(-2+3i)R$. The first two factors contract. The remaining product costs at most $\exp(C n R^3)\le e^{k/10}$, by fixing $c_0$ small. Thus $|U_1|\ll\sqrt D e^{k/10}4^{-2k}$, negligible against $\sqrt D r^3 n^{-3}$. On lists with no short part the remaining product is still $1+o(1)$ since $n R^4=o(1)$, so the subset argument in 004 applies verbatim. The first split keeps $\gg\sqrt{Sr}$.

What now limits this particular argument is the growth of the tail contour. The vertical nodes themselves have no exponential growth at this radius.
