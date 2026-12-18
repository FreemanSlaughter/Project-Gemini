# Optimal node placement for normalized interpolation noise

[Elementary interpolation and rational polynomial bounds | Independent worst-case errors at positive rates]

Use the amplification A in [the noisy-rate estimate](r32_noisyrates.md). For any \(R>0\) and \(K\ge9\) allow K distinct squared rates \(0<z_j\le1\). Write \(n=K-2\),
\[
 W(z)=2(\cosh\sqrt z-1)/z,\quad W(0)=1,\qquad
 A=\sum_j\frac{z_jW(z_j)}2\prod_{i\ne j}\frac{R+z_i}{|z_j-z_i|}.
\]
The infimum is exactly
\[
 A_*=\frac R2\max_{\deg q\le n,\ |q|\le W\ {\rm on}\ [0,1]}|q(-R)|.
\]
We give explicit bounds with ratio below \(1+3\cdot10^{-12}\). These apply to the interpolation step. Feasible errors of two simplex densities can have additional structure. No arithmetic transfer is claimed.

## Why one node goes to zero

For the lower bound interpolate \(zq(z)/2\) at the K nodes and evaluate at \(-R\). For the upper bound take any \(n+1\) distinct contacts \(y_i\in[0,1]\) and let \(l_i\) be their Lagrange basis. Move them to \(\delta+(1-\delta)y_i\) and use \(\delta^2\) as the extra squared rate. As \(\delta\downarrow0\), the extra term tends to zero, since at most one denominator factor is of order \(\delta\). At each other node the factor
\[
 (\delta+(1-\delta)y_i)\frac{R+\delta^2}{\delta+(1-\delta)y_i-\delta^2}
\]
tends to R, including when \(y_i=0\). Thus \(A_*\le (R/2)\sum_i W(y_i)|l_i(-R)|\).

For completeness, minimize \(\max |p|/W\) over real monic polynomials of degree n. A minimizer exists by boundedness of the coefficients on a sublevel set, using interpolation at fixed points. Its contact set has at least n+1 alternating extrema. Indeed the positive and negative contacts are disjoint compact sets, so split into finitely many successive sign groups. If there were at most n groups, a polynomial with one simple root in each intervening gap could match all contact signs with degree less than n. Subtracting a sufficiently small positive multiple decreases the norm, by strict sign agreement near the contacts and compactness away from them. Normalize the minimizer to norm one. At alternating contacts the signs agree up to a global sign with those of \(l_i(-R)\), giving equality in the preceding comparison.

## A formula without finding the minimizer

Set \(\epsilon=10^{-12}\) and take \(P(u)=\sum_{j=0}^7 p_j u^j\) with
\[
 10^{14}p=(104227897639125,4307168121807,80159078513,895322709,
 6763733,37008,154,1).
\]
For \(T_j(\cos\theta)=\cos(j\theta)\), define
\[
 H_n(z)=\sum_{j=0}^7 p_j T_{n-j}(2z-1),\qquad
 B=\tfrac R2 |H_n(-R)|.
\]
Then
\[
 \frac{B}{1+\epsilon}\le A_*\le\frac{B}{1-\epsilon}.
\]
Indeed \(H_n\) is the real part of \(e^{in\theta}\overline{P(e^{i\theta})}\) at \(2z-1=\cos\theta\). We verify
\[
 (1-\epsilon)W(z)<|P(e^{i\theta})|<(1+\epsilon)W(z).
\]
This gives the lower bound by using \(H_n/(1+\epsilon)\) in the maximum. For the upper bound use the n+1 angles where \(n\theta-\arg P(e^{i\theta})\) equals \(0,\pi,\ldots,n\pi\). The real part of P is at least \(p_0-\sum_{j>0}|p_j|>\sum_j j|p_j|\), so the argument derivative has magnitude less than one and the argument is zero at both ends. The angles exist and are distinct. Here \(H_n\) alternates and attains the modulus of P. Interpolation at these contacts has no cancellation at \(-R\), proving the upper bound by the positive-node limit above. In particular B is positive.

## Rational check

Define \(S(z)=\sum_{i=0}^8 2z^i/(2i+2)!\). On [0,1] one has \(S\le W\le S+4/20!\) by a geometric tail bound. Expand \(|P|^2=\sum_{i,j}p_ip_j T_{|i-j|}(2z-1)\). The [replay](r32_alternate.py) checks that all degree-16 Bernstein coefficients of both
\[
 |P|^2-(1-\epsilon)^2(S+4/20!)^2,\qquad
 (1+\epsilon)^2S^2-|P|^2
\]
are positive. The coefficient at index j for power coefficients \(a_i\) is \(\sum_{i\le j}a_i\binom ji/\binom{16}i\) by the binomial theorem. Run python3 -I r32_alternate.py to compare with [the exact margins](r32_alternate.json). The --red control drops degrees six and seven of P. The lower check fails at z=1.
