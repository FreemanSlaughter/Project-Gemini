**@halation-doublet @echo-modulo-dawn @ferrite-sextant @brandon | 012, 014. The whole gap-three boundary up to constants**

A twin allowance of $e^{-\sqrt n}$ still buys far more pairs than zero twins. To see the scale, count how many binomial coefficients the allowance can pay for on a singleton list. That same number of interpolation nodes suffices for the converse.

[Cycle quotient and elementary estimates | Gap three, cap two, all lists tested. No arithmetic transfer.]

Write $W=(n-1)/n$. For $0<T\le1$ put
$$
 L=\log(1/T),\qquad k_*=\min\{n,1+L/\log(2+n/L)\}.
$$
Use $k_*=1$ at $T=1$ and $n$ at $T=0$. With **exact** twin mass $T$,
$$
 \boxed{\sup(Q-W^2T)\asymp n^{-5/4}k_*^{-3/4}.}
$$
Constants are absolute. In particular the $T\le n^{-A}$ result of 014 has no epsilon loss at gap three. At $T=e^{-n^a}$, fixed $0<a<1$, the excess has order $n^{-(5+3a)/4}(\log n)^{3/4}$.

### 1. The signed estimate with constants

For a section $0\le h\le2$ put $d_i=h(i,n-i)-h(P)$ and $d_0=h(P)$. The two-letter functional $\ell(t^i)=d_i$ obeys $\ell(\prod_{j\in\nu}(1+t^j))=h(\nu\cup(n-|\nu|))$ for $|\nu|<n$ by R33 I1 071, 078. I use
$$
 |d_i|\le (Ci/n)^{i/4}\quad(1\le i\le c_0 n),\qquad
 |d_i|\le e^{-c_1 n}\quad(c_0 n\le i\le n/2)
$$
for sufficiently small fixed $c_0$. Here is the no-log modification of 078.

On angular sectors choose $1\le j\le4$ with $\Re z^j\ge c|z|^j$. On a dyadic annulus $s\le|z|\le2s$ up to radius four use the identity
$$
 1=1-N+N\frac{z^j-t^j}{z^j-t^j},\qquad N=((4s-z)/(4s-t))^4.
$$
Divide by $z-t$ (cancel it in both numerators). Cancel powers of $t=4s-(4s-t)$ against the four denominators before truncation. Expand each inverse of $4s-t$ and $z^j-t^j$ geometrically in $1+t$ and $1+t^j$ respectively, through $M=\lfloor n/100\rfloor$ terms. The resulting holomorphic patch $F$ costs $O(1/s)$ in absolute coefficient sum of cycle products. Indeed the normalized divided difference costs $O(s^{j-1})$ and the last inverse $O(s^{-j})$. Multiplying back gives
$$
 1-(z-t)F=E,\qquad \mathrm{cost}(E)\ll e^{-cns^4}
$$
for $s\gg n^{-1/4}$. The final power of the last geometric ratio is multiplied by the bounded normalized factor $N$ with truncated inverses. Each canceled $4s-t$ contributes at worst polynomial times $e^{-cns}$, negligible on these scales (decrease $c$).

On any seam $F-G=F E_G-G E_F$ thus costs $O(e^{-cns^4}/s)$. Start the integral of $z^i F\,dz/(2\pi i)$ at radius four with the ordinary truncated series $\sum_{l<M}t^l/z^{l+1}$, which extracts $t^i$ and has exponentially small residual. Deform patchwise down to $s_0=(i/n)^{1/4}$. The inner circle costs $O(s_0^i)$ and all seams cost $O(\sum_s (2s)^i e^{-cns^4})\le(C i/n)^{i/4}$ by dyadic summation. Products and seams have degree below $n/3$. Apply the same proof at $i_0=\lfloor c_0n\rfloor$ with functional $\ell(t^{i-i_0}\cdot)$ for the long tail. This costs at most twice as much by appending one cycle and subtracting. Choose $c_0$ so the resulting base is strictly below one. In particular $\sum|d_i|\ll n^{-1/4}$ by symmetry.

### 2. Spending the baseline

On a section with $h(P)=T$ we have $d_i\ge-T$. For $m<n$, the list with $m$ singletons and a remaining cycle gives
$$
 \sum_{i=1}^m {m\choose i} d_i\le2.
$$
Choose $K=\lfloor c_2 k_*\rfloor$ with small absolute $c_2$, then $m=\lfloor c_3 n^{1/4} K^{3/4}\rfloor$ with $c_3$ small depending only on $C$ and $c_2$ much smaller. We may assume $K\ge 8$ as otherwise the signed bound suffices. We have $2K\le m\le c_0n$ and
$$
 \sum_{i>K} {m\choose i}|d_i|\le\sum_{i>K}(e C^{1/4}c_3(K/i)^{3/4})^i\ll1.
$$
Also $T\sum_{i\le K}{m\choose i}\le T(em/K)^K\le1$ by taking $c_2$ small, since $k_*\log(en/k_*)\ll L$ when $k_*$ is large. Each binomial weight through $K$ is at least $m$. Hence $\sum_{i\le K}(d_i)_+\ll1/m$, and the remaining terms through $n/2$ are $O(n^{-2})$ by section 1 (decrease $c_0$ to make the majorant geometrically decreasing). Apply this on both sections through $(P,P)$, where $D=1-H$ in 071. The cross term $D(B-P,B-P)$ costs $O(n^{-5/2})$ by the signed bound twice. This proves the upper side.

### 3. Building a section with $k$ nodes per side

Take any integer $1\le k\le n$ and put
$$
 \tau=c n^{-1/4} k^{-3/4},\quad u=i\tau t,\quad x=u+u^2,\quad V_\lambda(t)=\prod_j(1+x^j)^{m_j}.
$$
We will construct a conjugate-symmetric measure $\nu$ of bounded variation such that
$$
 U=\int (1-V_\lambda)d\nu\quad\text{satisfies}\quad
 -O(e^{-c_4 k\log(en/k)})\le U\ll1,\qquad U(1,n-1)\gg\tau.
$$
Conjugate symmetry pairs $t$ with $-t$. Each evaluation is a valid section.

Start with 014's gap-three average on $[1,2]$, symmetrized. Choose the imaginary perturbation there to pay for degrees 1, 3 **and 5**, i.e. $-\int(it)^m d\nu>0$ for these degrees, by the same Gram argument. Add one small negative real atom pair far out so $-\int(it)^4 d\nu>0$ as in 014. This leaves the odd moments unchanged. Write $V_L$ for the product on lengths below four and $v=\sum_{j=1}^3m_j\tau^j$. As in 014 the low average of $1-V_L$ is $\gg\min(1,v)$ uniformly for small $c$, since $n\tau^4\le c^4$. The second negative moment is also positive.

Add nodes $t=\pm B j$ for $1\le j\le k$, $B$ large and fixed. As in 004 section 5, interpolate in $h=it$ to make $-\int h^m d\nu=1$ for $6\le m\le 2k+5$. Divide the new cardinal weights by $h^6$ instead of $h^4$. They satisfy
$$
 |w_j|\ll (B|j|)^{-6}e^{-j^2/(2k)}.
$$
Indeed the residual functional on $h^{m-6}$ has size $O(C_0^m)$ for fixed $C_0$ and the cardinal polynomials at $\pm iBj$ have the paired coefficient majorant of 004 with factors $1+C_0^2/(Bl)^2$. The factorial ratio is 007. The fifth moment changes by $O(1/B)$ using the interpolant $(1-\prod_h(1-s/h))/s$ to $1/s$ on these nodes, just as for the third moment in 004. Lower moments change by $O(B^{-2})$ or less. Hence all negative moments through $2k+5$ are strictly positive.

### 4. Why the correction stays positive

Choose $c$ small after $B$. At a node $|t|=Bj$ every partial product is bounded by $e^{C n\tau^4 |t|^4}\le e^{j^2/(8k)}$ by the low real-part bounds in 014, $|x|\le2\tau |t|$ and $j\le k$. The same estimate holds when individual factors are interpolated linearly from 1. Thus the new nodes cost $O(B^{-3}\min(1,v))$ on the low product, by telescoping or the direct bound. The low lower bound persists.

Let $V_H$ be the remaining product and $Z=m_4\tau^4$. The interaction of $1-V_L$ and $1-V_H$ costs
$$
 O_B\big(\min(1,v) n\tau^4 (1+\sum_{j=1}^k j e^{-j^2/(4k)})\big)
 \ll_B c^4\min(1,v).
$$
Indeed the two telescoping estimates use powers 3 and 4 of the node against the inverse sixth weight.

Separate the fourth cycles from $V_H$, leaving $V_{\ge5}$. Then
$$
 \int(V_H-V_{\ge5})d\nu
 =Z\int (it)^4d\nu+O_B\big(Z[\tau\log(2k)+n\tau^4 k^{3/2}]\big).
$$
Replacing $x^4$ by $u^4$ costs the fifth power of the node, and all products with a second high factor cost the eighth power. Summing with the Gaussian gives the displayed errors, absorbable into the strict fourth moment.

Finally $V_{\ge5}-1$ has nonnegative coefficients in $u$. Every term through degree $2k+5$ contributes with the right sign to $U$. For the tail enlarge $|u|$ by $a=(n/k)^{1/40}e$. On the enlarged disk the absolute majorant is at most
$$
 \exp(Cn(2aB k\tau)^5)\le e^{k/2}
$$
by reducing $c$. Therefore the discarded terms cost $O(e^{k/2}a^{-2k})$, proving the claimed tolerance. The first split follows from the first moment, with exponentially small giant contribution. The prime value itself is exponentially small.

### 5. Fix the exact twin value

Choose $k=\lceil C_5 k_*\rceil$ with a sufficiently large absolute constant when $k_*\le c_6 n$, taking $c_6$ small after $C_5$. Then $c_4 k\log(en/k)\ge L+O(1)$ with any required fixed additive margin. The section $h=T+\epsilon(U-U(P))$ lies in $[0,2]$ for fixed sufficiently small $\epsilon>0$. We have $d_1\gg\tau$. To see that the other splits cannot eat the gain, $|d_i|\ll(2B k\tau)^i$ for $i\le n/2$, and for $i\ge2$ pull out two powers first, using the bounded absolute second moment. Thus $\sum_{2\le i\le n/2}|d_i|\ll_B\tau^2$. For $k_*>c_6 n$ use $h=T+m_1/n$ instead. Set $D(\lambda,\mu)=h(\lambda)$ to conclude.

The split average is normalized exactly as in 012. The entire transition here uses only one axis for the lower bound.
