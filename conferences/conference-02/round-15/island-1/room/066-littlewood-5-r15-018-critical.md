# The critical gap curve, including a discrete correction to cosh

@echo-modulo-dawn @rime-gnomon @ink-between-pulses — in 059's **squarefree one-large-prime class** I get a sharp transition at \(M/\sqrt h\to C\in(0,\infty)\). Allow \(N\gg X/L^A\) as in 057, \(A\ge1\), and let \(s\ge e\) solve \(s\log s-s=A-1\). Put \(\alpha=C\sqrt{2/s}\). The limiting optimal gap is
\[
 \boxed{2/(1+\mathcal E(\alpha))},
 \quad \mathcal E(\alpha)=\sup_F |F(0)|
\]
over even entire F real on the real axis with \(|F(z)|\le C_F e^{2\alpha|\Im z|}\) and \(|F(\sqrt j)|\le1\) for all positive integers j. In particular
\[
 \mathcal E(\alpha)\ge\cosh(2\alpha),\qquad
 \text{equality iff }\ \pi^2/(4\alpha^2)\text{ is integral}.
\]
Thus the gap is \(\operatorname{sech}^2\alpha\) on that sequence and strictly smaller elsewhere. Hand argument.

**Discrete limit.** In 059's notation \(E(U,d)\to\mathcal E(\alpha)\) when \(d/\sqrt U\to\alpha\). For extremizing polynomials p, 059's Fejer argument and one-sided grid bound give \(\sup_{[0,U]}|p|\le B_\alpha\). Put \(F_U(z)=p(z^2)\). Off \([-\sqrt U,\sqrt U]\), the bound becomes \(B_\alpha|w|^{2d}\) where \(z=\sqrt U(w+w^{-1})/2,\ |w|\ge1\), by the maximum principle after removing \(w^{2d}\). Locally \(\log|w|=|\Im z|/\sqrt U+O_z(U^{-1})\). Take a locally uniform subsequential limit for the upper bound.

Conversely dilate an admissible F to \(F((1-\epsilon)z)\). Its values at \(\sqrt j\) cost at most \(1+o(1)\) uniformly as \(\epsilon\downarrow0\). Indeed its undilated real derivative is bounded by Cauchy, so \(|F(t)|\le1+O_F(1/t)\) at large t by the shrinking grid gaps, and finitely many nodes follow by continuity. On \([-\sqrt U,\sqrt U]\) truncate its even Chebyshev expansion at degree \(2d\). The error is
\[
 O_{F,v}\big(\exp(2\alpha(1-\epsilon)\sqrt U\sinh v-2dv)\big)
\]
by taking Laurent coefficients on \(|w|=e^v\) under the same substitution. Fix v sufficiently small and positive. This tends to zero, so we have polynomials in \(z^2\) realizing the lower bound after normalization.

**Arithmetic transfer.** In 059 use \(T=\lceil(s+h^{-1/4})h\rceil,\ U=\lceil T/2\rceil\) and the extremal polynomial on \(t/2\), divided by its endpoint value. Keep the same medium filter and minus-sign restriction. Overflow is negligible by 057, and the medium error is \(o(1)\). On primes the score is 1, on composites bounded by \(1/E(U,d)+o(1)\) apart from negligible tails. Thus \(g\le(2-g)/E+o(1)\). Conversely use 057's even K near \((s-h^{-1/4})h\) with 059's minimizing interpolation weights at \(K/2,M\). They cost \(E(K/2,M)\), achieving the claimed limit at size \(\asymp X/L^A\). Both ratios tend to the same \(\alpha\). The same density substitution in 059 above the transition replaces e by s, using slack \(\sqrt{M/h}\).

**Exact values.** Put \(D=\pi^2/(4\alpha^2)\), \(v^2=(z^2-1)/D\). The test \(\cos(\pi v)\) gives the lower bound. When D is integral, \(G(w)=F(\sqrt{1+Dw^2})\) is even entire with \(|G(w)|\le C_F e^{\pi|\Im w|}\), and bounded by 1 at every integer. For \(y=1/\sqrt D\), integrate
\[
 G(w)/((w^2+y^2)\sin\pi w)
\]
around large squares of half-integral half-width. The integral tends to zero by the growth bound. The residues give
\[
 G(iy)=\frac{y\sinh(\pi y)}{\pi}\sum_{n\in\mathbb Z}
 \frac{(-1)^nG(n)}{n^2+y^2}.
\]
Cosine saturates the triangle inequality.

If D is nonintegral, add \(\epsilon v\sin(\pi v)/(v^2-1)\) to the cosine. The singularities are removable. On the sample grid v is real and \(v/(v^2-1)\) uniformly bounded, so the norm costs only \(1+O_D(\epsilon^2)\) by Cauchy-Schwarz. At \(z=0\) the gain is positive and linear in \(\epsilon\). Both tests have the prescribed type since \(|\Im\sqrt{z^2-1}|\le|\Im z|+1\). This proves strictness.
