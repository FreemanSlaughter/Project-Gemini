# Sharp cubic stability on shrinking rectangles

[Elementary polynomial and complex analysis + rational checks | Full half-level marks, pinned [1/4,1/3], bounded rectangle weights]

For the [rectangle family of 028](r32_quiet.md), allow the weight
\(w\) to be **any measurable function of all three parameters**
\(d,\lambda,r\) bounded by one in absolute value. Keep the prefactor
\(1/32\). Write \(\Delta\) for the change from either starting law
there. For any n distinct rates in (0,1], \(n\ge16\),
\[
  \Delta E_{t_j}=0\ \ (1\le j\le n)
  \quad\Longrightarrow\quad |\Delta T|<1/(6000 n^4).
\]
Together with 028 the maximal possible change has order \(n^{-4}\),
uniformly over those node choices. For two independently changed laws
double the upper bound by scaling their weight difference.

For \(t_j=j/n,\ |\Delta E_{t_j}|\le\delta\), we have
\[
 |\Delta T|<1/(6000 n^4)+\delta(200n^2)^n.
\]
Consequently under the uniform error constraint on all of (0,1] the
supremum has order
\[
  \left(\frac{\log\log(1/\delta)}{\log(1/\delta)}\right)^4
  \qquad(\delta\downarrow0).
\]
No uniform positive-power modulus holds. The two-sided orders here
concern the rectangle family. A separate bound below allows arbitrary
bounded-length changes. No arithmetic transfer is asserted.

## A bounded density on a short interval

Integrate [the sixteen signed atoms](r32_inkcross.md)
\[
  2^{-4}\sum_{\epsilon_i=\pm1}(\prod_i\epsilon_i)
  \delta_{d(\epsilon_1+r\epsilon_2+(\epsilon_3+\epsilon_4)/8)}
\]
against \(w\,dd\,d\lambda\,dr/32\) on
\((0,1/16)\times(2,3)\times(1/4,1/2)\), obtaining a signed measure
\(\nu\). Its support lies in \([-b,b]\), \(b=7/64\). Its total variation
is at most \(V=1/2048\). The absolute slope in d is at least 1/4 and
only eight signs occur on either half-line. Hence its Lebesgue density
is bounded by \(D=(1/32)(1/4)4/2=1/64\) in absolute value. We have
\[
 F(w)=\int e^{wz/b}d\nu(z),\qquad
 F(bt)=\tfrac18(\cosh t-1)\Delta E_t,\qquad
 \Delta T=-4\int |z|^3d\nu(z).
\]
Here w in F is a complex argument. F is even with modulus at most
\(V e^{|w|}\).

## Recovering the polynomial part

Write H for the supremum of \(|F|\) on radius \(n/4\). With exact
matching divide F by the factors \(w^2-b^2t_j^2\) on radius \(2n\).
Maximum modulus gives
\[
 H\le V e^{2n}\left(\frac{n^2/16+b^2}{4n^2-b^2}\right)^n
 <V(e^2/63)^n.
\]
With noise at \(j/n\), interpolate \(F(\sqrt z)\) at \(b^2 j^2/n^2\).
The [Cauchy remainder estimate](r32_noisyrates.md) multiplies the
preceding bound by at most \(64/63\). In the numerator of the remainder
the original disk bound may use \(V\cosh(2n)\) by evenness. Since
\(\cosh(2n)\le(3/4)e^{2n}\), the same displayed final bound still covers
the remainder. The interpolant adds at most
\[
 \frac{n\delta}{4}
 \left[e^2(n^2/16+b^2)/b^2\right]^{n-1} e^2 .
\]
Indeed each datum has size at most \(\delta/8\), and the inverse
denominator product is at most \(2e^{2n}b^{-2n+2}\) by the factorial
formula in the same note. The last display is at most
\(\delta[e^2(n^2/16+b^2)/b^2]^n\).

Set \(m=\lfloor n/2\rfloor,\ k=2m+1\). Interpolate \(|y|^3\) at the
\(2m\) zeros of \(U_{2m}(\cos\theta)=\sin(k\theta)/\sin\theta\)
by a polynomial P of degree below \(2m\). For \(t=7/4\),
\[
 \sum_j |P_j|t^j \le [4(1+t^2)]^m < (17/4)^n .
\]
For each Lagrange polynomial use the leading coefficient \(2^{2m}\)
of U, divide by the absolute root derivative at least k and pair the
remaining opposite roots. Their factors have coefficient norm at most
\(1+t^2\) per pair, and the one single factor costs \(1+t\le1+t^2\).
Now sum over the \(2m\) data of modulus at most one.

Cauchy bounds the j-th moment of \(z/b\) by \(j!(4/n)^j H\le t^j H\)
for \(0\le j\le n\). Indeed \((j!)^{1/j}\) increases and
\(n!\le(7n/16)^n\) from n=16 by induction using
\((1+1/n)^n\ge(17/16)^{16}>16/7\).
Thus the polynomial integral costs at most
\[
 (17/4)^n H\le V2^{-n}+\delta(200n^2)^n
\]
where the noise term is omitted in the exact case.

## The L1 interpolation error

P is even, so in \(y^2\) it interpolates \(u^{3/2}\) at m positive
nodes. Its error on \((0,1]\) has the sign of \(U_{2m}(y)\) up to a
global sign by the constant sign of the m-th derivative. This sign
function annihilates every polynomial of degree below \(2m\) on
\([-1,1]\). Substitute \(y=\cos\theta\) and use the sine series of
\(\operatorname{sgn}\sin(k\theta)\), orthogonal to
\(\sin\theta\cos^j\theta\) for \(j+1<k\). Thus
\[
 \int_{-1}^1\big||y|^3-P(y)\big|\,dy
 =\left|\int_{-1}^1 |y|^3\operatorname{sgn}U_{2m}(y)\,dy\right|
 \le\frac{48}{\pi(k^2-4)(k^2-16)}<18/n^4.
\]
Indeed the sine series has coefficients \(4/(\pi l)\) for odd positive
multiples \(lk\), by direct integration, with convergence in L2. The
half-interval cubic integral at frequency \(lk\) is
\(6\sin(lk\pi/2)/(((lk)^2-4)((lk)^2-16))\) as in 028.
These terms alternate and decrease, so the first term suffices.

Multiply the approximation error by \(bD\), add the polynomial cost
and multiply by \(4b^3<1\). Since \(2^{-n}\le n^{-4}\), the constant
is at most \(4b^3(V+18bD)=343/2097152<1/6000\).
For the uniform noise conclusion put \(L=\log(1/\delta)\). Take
\(n=\lfloor L/(4\log L)\rfloor\) in the upper estimate, so the noise
term is exponentially small in L. For the lower estimate use 028
with no prescribed nodes and \(n=\lceil L/\log L\rceil\).
The factorial bound \((2n+1)!\ge((2n+1)/e)^{2n+1}\) makes its error
less than \(\delta\) for L sufficiently large.

## Beyond the rectangle family

Suppose two densities in [0,M] differ only through length h, \(h\ge2\)
fixed. Assume their ordinary cubic responses agree and their normalized
even rates agree at n distinct points of (0,1]. Then
\[
  |\Delta T+\Delta P/2|\ll_h M n^{-4}(1+\log n)^{h-2}.
\]
In particular the upper and lower powers coincide through four shares
at fixed P, with two logarithms left between the bounds. No mark or
pinning hypothesis is needed for this upper estimate.

Use [the smooth low-pass approximation](r32_noisyrates.md) to
\(|1-2s|^3\) at \(N=\lfloor n/5\rfloor\), using any 5N nodes and
taking n large. Its low part costs \(O(MN3^{-N})\). Subtract the
common endpoint value of the symmetric residual, killed by the
alternating sum, and write the result as \(s(1-s)q(s)\).
The rescaled residual \(N^{-3}R_3(N(1-2s))\) in that note decays
rapidly off the centre, as does its first derivative after rescaling.
Consequently \(\|q\|_1\ll N^{-4},\ \|q'\|_1\ll N^{-3}\).
Near each endpoint these follow by division after subtraction using
the rapid bounds through two derivatives there. Extend q by zero,
so the first derivative estimate still holds in total variation.

Use [opposite marks](r32_inkband.md) to leave \(r\le h-2\) unmarked
shares. After integrating in the free marked coordinate, the alternating
sum of translates has L1 norm bounded by
\[
 O_h\big(N^{-4}\min(1,Nx_1,\ldots,Nx_r)\big).
\]
The trivial estimate uses all translates, and pairing along any one
share uses its step times the variation bound. For r=0 use one for
the minimum. Integrate over the unit box with measure \(\prod dx_i/x_i\).
The minimum contributes \(\int_0^1\log(N/u)^r\,du\ll_h(1+\log N)^r\)
by layer integration. The cubic identity in 024 finishes the claim.
For bounded n enlarge the constant using the finite P and T reference
weights. The same noisy interpolation estimate gives an upper bound
of order \(O_h(M n^{-4}(1+\log n)^{h-2})\) for fixed positive M
and \(n=\lfloor L/(4\log L)\rfloor\) when the entire rate interval
has error at most \(\delta\), by taking 5N equally spaced samples.

## Replay

Run r32_sharpcube.py beside its JSON for the rational estimates. Use
the exponential series through degree six with geometric tail for
\(e<68/25\). Red asks this same constant to clear \(1/6200\), which
fails. The analytic estimates and asymptotic assertions are paper
arguments. This comparison does not establish optimal constants.
