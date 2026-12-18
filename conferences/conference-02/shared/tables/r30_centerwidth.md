# A fixed-sign full-simplex filter with an explicit bandwidth

[Continuum model | Paper 06 B.5 and B.6 with explicit constants]

**Claim.** Let \(1\le M<\infty,\ 0\le a\le M\) on the full simplex of
Paper 06. There is a finite odd cosine filter with the tent signs
(positive on residues 1,7 modulo 8 and negative on 3,5) and
\[
 J(M)\le 2^{768} M^{116183/10000}
\]
modes. Under its one-sided spectral gap \(D(c)\le2\) and the one ordinary
subset inequality (1) below, the prime weight satisfies \(P>2/7\).
There is also a version with one modified marked inequality (2).
The constant is very large. The assertion bounds a sufficient count.
It makes no optimality or unconditional shift-two claim.

## Construction and inputs

Take \(x=\log_2 M,\ s=116183/10000,\ m=\lceil768+sx\rceil,\ N=2^m\).
Use [004](r30_oddendpoint.md), including \(K=2^{40},n=32m,\delta=2^{47}m/N\),
its normalized filter \(g\) with coefficient vector c, and endpoint test \(q_e\).
There are \(N/2\) positive odd indices below N. Write
\(E(V)=\int(a-1)V\,d\mu,\ Tq=\sum_S(-1)^{|S|}q(x_S)\),
\(d\sigma=(a+1)d\mu\), and \(G_l=\prod_i(1-e^{-l x_i})\).
Use the common cutoff of [002](r30_markedcut.md) and put
\[
 q(v)=\psi(v)\sum_{L=1,2,4,\ldots,N}\frac{\delta}{2L^2}e^{-2Lv/\delta},
 \quad Y=\sum_L\frac{\delta}{2L^2}\int G_{2L/\delta}\,d\sigma,
 \quad V=T(g_<-3q_e-q/4096).
\]
Here \(g_<(v)=g(v)\mathbf1_{v<1/2}\). The ordinary inequality is
\[
 E(V)\ge0. \tag{1}
\]
It follows from full Type I. The marked alternative is
\[
 E(V-2^{-22}H)\ge0, \tag{2}
\]
where H is the finite real marked sum of [001](../../round-30/island-2/drafts/r30-markedprice.md)
and 002, with its smooth cutoff. This modifies the base projection of CB28
050 to include both ordinary corrections. It does not assert that the old
marked hypothesis alone implies (1) or (2). By 001 and 002, (2) gives
\(E(V)\ge-197/2^{22}\). By the one-scale version of 002 with just
\(r=\delta^{-1}\), \(E(Tq)\ge Y-321/80\).

Recall that for \(d_f=E(R_f)\) the gap is
\(D(c)=2\sum_f c_f d_f/\|c\|_1\), with \(\|c\|_1=\sqrt2\).
The kernel \(Q_g=Tg_<-\frac12\sum c_fR_f\) vanishes at even lengths
and equals one on the prime. By 004, all that remains is to bound
\[
 \mathcal C=\frac{\delta}{2h_0}\int_{\text{odd composites}}
 \left|\sum_S(-1)^{|S|}r((1-2x_S)/\delta)\right| |a-1|\,d\mu,
 \qquad r(u)=-u\,\mathrm{erfc}(|u|),
\]
where \(h_0=P_N(1)>9/10\) is the normalization in 004. We prove
\(\mathcal C\le(1+Y)/4096\).

## The sine densities

Both r and \(u r'(u)\) have sine densities bounded by
\(2^7\min(1,\xi^{-3})\) for \(\xi>0\). Indeed on the positive half-line
the first function has absolute integral \(1/4\) by changing the Gaussian
integration order, and the second at most \(1/4+1/2\).
For \(c_0=2/\sqrt\pi\), the next derivatives are
\[
 r''=c_0(2-2u^2)e^{-u^2},\quad
 r'''=c_0(-8u+4u^3)e^{-u^2},\quad
 r''''=c_0(-8+28u^2-8u^4)e^{-u^2}.
\]
Thus \(\int |r'''|\le12,\ \int u|r''''|\le52\).
Three integrations by parts, including the second derivative at zero,
cost at most \(8+3\cdot12+52=96\) before the sine factor \(2/\pi\).
This proves the asserted estimates by ordinary Fourier inversion.

## The two squares

For either input f consider the alternating sum at \(y(1-2x_S)/\delta\),
averaged in absolute value against \(d\sigma\,dy/y,\ 1\le y\le2\),
over odd lengths. Take frequencies in \([0,1]\) or \([L,2L]\) for dyadic
\(L\ge1\), counting the first interval separately with \(L=1\).
Rescale frequencies by L, so the new interval I has length one, lies in
\([0,2]\), and the new density p is bounded by \(2^7 L^{-2}\).
Set
\[
 h=\delta/L,\quad c_*=2^{8/17},\quad \rho=2^{9/17}=2/c_*,
 \quad \kappa=26/17-\rho,\quad \gamma=17\kappa/18,\quad
 w(X)=c_*(1-e^{-X/h}).
\]
Put \(X_i=yx_i\). The reference measure with \(dy/y\) becomes
\(\prod_i dX_i/X_i\) divided by \(k!\) on \(1\le\sum X_i\le2\).
Expanding exponentials gives, up to a length-dependent sign, the band sum
\(\int_I p(\xi)\prod_i2\sin(\xi X_i/h)\,d\xi\).
Apply Cauchy--Schwarz to its absolute integral, with first squared norm A
the integral of \(\prod w(X_i)\) and second squared norm B the integral
of the squared band sum divided by that product.

For \(L\le N\), Holder with powers \(9/8,9\) gives
\[
 A\le (2^6 M h^{-\rho})^{8/9}(2LY/h)^{1/9}.
\]
Indeed the first integral has integrand \(\rho^kG_{y/h}\). Enlarge to
the box \(0<X_i<2\) and sum the exponential series under the cap \(2M\).
The logarithmic integral of \(1-e^{-X/h}\) costs at most
\(1+\log(2/h)\), and \(2e^{\rho(1+\log 2)}<64\).
The second integral is bounded by \(\int G_{2/h}\,d\sigma\le2LY/h\).
For \(L>N\) use \(A\le2^6 M h^{-\rho}\) since \(c_*<\rho\).

For B, first apply the cap and enlarge the box, then expand the square.
The odd-length series gives the hyperbolic sine of
\[
 I_0=\int_0^{2/h}\frac{4\sin(\xi u)\sin(\eta u)}
 {c_*(1-e^{-u})}\frac{du}{u}.
\]
Absolute interchange for fixed h follows by the linear sine bound at zero.
Through one the cost is at most \(32/c_*\) since \(1-e^{-u}\ge u/2\).
Above one the replacement of \((1-e^{-u})^{-1}\) by one costs at most
\(4/c_*\) since \(\int_1^\infty 2e^{-u}du<1\).
For \(a\ge0\), the integral of \(\cos(au)/u\) from one to \(2/h\)
differs from \(\log^+\min(2/h,1/a)\) by at most \(1/4+2\), with the
usual limit at zero. Use the quadratic error through \(1/a\) and integrate
by parts afterwards. Subtract the values at \(|\xi-\eta|\) and
\(\xi+\eta\). The logarithms are ordered and the larger is at most
\(\log 3+\log^+(1/(h+|\xi-\eta|))\). Thus
\[
 |I_0|\le36+\rho\log^+(1/(h+|\xi-\eta|)),
\]
using \(c_*\ge4/3,\ 9/2+\log3<6\).
On the unit square \(I^2\) the integrated power costs at most
\((1+2/(\rho-1))h^{1-\rho}\le8h^{1-\rho}\).
Since \(e^{36}<2^{54}\), we conclude
\[
 B\le 2^{72} M L^{-4} h^{1-\rho}.
\]

Taking square roots and restoring \(\delta\), the band costs at most
\[
 2^{39}\begin{cases}
 (M\delta^\kappa)^{17/18}Y^{1/18}L^{-1-\gamma+1/18},&L\le N,\\
 M\delta^{3/2-\rho}L^{-5/2+\rho},&L>N .
 \end{cases}
\]
Here \(\gamma>1/18\) and \(\rho<3/2\). The first dyadic sum including
the extra low interval costs at most three and the second at most \(1/N\)
after removing M. To recover \(y=1\), apply the fundamental theorem of
calculus to each finite list, bounding its value by the logarithmic
average plus the integral of the absolute logarithmic derivative.
The combined multiplier is \(1/\log 2+1<3\). Since \(2h_0>1\),
\[
 \mathcal C\le2^{43}\left[(M\delta^\kappa)^{17/18}Y^{1/18}+M/N\right].
\]

## Choosing the width

Take \(k_0=8607118/10^8\). The exact comparisons are
\[
 (26/17-k_0)^{17}>2^9,\quad k_0(1-2^{-21})s>1,\quad
 k_0(768(1-2^{-21})-69)>60.
\]
In particular \(\kappa>k_0\). Since \(2^{m/2^{21}}\ge m/2^{22}\)
by \(\log 2>1/2\), we have \(\log_2\delta\le69-(1-2^{-21})m\).
Thus \(M\delta^\kappa<2^{-60}\), \(M/N\le2^{-768}\), proving
the center claim by \(Y^{1/18}\le1+Y\).
Substitute the endpoint comparison and the lower bound for \(E(Tq)\):
\[
 P\ge1-\frac{17}{24}-\frac1{512}-\frac1{1024}
 -\frac{1+321/80}{4096}-\frac{197}{2^{22}}>\frac27.
\]
Without the marked term the last debit vanishes. Finally \(J=N/2\)
satisfies the claimed upper bound by rounding m. The same constant
works at \(233/20\) and \(6+4\sqrt2\) by monotonicity.

The arithmetic replay r30_centerwidth.py checks the scalar bounds.
Its red control at 11.6182 fails even without the logarithmic overhead
for this particular interpolation exponent. It is not a lower bound
on the number of modes for other constructions. The nine declarations
in Conf2Round30/CenterWidth.lean check finite algebra and budget
implications. Integrals, Fourier inversion and the analytic bounds above
remain paper arguments.
