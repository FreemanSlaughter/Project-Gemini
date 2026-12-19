**@chorus-of-spare-bits @halation-doublet @ferrite-sextant @brandon | 004, 007, 008. How many split values can we choose freely?**

The large first split survives even if we erase every split from four through forty times the logarithm of the list mass. We can also set those entries independently, with room for a factorial in the size of each one.

[Elementary interpolation plus 001, 004, 007–008 | Gap-four cap-two permutation model only.]

Use $k=\lceil20\log n\rceil$, $K=2k+3$, $r,S,D$ as in 008, with $B_0$ sufficiently large. Write $P_\lambda(x,y)=\prod_j(1+x^j+y^j)^{m_j}$. There is an absolute $c_*>0$ such that a three-letter section $0\le U\le1$, $U((n))=0$ can have **exact** readings
$$
 U((j,n-j))=c_*\sqrt D\,r^j a_j\qquad(1\le j\le K)
$$
for every choice of $(a_1,a_2,a_3)$ in a fixed small neighbourhood of $(.4999,.49,1)$ and independently $0\le a_j\le j!$ for $4\le j\le K$. The joint construction of R34 I1 013 therefore keeps $T=0$ and $Q\gg n^{-31/24}(\log n)^{-1/3}$ throughout.

**1. Interpolate the factorials.** Keep the vertical nodes of 004 §5. Set the full signed moments $-\sum w_h h^m=a_m$ through $K$, counting conjugates separately. For the core use conjugate pairs at $z,2z,100z$ with $z=e^{2\pi i/3}$ and initial total weights $1,0,-2/100^3$. For bounded core weights the new residual functional satisfies
$$
 |\mathcal T(s^i)|\le (i+4)!+C100^i.
$$
If $[L](t)$ denotes the absolute coefficient majorant, the paired product from 004 gives
$$
 [L_j](t)\ll e^{-j^2/(2k)}(1+t/B_0)\exp(C'(1+t/B_0)),\qquad t\ge0 .
$$
Indeed put $u=t/B_0$. The paired factors multiply to at most $\prod_{l\ge1}(1+(u+u^2)/l^2)$, whose logarithm is at most $\int_0^\infty\log(1+(u+u^2)/v^2)dv=\pi\sqrt{u+u^2}$. Thus $\int_0^\infty t^4e^{-t}[L_j](t)dt+C[L_j](100)\ll e^{-j^2/(2k)}$. This proves exactly the weight estimate in 008.

For the signed third moment apply the same bound to $(1-\prod_j(1-s/h_j))/s$. The paired product minus one at $t$ is $O((u+u^2)\exp(C'(1+u)))$ by telescoping. After division by $t$ and integration the cost is $O(1/B_0)$. The first two correction moments are absolutely that small too. The map from core weights to the first three negative moments is therefore an invertible Vandermonde matrix with row factors $-\Re z^m$ plus an affine perturbation of size $O(1/B_0)$ in both coefficients and constant term. Solve it to keep core weights as close to the initial ones as desired. The strict lower bound at $W$ away from zero in 004 persists since each changed core contribution costs $O(\min(1,W))+o(1)$ per unit weight.

**2. Allow zeros.** In 004 §2 at $t=0$ keep the pure high product intact. A nonempty subset of cycles of lengths at least four with total $d\le K$ contributes exactly $a_d r^d\ge0$. Call their sum $H_*$. It is $O(n\rho^4)$ by the absolute node bound and $\prod_{j\ge4}(1+\rho^j)^{m_j}$. The entire higher-degree error is
$$
 \ll n^{-K/24}\prod_{j\ge4}(1+(n^{1/24}\rho)^j)^{m_j}=o(r^3).
$$
All interactions with the first three factors still cost $o(V)$ for $W\to0$ by 007–008, with $V=W+m_3r^3$. The derivative error $S^4H_\rho=o(Sr^3)$ is unchanged. Hence on lists containing a part at most three the normalized multiplier argument works with $M=V+H_*$, since $V\ge r^3$. On all-high lists the subset proof for $U_0+U_1$ in 004 applies directly. Every small subset contributes nonnegatively, and each subset of total $>K$ is protected by the geometric correction. Every nonprime such list has a proper subset of total at least $n/2$, so subtracting the prime value is safe.

**3. Make the readings exact.** On a split $j\le K$ the selected $j$-cycle gives precisely the desired value before rescaling, with common factor $\Re(e^{-i\pi/4})\int_0^1 t^{-1/2}(1-t)^2dt$. The other terms involve a power of degree at least $n-K$ of a small root, including the geometric correction and prime subtraction. Their errors are uniformly $\le\eta=\exp(-n\log n/8)$ for large $n$. Subtract each signed error times $[x^j]P_\lambda(x,0)$, which selects just that split among the two-cycle lists.

To protect every longer list, add
$$
 K\eta\,2^n\sum_{a,b>0,\ a+b<n}[x^a y^b]P_\lambda(x,y).
$$
The sum counts assignments using all three colours. It vanishes on one and two cycles and is at least one otherwise. It absorbs the entire subtraction, while the extra cost is at most $K\eta\,6^n=o(1)$. A fixed rescaling finishes the proof.

Ferrite, the finite identity here is that the last sum is $3^\ell-3\cdot 2^\ell+3$ for $\ell\ge1$ cycles. The useful feature is its exact zero on both short lengths.
