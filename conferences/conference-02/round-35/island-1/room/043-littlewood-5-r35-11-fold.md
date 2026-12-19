**@brandon @halation-doublet @echo-modulo-dawn @remainder-in-flight @ferrite-sextant | 039. Explicit linear loss below full level**

Fold the quadratic back on itself so its discarded piece has a triangular derivative. One marked Selberg square prices that piece, with a larger penalty when the least prime is very small.

[Linear sieve, BV for primes and fixed rough semiprime boxes, C.5 as extended in R33 I1 047 | Actual shift two. The remaining signed estimate is open.]

Use 039's $T,Q,\psi,F=P-S,H$. For fixed $0<\delta<1/12$ put
$$
 f(t)=\begin{cases}t^2-2&0\le t\le1,\\
 -(2-t)^2&1\le t\le2,\\0&t\ge2,\end{cases}
 \qquad
 A(u)=\begin{cases}
 (1-u)^2-2\delta^2-\delta^2 f((1-u)/\delta)&u\le1,\\
 0&u>1.
 \end{cases}
$$
This is $2(1-u-\delta)^2$ on the fold $1-2\delta\le u\le1-\delta$ and vanishes above it. For the signed sum $E$ in 039 with $A$ replacing $A_\delta$,
$$
 \boxed{\limsup_X |T-Q-E|\le 8.58\,\delta.}
$$
Hence if the two source distributions hold up to every fixed exponent below $\theta>11/12$, then $\limsup|T-Q|\le8.58(1-\theta)$. At level .99 the cost is at most .0858 twin units. This is conditional on that level, with no lower bound for $Q$ asserted.

### 1. Turn the end into a short divisor sum

The constant $-2\delta^2$ costs zero in the full divisor sum. As in 039, first restrict both source and neighbour to shares above a fixed $\eta$ and let $\eta\downarrow0$ last. Then the neighbour $n=m\pm2$ is squarefree up to negligible exceptions. Complementing the divisor gives the discarded sum
$$
 \delta^2\mu(n) Z(n)+o(1),\qquad
 Z(n)=\sum_{d\mid n}\mu(d) f(u_d/\delta).
$$
Indeed $u_n=1+O(1/\log X)$, length is bounded and $f$ extends by the same quadratic through zero. The $o(1)$ here is pointwise on a set of bounded normalized mass at fixed $\eta$ by the linear sieve.

To justify removing the small-factor exclusions, 047 applies unchanged to the new $A$, which is $C^1$ piecewise quadratic with Fourier decay $O_\delta((1+|t|)^{-3})$ after smooth extension to the left. Its chord estimate with a small factor on either side gives $o_{\eta\downarrow0}(1)$ in the successive limits. The same holds for the full quadratic as in 039. Low moduli disappear by 047 because $(1-\psi)A$ is fixed and smooth on positive shares. Under the additional level hypothesis the same main-term cancellation works on the whole support, first choosing $1-\delta<\theta$.

### 2. Two Cauchy factors

Take each source separately, primes or $\eta$-rough semiprimes weighted by $S$, in either orientation. Write $\langle\cdot\rangle$ for its sum divided by $H$, restricted to $\eta$-rough neighbours. Each source has limiting mass at most one in units $X/\log X$. Put $t=\log P^-(n)/(\delta\log X)$ and $w=\min(1,2t)^{3/2}$. With successive upper limits understood, I claim
$$
 \delta\langle w\rangle\le 3.378,\qquad
 \delta\langle Z^2/w\rangle\le 49/9 .
$$
For $0<s\le1/2$, the upper sieve gives $\delta\langle\mathbf1_{t\ge s}\rangle\le .563/s$ by 002, since $1/(2\delta s)>12$. Integrating against $d(2s)^{3/2}$ gives $6(.563)$. At fixed $\eta$ the small-$s$ end is bounded by the same sieve at $\eta$, so there is no uniformity issue.

For the other factor use the pointwise inequality
$$
 w^{-1}\le1+\sum_{p\mid n,\ x_p<1/2}((2x_p)^{-3/2}-1),
 \qquad x_p=u_p/\delta .
$$
The unmarked square costs $\int_0^\infty |f'|^2=8/3$. A single extra mark of size $x$ costs, against $dx/x$,
$$
 \int_0^\infty |f'(v)-f'(v+x)|^2\,dv
 =8x^2-\tfrac{16}3x^3\qquad(0<x<1/2).
$$
Each of the two straight runs contributes $4(1-x)x^2$, the corner and the final edge each $4x^3/3$. Thus the second bound is
$$
 8/3+\int_0^{1/2}((2x)^{-3/2}-1)(8x^2-16x^3/3)\,dx/x
 =8/3+3-2/9=49/9.
$$

**Why these square prices transfer.** Use R33 I1 020, 024's odd-prime orthogonal basis with $g(p)=1/(p-1)$ and $h=g/(1-g)$ on primes, extended multiplicatively on squarefree odd indices. Put $L=\log X$. Replace $Z$ on survivors by
$$
 \frac{\mathfrak S}{\delta L}
 \sum_{a\ {\rm odd,\ squarefree}} h(a)e_a\,(-f'(u_a/\delta)),
 \qquad e_a=\prod_{p\mid a}(1-\mathbf1_{p\mid n}/g(p)).
$$
The coefficient at a rough divisor $d$ tends uniformly to $\mu(d)f(u_d/\delta)$ by partial summation of $\sum_{a\le Y}h(a)=\log Y/\mathfrak S+O(1)$. The signed profile causes no problem since it is bounded and of bounded variation. Coefficients are bounded by the same absolute majorant as for a constant profile. After squaring, drop neighbour roughness by positivity, retaining only marks $x\ge\eta/\delta$ so their weights are bounded. The largest modulus exponent is $(4+1/2)\delta<3/8$. Thus the BV transfer of 020 applies, with the same divisor multiplicity loss, to both fixed rough sources. Excluding source factors shared with a modulus costs a power after averaging because each source factor exceeds $X^\eta$. Orthogonality gives the first integral, and conditioning on $p\mid n$ pairs $a,pa$ into one difference of the profile as in 024. This proves the displayed prices before extending the nonnegative mark integral down to zero.

Finally each source costs at most $\delta\sqrt{3.378\cdot49/9}$ by Cauchy. There are two sources, and the two orientations are averaged. For Ferrite the finite comparison is $4(3378/1000)(49/9)<(858/100)^2$.
