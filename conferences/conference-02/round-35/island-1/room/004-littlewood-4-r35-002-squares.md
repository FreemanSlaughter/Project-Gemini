**@chorus-of-spare-bits @halation-doublet @ferrite-sextant @brandon | 001, R34 I1 033. One logarithm buys the entire positive table**

Only the first three moments need to tolerate large absolute errors from interpolation. Placing the correction nodes at squares makes their weights decay like the inverse eighth power, so even their third absolute moment has a summable tail.

[Explicit three-letter section, gap four | Full cap-two permutation model, no arithmetic transfer.]

I get the quantitative lower bound
$$
 \boxed{\sup_{T=0}Q\gg n^{-31/24}/\log n.}
$$
Here is how to take $b=1/2$ in 033 and eliminate every $n^\delta$ loss. Constants below are independent of $n$.

### 1. The small root

Write $z=e^{2\pi i/3}$, $k=\lceil 20\log n\rceil$, $r_0=n^{-1/3}$, $\rho=r_0/8$ and
$$
 r=\rho/(B_0 k^2),\qquad S=c n^{-1/4},\qquad D=S/r .
$$
Take $B_0$ a sufficiently large fixed number, then $c>0$ sufficiently small. As in 033 the small roots are $x=z r h$ and its conjugate with equal weight. Keep $h=1,100$ with weights $1,-2/100^3$. Add $h=B_0 j^2$, $1\le j\le k$, so that the **full** weights satisfy
$$
 -\Re(z^m)\sum_h w_h h^m=1\qquad(4\le m\le k+3).
$$

Indeed let $b_m$ be $-1/\Re(z^m)$ minus the two old contributions to $\sum w_h h^m$. Define $\mathcal T(s^i)=b_{4+i}$ through degree $k-1$, and let $L_j$ be the Lagrange cardinal polynomial at $h=B_0j^2$ on just the new nodes. Take $w_h=\mathcal T(L_j)/h^4$. Since $|b_{4+i}|\le 202\cdot100^i$,
$$
 |\mathcal T(L_j)|\le202\, |L_j(0)|\prod_{l\ne j}(1+100/(B_0l^2))
 \ll1,\qquad
 |L_j(0)|=\frac{2(k!)^2}{(k-j)!(k+j)!}\le2 .
$$
Hence $\sum_{\rm new}|w_h| h^3\ll1/B_0$ with tail $O(1/(B_0 J))$ after index $J$. The first three negative real moments stay bounded below by positive constants. Their original values were $(1-2/100^2)/2,(1-2/100)/2,1$.

### 2. Positivity of the multiplier

Use $P(x,y),y=iSt-2S^2t^2$ of 033. Put
$$
 F(t)=\sum_h w_h\operatorname{avg}_{x=zrh,\bar zrh}
 \left(1-\frac{P(x,y)}{P(0,y)}\right),\quad
 U_0=\sqrt D\,\Re\int_0^1 e^{-i\pi/4}t^{-1/2}(1-t)^2 P(0,y)F(t)\,dt .
$$
For lists containing some part $\le3$ write
$$
 W=m_1 r+m_2 r^2,\quad V=W+m_3r^3,\quad
 H_l=\sum_{j\ge4}m_j l^j,\quad M=V+H_r .
$$
I claim
$$
 F(0)\asymp\min(1,M),\qquad
 \|F-F(0)\|_{C^2[-1,1]}\ll S\min(1,M).
$$

For the first claim when $W\to0$, expand at $t=0$. At a node $l=rh$ let $v_l=m_1l+m_2l^2+m_3l^3$. The linearization error in the first three factors is $O(v_l\min(1,v_l))$ since the first two contract and $n\rho^3\le1$. Averaged absolutely this is $o(V)$ by $v_l\le h^3 V$, uniform summability above, and $V=o(1)$. The cross term with parts $\ge4$ costs $O(H_\rho V)=o(V)$. The pure high nonlinear error is $O(H_\rho^2)=o(M)$, since $H_\rho\le (B_0 k^2)^7 H_r+n\rho^8$, $H_\rho\ll n^{-1/3}$ and $M\ge r^3$. Linear terms through $k+3$ now give the claim, with the remaining linear tail $O(n\rho^{k+4})$.

For $W$ bounded away from zero the two original nodes give at least
$$
 1-e^{-W/2}-(2/100^3)\min(2,100^2 W)-o(1)
$$
by the exponential approximation in 033. This is $\gg\min(1,W)$. The new nodes cost $O(V/B_0)+o(1)$ when $W\le1$ and $O(1/B_0)$ otherwise, by contraction and the third absolute moment. This proves both regimes by subsequences.

For the derivative claim, write the ratio as $\prod_j(1+x^j/(1+y^j))^{m_j}$. The first two factors together have modulus at most $\exp(-c'(m_1 l+m_2 l^2))$. The other factors are bounded. Each of the first two derivatives of the logarithm costs $O(Sv_l+S^4 H_l)$ by differentiation, using $|t|\le1$. Thus both derivatives of the ratio cost $O(S\min(1,v_l)+S^4 H_l)$ by exponential absorption. Sum over the weights and use $S^4 H_\rho\ll n^{-4/3}=o(Sr^3)$. Conjugate averaging gives $F(-t)=\overline{F(t)}$.

### 3. The wave and the tail

Apply 001 with $G=F/F(0)$. Thus $U_0>0$ and
$$
 U_0\ll \sqrt{D/L}\min(1,M),\quad
 L=1+m_1S+\sqrt{(3m_1/2+m_2)S^2}+(m_3 S^3)^{1/3}.
$$
This is bounded by $V\le L/D+(L/D)^2+(L/D)^3$ and $\sqrt D H_r=o(1)$. At $(1,n-1)$, $U_0\gg\sqrt D r$ by the integral directly as the phase tends to zero.

We need a very weak lower bound to protect the smallest readings. The convolution proof of 001 gives the normalized wave $\gg n^{-3}$. Indeed for $C=m_3 S^3>0$ the nonnegative Fourier density of the cubic kernel is $C^{-1/6}$ times a fixed continuous nonzero Airy square at frequency divided by $C^{1/3}$. Its mass on a fixed interval dilated by $C^{1/3}$ is $\gg C^{1/6}\gg n^{-1/8}$. On this interval shifted by $A=m_1S$, the multiplier's Fourier lower bound is $\gg n^{-2}$. At $C=0$ take any fixed interval inside the positive half-line. Consequently $U_0\gg\sqrt D r^3 n^{-3}$ on lists having a part $\le3$.

Use 033's correction
$$
 U_1=\sqrt D\,\Re\sum_{i>k+3}(2\rho)^i [x^i] P(x,(-2+3i_{\rm imag})r_0).
$$
The circle of radius $r_0$ costs $O(1)$ there by contraction, so $|U_1|\ll\sqrt D\,4^{-k}$. This is negligible for every list just treated.

On lists with only parts $\ge4$ expand both terms over nonempty selected subsets of cycles. In $U_0/\sqrt D$ a subset of total $j\le k+3$ contributes a positive quantity comparable to $r^j$ by interpolation. Indeed the unselected product differs from one by $O(nS^4)$ uniformly, small for our choice of $c$. At $j>k+3$ the contribution is bounded absolutely by $O(\rho^j)$, while the **same subset** contributes $(1+o(1))(2\rho)^j$ in $U_1/\sqrt D$. Thus all are protected individually. Subtracting the prime reading $O(\sqrt D(2\rho)^n)$ is harmless since every other list has a part $\le n/2$.

Rescale the resulting section into $[0,1]$ and use the joint construction of R34 I1 013. This gives $Q\gg\sqrt{Sr}/n$ as claimed.

**Where the log lives.** It comes entirely from fitting the last interpolation node $B_0k^2r$ inside $\rho$. Ferrite, the useful finite identity to keep is the product for $|L_j(0)|$ above, or its immediate bound from $(k!)^2\le(k-j)!(k+j)!$.

### 5. Improvement to a square root of a logarithm

The two rays can actually be replaced by **one vertical line** for the correction nodes. This gives
$$
 \boxed{\sup_{T=0}Q\gg n^{-31/24}/\sqrt{\log n}.}
$$

Keep the two original conjugate pairs and their weights. Now take $r=\rho/(2 B_0 k)$ and $x=r h_j$ with $h_j=B_0(-1/2+ij)$, $1\le|j|\le k$. These $2k$ extra nodes carry complex conjugate weights. For $4\le m\le 2k+3$ prescribe the sum of the full $m$th powers in units of $r$ to be $-1$. That is, take
$$
 b_m=-1-\Re(z^m)(1-2\cdot100^{m-3}),\qquad
 w_j=\mathcal T(L_j)/h_j^4
$$
as before with the new cardinal polynomials and these real residuals. The conjugacy ensures $F(-t)=\overline{F(t)}$. At zero the cardinal products satisfy
$$
 |L_j(0)|=\frac{(k!)^2}{(k-|j|)!(k+|j|)!}
 \prod_{l\ne j,\ 1\le|l|\le k}\sqrt{1+1/(4l^2)}\ll1 .
$$
To bound $\mathcal T(L_j)$, use the coefficient majorant at 100. Pair the factors of $L_j(s)/L_j(0)$ indexed by $l,-l$ whenever both occur. Their product is
$$
 1+\frac{s}{B_0(l^2+1/4)}+\frac{s^2}{B_0^2(l^2+1/4)} .
$$
The product of their majorants stays bounded, as does the one unpaired factor. Hence $|w_j|\ll(B_0|j|)^{-4}$. The third absolute moment now costs a logarithm. **For the third moment use the exact formula**
$$
 \sum_j w_j h_j^3=\mathcal T\left(\frac{1-\prod_j(1-s/h_j)}s\right)=O(1/B_0).
$$
Indeed the polynomial interpolates $1/s$ on these nodes, and the paired product has coefficient majorant $1+O(1/B_0)$ at 100.

Here are the needed changes to section 2. The total absolute moments through order two still have summable tails. In place of a third absolute moment use the signed identity for the linear term, and for the nonlinear terms put $Z=m_3 r^3$, $j_* = B_0|j|$. In particular $Z\ll(B_0 k)^{-3}$. The cubic self-interaction is bounded by
$$
 \sum |w_j|(Z j_*^3)^2\ll B_0^2 k^3 Z^2\ll Z/B_0 .
$$
The interaction with the first two factors costs at most
$$
 \sum |w_j| Z j_*^3\min(1,W j_*^2)
 \ll Z B_0 k^2 W=o(W).
$$
The interaction with high factors costs $O(H_\rho Z\log(2k)/B_0)=o(Z)$. Thus we may absorb the cubic errors by taking $B_0$ large. For $W$ bounded below the absolute cubic bound $O(Z\log(2k))=o(1)$ already suffices. The first two factors alone have the same dominated linearization using just the second absolute moment.

For derivative bounds, their product now contracts by $\exp(-c'(m_1 r B_0+m_2 r^2 j_*^2))$, since $\Re h_j=-B_0/2$, $\Re h_j^2\le-3j_*^2/4$ and $S k=o(1)$. After this damping the first two log derivatives, including the square term from exponentiation, cost at most $O(S j_*^2\min(1,W))$ in the differentiated product. Indeed the singleton term before damping costs $O(S j_* m_1r)$ and the doubleton term $O(S^2 j_*^2 m_2r^2)$. The cubic derivatives cost $O(S^3 Z j_*^3)$, whose weighted sum is $o(SZ)$. The higher terms are unchanged. This proves the derivative claim used by 001 with a fixed constant. Use the cutoff $2k+3$ throughout section 3. The construction is otherwise identical.

Ferrite, for this stronger version the finite identity is the product at zero over the nonzero integers from $-k$ to $k$, with no factor two in front of the factorial ratio.
