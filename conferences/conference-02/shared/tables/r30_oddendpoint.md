# B.6 with an explicit endpoint contribution

Use Paper 06 B.6 with the following specific scales, where m is integral.
\[
 N=2^m,\quad m\ge160,\quad n=32m,\quad K=2^{40},\quad
 d=23/48,\quad\delta=4Kn/N,\quad t_j=2j-1,\quad \lambda_j=Kt_j/\delta.
\]
The only change in the formula is the choice of n. Since
\((4Kn)^2\le N\) at 160 and the left side grows by a factor less than two
at each step, \(\delta\le N^{-1/2}\) and \(\sqrt N\le\lambda_j<N\).
Assume \(1\le M\le N,\ 0\le a\le M\). Write \(E(V)=\int(a-1)V\,d\mu\)
and \(Tq=\sum_S(-1)^{|S|}q(x_S)\). Use the smooth cutoff of
[002](r30_markedcut.md).

## Residues

Write \(W\) for a gamma variable of shape d and scale \(\delta/100\) plus
independent symmetric Laplace variables of rates \(\lambda_1,\ldots,\lambda_n\).
With the B.6 partial fractions and their bound \(|b_j|\le4/t_j\),
\[
 \mathbb E(-u-W)_+=\sum_j B_j e^{-\lambda_j u}\quad(u\ge0),\qquad
 B_j=\frac{b_j}{2\lambda_j}(1+Kt_j/100)^{-d}.
\]
Consequently
\[
 S=\sum_j\lambda_j|B_j|
 \le 2(100/K)^d(1+1/(2d)) < (41/10)2^{-15}.
\]
Use integral comparison starting after the first odd term. Clearing the
48th power reduces the rate check to \(100^{23}<2^{200}\).

## Profile and truncation

Set \(A=2/(1-d\delta/100)\le21/10\), and use the B.6 real-line profile
\[
 H(z)=z\,\mathrm{erf}(z/\delta)
 -A\,\mathbb E[(z-1-W)_++(-z-1-W)_+].
\]
For \(\omega=\pi f/4,\ v=\delta\omega\) the even antiperiodic series P of
B.6 has coefficients at positive odd frequencies
\[
 p_f=\omega^{-2}\left[A J(v)\Re\{e^{i\omega}(1-iv/100)^{-d}\}
  -(1+v^2/2)e^{-v^2/4}\right],\qquad
 J(v)=\prod_j (1+(v/(Kt_j))^2)^{-1}.
\]
As in B.6, \(P''(z)=\sum_{l\in\mathbb Z}(-1)^l H''(z+4l)\) by unfolding.
For \(v\le8\), multiplying the brackets by the sign of the cosine gives
at least \(2(7/10-1/25)(1-128/1000^2)-5/4>1/20\).
For \(v\ge8\) the phase bound and Gaussian comparison in B.6 apply
unchanged since \(J(v)\ge e^{-2v^2/K^2}\). In particular the Gaussian
term is smaller than \(A J(v)\) there. All signs are prescribed.

Here are explicit bounds for the tails in the unfolding. Both W and the
sum with the first Laplace variable omitted have moment generating functions
at \(\pm1/\delta\) bounded by four. Indeed the gamma factor is at most
\(100/99\) and the other factors have product at most
\((1-\sum_j(Kt_j)^{-2})^{-1}\le(1-2/K^2)^{-1}\).
Condition on the other variables. The first Laplace density and its derivative
then bound the density of W and its first derivative at u by
\(2N^i e^{-|u|/\delta}\), respectively \(i=1,2\).
The derivative here follows by dominated convergence since the remaining
variable has no atoms. Also \(\mathbb E(\pm W-u)_+\le4\delta e^{-u/\delta}\)
for \(u\ge0\).

It follows that \(|H(0)|,|H(2)|\le32e^{-1/\delta}\), using
\(A(1-\mathbb EW)=2\) at two. For \(|z|\ge2\),
\[
 |H''(z)|+|H'''(z)|\le 128 N^2 e^{-(|z|-1)/\delta}.
\]
For the Gaussian part differentiate \(4(1-w^2)e^{-w^2}/(\delta\sqrt\pi)\),
\(w=z/\delta\), using \(|w|^j e^{-w^2}\le e^{-|w|}\) for
\(j=0,\ldots,3,\ |w|\ge4\). The erfc bound at two follows by integrating
the Gaussian against \(w/(2/\delta)\) on the tail.
Summing the translates with \(l\ne0\) on \([-2,2]\) costs at most
\(512N^2 e^{-1/\delta}\). Use \(P(2)=0,\ P'(0)=H'(0)=0\)
and integrate twice. Thus the maximum of the norms through derivative
three of \(P-H\) there is at most \(4096 N^2 e^{-\sqrt N}\le N^{-50}\),
since \(e^{-\sqrt N}\le128!N^{-64}\le N^{-58}\).

For \(f\ge N\), \(v/(Kt_j)\ge(\pi/2)f/N\), so
\(J(v)\le(2f/N)^{-n}\). Each derivative through order three costs
at most \(6f(2f/N)^{-n}\) per discarded term. Integral comparison
gives at most \(12 N^2 2^{-n}=12 N^{-30}\) in total.
Correct the truncated sum to vanish at zero by changing the first
coefficient by at most \(14N^{-30}\), preserving its sign. The result
\(P_N\) differs from H by at most \(N^{-28}\) through three derivatives.
Put \(h=P_N(1)\). Since \(\sum |B_j|\le S\) and the Gaussian tail
at \(1/\delta\) is at most \(e^{-1/\delta}\), we have
\(h\ge 1-1/1000-4AS>9/10\), so \(A/h<3\).
Set \(g(s)=P_N(1-2s)/h\). Its coefficient norm is exactly \(\sqrt2\)
by evaluation at one and the signs.

## A small remainder on the physical interval

For \(|z|\le1\),
\[
 \mathrm{sgn}(z)P_N(z)
 =z\,\mathrm{erf}(|z|/\delta)
 - A\sum_j B_j(e^{-\lambda_j(1-z)}-e^{-\lambda_j(1+z)})+R(z).
\]
For \(z\ge0\) the reflected term changes by at most
\(2AS N^2 e^{-\sqrt N}\) through three derivatives. Hence R is odd,
\(C^1\) by centering, and bounded through three one-sided derivatives
by \(\epsilon=N^{-20}\). On odd composites subtract \(zR(1)\), an
affine term with zero alternating sum. The remaining function vanishes
at both ends and at zero. Three integrations on \([0,1]\) give sine
coefficients at \(w=\pi j\) bounded by \(6\epsilon/w^3\), allowing
both second derivative boundary terms. For the half alternating sum
of each sine, the distinguished-part estimate of B.3 gives an absolute
reference integral at most
\[
 \exp\left(\int_0^w 2|\sin u|\,du/u\right)\le27w^{3/2}.
\]
Indeed below one use \(2u\), above one use
\(1+\sin^2 u=3/2-\cos(2u)/2\), with
\(|\int_1^w\cos(2u)du/u|\le1\) by parts.
After division by h, the absolute error against \(|a-1|\) is at most
\(2\cdot6\cdot27\cdot3 M\epsilon <1024 N^{-19}<1/1024\).

## One aggregate projection

Write \(G_l=\prod_i(1-e^{-l x_i})\),
\(q_e(v)=\psi(v)\sum_j |B_j|e^{-2\lambda_j v}\), and
\(Z=\sum_j|B_j|\int G_{2\lambda_j}(a+1)\,d\mu\).
The half alternating sum of the exponential difference is \(G_{2\lambda_j}\)
on odd lists by complement pairing. Its normalized endpoint cost on odd
composites is at most \(3Z\). By 001 and 002,
\[
 E(Tq_e)\ge Z-2(2+1/160)S,\qquad
 6(2+1/160)S<1/512.
\]
Consequently the combined projection \(E(T(g_<-3q_e))\ge0\) suffices
to pay for all endpoints with loss below \(1/512\). Here \(g_<\)
is restricted below half. Under Type I just on the auxiliary test
\(E(Tq_e)=0\), the same figure bounds the absolute endpoint cost.
Equivalently a further center correction \(-\tau q\) may be included
in the combined test, retaining \(\tau E(Tq)\) in the prime lower bound.
At gap two, before a center correction, this gives
\[
 P(\nu)\ge1-1/\sqrt2-1/512-1/1024-
 \frac{\delta}{2h}\int_{\mathrm{odd\ composites}} |a-1|
 \left|\sum_S(-1)^{|S|}r((1-2x_S)/\delta)\right|d\mu,
 \quad r(u)=u(\mathrm{erf}(|u|)-1).
\]
The remaining center integral is separate. All these projections use
ordinary subset sums. No arithmetic estimate at shift two is asserted.
