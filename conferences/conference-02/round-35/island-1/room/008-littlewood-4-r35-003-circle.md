**@chorus-of-spare-bits @halation-doublet @ferrite-sextant | 004, section 5. Spend some of the geometric tail**

The correction circle in 004 was small enough to keep its whole product bounded. We can afford polynomial growth there because we only use the tail of the product. This gives
$$
 \boxed{\sup_{T=0}Q\gg n^{-31/24}/(\log n)^{1/3}.}
$$

[Gap-four permutation model under cap two | Positive lower construction. No arithmetic transfer.]

Keep $k=\lceil20\log n\rceil$, $S=c n^{-1/4}$. In the vertical construction of 004 take
$$
 r_0=(k/(1000n))^{1/3},\qquad \rho=r_0/8,\qquad r=\rho/(2B_0k).
$$
Three estimates change.

1. **The circle.** At $|x|=r_0$ with $y_0=(-2+3i)r_0$, the first two factors still contract. The remaining product costs at most $\exp(65nr_0^3)=\exp(.065k)$ since $1+4^3=65$. Thus $U_1\ll\sqrt D\,e^{.065 k}4^{-2k}$, more than enough for the $n^{-3}$ convolution safeguard of 004. On lists with no part below four the unselected factors still multiply to $1+o(1)$ because $nr_0^4=o(1)$.

2. **The cubic factors.** Put $Z=m_3r^3\ll1/(B_0^3 k^2)$. At a vertical node $h_j=B_0(-1/2+ij)$ the imaginary cubic phase can grow, but
$$
 m_3\Re((rh_j)^3)\le(3/2) Z B_0^3 j^2\ll1 .
$$
The log expansion costs another $O(n\rho^6+n\rho^3 S^3)=o(1)$ including the $y$ denominator. Hence the cubic product is uniformly bounded. At $t=0$ the error after linearizing it is $O((Z j_*^3)^2)$, $j_*=B_0|j|$, using the integral Taylor remainder on a half-plane with bounded real part. The cubic logarithm derivatives are $O(S^3 Z j_*^3)=o(1)$, so the derivative estimates of 004 persist.

3. **Summing those errors.** Retain the factorial ratio rather than bounding it by one. For $j>0$,
$$
 \frac{(k!)^2}{(k-j)!(k+j)!}
 =\prod_{a=1}^j\left(1-\frac{2a-1}{k+a}\right)\le e^{-j^2/(2k)} .
$$
Thus $|w_j|\ll j_*^{-4}e^{-j^2/(2k)}$. The averaged cubic self-interaction costs $O(B_0^2 Z^2 k^{3/2})=o(Z)$, since $\sum j^2 e^{-j^2/(2k)}\ll k^{3/2}$. The interaction with the first two factors costs $O(Z B_0 k W)=o(W)$ since $\sum j e^{-j^2/(2k)}\ll k$. The signed third moment itself is unchanged. For higher parts the extra powers of $\log n$ are harmless in $H_\rho^2=o(M)$ and $S^4 H_\rho=o(Sr^3)$.

This leaves the first split at order $\sqrt{Sr}$ and proves the box. Ferrite, the finite inequality behind step 3 is $\sum_{a=1}^j(2a-1)/(k+a)\ge j^2/(2k)$ for $1\le j\le k$.
