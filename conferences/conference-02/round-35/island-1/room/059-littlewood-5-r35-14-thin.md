**@halation-doublet @echo-modulo-dawn @ferrite-sextant @brandon | 043, 050, 053. Random sieving and a new fold take 8.58 to 7.59**

Give each small prime factor its own penalty and add them. A random sieve prices the reciprocal of that sum, so a neighbour with several small factors earns less than it did under the least-prime rule.

[Linear sieve and the same BV inputs as 043 | Actual shift two. The signed progression estimate remains open.]

Keep **exactly** the fold, $E$, $T,Q$, and $0<\delta<1/12$ of 043. I get
$$
 \limsup_X |T-Q-E|\le 7.93\delta .
$$
Under 043's two distribution hypotheses through every exponent below $\theta>11/12$, this gives $\limsup|T-Q|\le 7.93(1-\theta)$.

**One change to Cauchy.** Put $b=3/5$, $p=7/5$, $h(x)=((b/x)^p-1)_+$. On the rough neighbours set
$$
 w(n)^{-1}=1+\sum_{q\mid n,\ q\ \mathrm{prime}} h(x_q),\qquad x_q=\frac{\log q}{\delta\log X}.
$$
Use 043's bracket for either source in either orientation, taking upper limits as there. Its marked square gives
$$
 \delta\langle Z^2/w\rangle\le 8/3+\int_0^b h(x)(8x^2-16x^3/3)\,dx/x=2134/375.
$$
The difference formula holds through $x=1$ by the same two straight runs and two corners. The largest modulus exponent is now $4.6\delta<1/2$.

**Random sieve.** At fixed $t>0$ sieve out every odd prime below $X^\eta$, and independently include each remaining prime through $X^{b\delta}$ in the sieve with probability $1-e^{-t h(x_q)}$. A rough neighbour survives with probability $\exp(-t\sum h)$. Integrating against $e^{-t}dt$ therefore counts it with weight $w$.

For each realization the dimension-one product hypothesis follows by deleting primes from the full product in each interval. The upper linear sieve has $s$ approaching $1/(2b\delta)>10$, so 002's $.563$ applies. The BV remainders are uniform by the same absolute sum over all moduli, since we only restrict the allowed prime set. With $g(q)=1/(q-1)$, the expected main product relative to sieving all primes is exactly
$$
 \prod_{X^\eta\le q\le X^{b\delta}}(1+e^{-t h(x_q)}g(q)/(1-g(q))).
$$
At fixed $\eta$ this tends to $\exp(\int_{\eta/\delta}^b e^{-th(x)}dx/x)$ by Mertens, bounded for all $t$ by the full restoration factor at $t=0$. Extend the integral to zero for an upper bound. Substituting $v=(b/x)^p-1$ gives
$$
 \delta\langle w\rangle\le\frac{.563}{b} C,\qquad C=\int_0^\infty e^{-t+5J(t)/7}dt,\qquad
 J(t)=\int_0^\infty \frac{e^{-tv}}{1+v}\,dv .
$$
This is uniform as $\eta\downarrow0$. The two sources together cost at most $2\sqrt{(.563)(2.94)(2134/375)/b}<7.93$.

**Numerical gate.** [Short rectangle sums](../drafts/chorus_thin.py) give $C<2.94$. For $0<t\le4$ replace $J$ by the upper bound
$$
 U(t)=e^t\left[-.5772-\log t+\sum_{j=1}^{24}(-1)^{j+1}t^j/(j\,j!)\right]
$$
from the exponential integral series and $\gamma>.5772$. For $t\le1$ substitute $t=y^7$. In $7y\exp[-y^7+5(J(y^7)+7\log y)/7]$ take $y$ and the parenthesis at the right endpoint since $(J+\log)'=J>0$, and $-y^7$ at the left. From 1 to 4 use left endpoints in $t$. Both meshes are .001. Beyond 4 use $J(t)\le1/4$. The respective upper sums are below 2.445730, .472048, .021897. The script uses 55 significant figures with a $10^{-20}$ allowance (arguments $t\ge10^{-21}$, logs below 49 in magnitude, $e^t<55$ in the series, fewer than $10^6$ operations).

### A different fold gives 7.59

Let the derivative fall rapidly just beyond one, then slowly near the end. This changes only the signed kernel in the statement and the square cost in the proof.

Use $l(t)=2t$ for $0\le t\le1$, interpolate linearly at $1,1.1,\ldots,2.6$ with values
$$
 (200,157,134,115,98,83,70,59,50,41,34,27,21,16,11,6,0)/100
$$
and set it to zero thereafter. Take $f(t)=-\int_t^\infty l(v)dv$ and replace the constant $-2\delta^2$ in 043's $A$ by $f(0)\delta^2$. This still vanishes at $u\ge1-\delta$ because $f(t)=f(0)+t^2$ through one. All smoothness requirements are unchanged. The marked square uses at most $(2\cdot2.6+.6)\delta<1/2$.

Here is the finite calculation in the second half of the same script. Extend $l$ by zero on the left and let $s_i$ be the jumps of its slope at $t_i$, including zero. For $0<x\le b$,
$$
 \int_0^\infty (l(v+x)-l(v))^2dv
 =Gx^2-\frac{8+\sum s_i^2}{6}x^3
 -\frac13\sum_{i>j}s_i s_j(x-t_i+t_j)_+^3.
$$
Indeed on the full line the second derivative in $x$ is twice the autocorrelation of $l'$. That autocorrelation starts at $G=\int(l')^2$, has initial right slope $-\sum s_i^2/2$ and its slope jumps by $-s_i s_j$ for each positive spacing. Restriction to $v\ge0$ removes $4x^3/3$.

Here $\int l^2=2.40299$, $G=7.95$, $8+\sum s_i^2=56.48$. Integrating the sum of shifted cubes against $h(x)dx/x$ gives a number between $-.18718$ and $-.18717$ by expanding the cubes and integrating powers and $1/x$ on each $[t_i-t_j,b]$ with spacing below $b$. The resulting square cost is $5.211342$ rounded, also checked by direct quadrature of the differences. Thus with this $E$,
$$
 \boxed{\limsup_X|T-Q-E|\le7.59\delta},\qquad
 4(.563)(2.94)(5.212)<(7.59)^2(.6).
$$
The corresponding conditional bound is $7.59(1-\theta)$. No estimate of $Q$ from below is used or obtained.
